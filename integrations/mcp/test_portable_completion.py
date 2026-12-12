import unittest
from portable_completion import STAGES, closure

def fixture():
    return {"pathway": "independent", "analytical_status": "completed",
            "human_review_status": "not-reviewed", "outstanding_work": [],
            "stages": [{"stage": s, "status": "completed", "basis": "fixture",
                        "audit_refs": ["audit-" + s], "remaining_action": ""} for s in STAGES]}

class CompletionTests(unittest.TestCase):
    def test_completed_without_human_attestation(self):
        self.assertEqual(closure(fixture())["analytical_status"], "completed")
    def test_unfinished_not_completed(self):
        for status in ("pending", "in-progress", "blocked"):
            p = fixture()
            p["stages"][3].update(status=status, remaining_action="finish tests")
            with self.assertRaises(ValueError):
                closure(p)
            p["analytical_status"] = "partial"
            self.assertIn("taxonomy", closure(p)["pending"])
    def test_finite_evidence_limit(self):
        p = fixture()
        p["stages"][4].update(status="completed-evidence-limited", remaining_action="reopen on new evidence")
        p["analytical_status"] = "completed-evidence-limited"
        self.assertEqual(closure(p)["analytical_status"], p["analytical_status"])
    def test_validation_separate(self):
        p = fixture()
        p["stages"][-1].update(status="blocked", remaining_action="validator unavailable")
        self.assertEqual(closure(p)["validation_stage"], "blocked")
    def test_observatory_not_disabled(self):
        p = fixture()
        p["pathway"] = "observatory"
        self.assertEqual(closure(p)["analytical_status"], "completed")
    def test_missing_audit(self):
        p = fixture()
        p["stages"][0]["audit_refs"] = []
        with self.assertRaises(ValueError):
            closure(p)
