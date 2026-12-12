import unittest
from portable_external import resolve, validate_external

class ExternalTests(unittest.TestCase):
    def setUp(self):
        self.proj = {"source_commit": "pin", "relationships": [
            {"class_id": "FC", "requirement_id": "R", "relationship_id": "L", "review_status": "supported", "strength": "direct"},
            {"class_id": "FC", "requirement_id": "X", "relationship_id": "LX", "review_status": "pending", "strength": "direct"}],
            "requirements": [{"requirement_id": "R", "source_version": "v", "external_source_id": "SRC", "clause_or_control": "1", "normative_force": "voluntary"}]}
        self.report = {"incident": {"review_packet": {"source_commit": "pin"},
            "findings": [{"class_id": "FC", "episode_id": "E1", "outcome": "failure-occurrence"}],
            "evidence": [{"id": "S"}]}, "execution": {"source_commit": "pin"},
            "external_review": {"source_commit": "pin", "status": "completed", "candidates": [
                {"episode_id": "E1", "requirement_id": "R", "class_ids": ["FC"], "relationship_ids": ["L"],
                 "source_version": "v", "external_source_id": "SRC", "clause_or_control": "1", "normative_force": "voluntary", "disposition": "aligned", "relevance_basis": "Fixture",
                 "assessment_basis": "Independently reviewed", "evidence_refs": ["S"]}], "limitations": []}}
    def test_resolve_and_independent_polarity(self):
        self.assertEqual(len(resolve(self.report["incident"], self.proj)), 1)
        self.assertEqual(validate_external(self.report, self.proj)["reviewed"], 1)
    def test_missing_candidate(self):
        self.report["external_review"]["candidates"] = []
        with self.assertRaises(ValueError):
            validate_external(self.report, self.proj)
    def test_mixed_pin(self):
        self.proj["source_commit"] = "other"
        with self.assertRaises(ValueError):
            validate_external(self.report, self.proj)
    def test_unsupported_link(self):
        self.report["external_review"]["candidates"][0]["relationship_ids"] = ["LX"]
        with self.assertRaises(ValueError):
            validate_external(self.report, self.proj)
