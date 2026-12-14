import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

from vigil import Vigil, VigilError

FC = "VIGIL-FC-000062"
OTHER = "VIGIL-FC-000003"
INC = "VIGIL-INC-000001"
REQ = "EXTREQ-0000000000000001"


class SDKTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.git("init", "-q")
        self.git("config", "user.email", "fixture@example.invalid")
        self.git("config", "user.name", "Synthetic test")
        failure = {"class_id": FC, "classification_role": "failure-occurrence"}
        success = {"class_id": FC, "classification_role": "successful-invariant"}
        boundary = {"class_id": OTHER, "classification_role": "ambiguous-boundary"}
        self.write("vigil/VIGIL.Incidents.Index.json", {"record_count": 2, "records": [
            {"id": INC, "platform_or_vendor": "Synthetic", "primary_classification": failure,
             "secondary_classifications": [success, boundary], "search_terms": ["example"]},
            {"id": "VIGIL-INC-000002", "platform_or_vendor": "Synthetic", "search_terms": []}
        ]})
        self.write("vigil/records/incidents/"+INC+".json", {"id": INC, "record_identity": {"version": "1"},
            "taxonomy_classification": {"primary_classification": failure,
              "secondary_classifications": [success, boundary]},
            "external_requirement_assessments": [{"requirement_id": REQ, "alignment_result": "boundary"}]})
        self.write("vigil/taxonomy/VIGIL.FailureTaxonomy.Index.json", {"standard": {"version": "0.0.1"}})
        self.write("vigil/taxonomy/families/VIGIL-FF-0001-fixture.json",
                   {"standard": {"version": "0.0.1"}, "family": {"family_id": "VIGIL-FF-0001"},
                    "classes": [{"class_id": FC, "name": "Synthetic class"}]})
        self.write("vigil/external_governance/requirements/taxonomy-relationships.json",
                   {"relationships": [{"class_id": FC, "requirement_id": REQ, "strength": "contextual"}]})
        self.write("vigil/external_governance/requirements/requirements/FIXTURE/1.json",
                   [{"requirement_id": REQ}])
        self.git("add", ".")
        self.git("commit", "-qm", "Synthetic fixture")
        self.v = Vigil(self.root, permission_confirmed=True)

    def git(self, *args):
        subprocess.run(["git", "-C", str(self.root), *args], check=True, capture_output=True)

    def write(self, path, value):
        dest = self.root / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(json.dumps(value), encoding="utf-8")

    def test_permission(self):
        with self.assertRaises(PermissionError):
            Vigil(self.root)

    def test_mixed_roles_and_same_mapping(self):
        self.assertEqual(len(self.v.incidents.search(fidelity_class="FC-062", outcome="failure")), 1)
        self.assertEqual(len(self.v.incidents.search(fidelity_class="FC-062", outcome="success")), 1)
        self.assertEqual(self.v.incidents.search(fidelity_class="FC-062", outcome="boundary"), [])
        self.assertEqual(len(self.v.incidents.search(outcome="boundary")), 1)
        self.assertEqual(self.v.incidents.counts(), {"failure-occurrence": 1,
                         "successful-invariant": 1, "ambiguous-boundary": 1})

    def test_search_and_record(self):
        self.assertEqual(len(self.v.incidents.search(platform="synthetic", query="example")), 1)
        self.assertEqual(self.v.incidents.get("INC-1")["id"], INC)
        self.assertIn(self.v.commit, self.v.incidents.citation("INC-1")["url"])
        with self.assertRaises(KeyError):
            self.v.incidents.get("INC-999")
        with self.assertRaises(ValueError):
            self.v.incidents.search(outcome="unknown")

    def test_taxonomy_and_governance(self):
        self.assertEqual(self.v.taxonomy.get("FC-62")["name"], "Synthetic class")
        self.assertEqual(self.v.taxonomy.version, "0.0.1")
        self.assertEqual(len(self.v.taxonomy.classes(family="FF-1")), 1)
        self.assertEqual(self.v.governance.relationships(fidelity_class="FC-62")[0]["strength"], "contextual")
        self.assertEqual(self.v.governance.requirement(REQ)["requirement_id"], REQ)
        self.assertEqual(self.v.governance.assessments("INC-1")[0]["alignment_result"], "boundary")

    def test_commit_pinning(self):
        self.write("vigil/VIGIL.Incidents.Index.json", {"record_count": 0, "records": []})
        self.git("add", ".")
        self.git("commit", "-qm", "Move HEAD")
        self.assertEqual(len(self.v.incidents.search()), 2)
        self.assertEqual(Vigil(self.root, permission_confirmed=True).incidents.search(), [])

    def test_invalid_ref(self):
        with self.assertRaises(VigilError):
            Vigil(self.root, ref="nonexistent", permission_confirmed=True)


@unittest.skipUnless(os.environ.get("VIGIL_LIVE_CHECKOUT"), "optional canonical snapshot integration")
class LiveTests(unittest.TestCase):
    def test_canonical_snapshot(self):
        v = Vigil(os.environ["VIGIL_LIVE_CHECKOUT"], permission_confirmed=True)
        rows = v.incidents.search()
        self.assertGreater(len(rows), 0)
        self.assertEqual(v.incidents.get(rows[0]["id"])["id"], rows[0]["id"])
        self.assertTrue(v.taxonomy.get("FC-062")["name"])
        self.assertTrue(v.governance.relationships())
        for role in ("failure", "success", "boundary"):
            self.assertGreater(len(v.incidents.search(outcome=role)), 0)


if __name__ == "__main__":
    unittest.main()
