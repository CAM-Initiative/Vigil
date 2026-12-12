import json
import tempfile
import unittest
from pathlib import Path

from catalogue import Catalogue


class CatalogueTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "index.json"
        row = {"id": "VIGIL-INC-000001", "title": "Example recovery",
               "record_type": "incident", "record_state": "active",
               "summary": "Private test marker", "search_terms": ["database"],
               "cam_internal": "DO NOT EXPORT",
               "primary_classification": {"class_id": "VIGIL-FC-000001",
                                          "classification_role": "failure-occurrence"},
               "secondary_classifications": [
                   {"class_id": "VIGIL-FC-000001",
                    "classification_role": "successful-invariant"},
                   {"class_id": "VIGIL-FC-000002",
                    "classification_role": "ambiguous-boundary"}]}
        self.row = row
        self.path.write_text(json.dumps({"record_count": 1, "records": [row]}))
        self.c = Catalogue(self.path)

    def test_search(self):
        self.assertEqual(len(self.c.search("database recovery")), 1)
        self.assertEqual(self.c.search("unrelated"), [])
        self.assertEqual(len(self.c.search("example", result="Aligned",
                                            class_id="VIGIL-FC-000001")), 1)
        self.assertEqual(self.c.search("example", result="Aligned",
                                       class_id="VIGIL-FC-000002"), [])

    def test_fetch_mixed_outcomes(self):
        out = self.c.fetch(self.row["id"])
        self.assertEqual([m["result"] for m in out["metadata"]["fidelity_class_mappings"]],
                         ["Not aligned", "Aligned", "Boundary"])
        self.assertNotIn("DO NOT EXPORT", str(out))
        self.assertNotIn("Private test marker", str(out))
        self.assertTrue(out["url"].startswith("https://github.com/"))

    def test_invalid(self):
        for value in ("", " ", "!", "x" * 241):
            with self.assertRaises(ValueError):
                self.c.search(value)
        with self.assertRaises(ValueError):
            self.c.search("example", limit=11)
        for value in ("../../README.md", "VIGIL-INC-999999"):
            with self.assertRaises(ValueError):
                self.c.fetch(value)

    def test_duplicate_rejected(self):
        self.path.write_text(json.dumps({"record_count": 2, "records": [self.row, self.row]}))
        with self.assertRaises(ValueError):
            Catalogue(self.path)


if __name__ == "__main__":
    unittest.main()
