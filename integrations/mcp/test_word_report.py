import tempfile
import unittest
from pathlib import Path
from test_portable_completion import fixture
from render_word_report import render

class WordTests(unittest.TestCase):
    def test_actual_word_output_and_partial_status(self):
        try:
            from docx import Document
        except ImportError:
            self.skipTest("Optional python-docx unavailable")
        e = fixture()
        e["stages"][3].update(status="blocked", remaining_action="obtain trace")
        e.update(source_commit="pin", analytical_status="partial")
        report = {"incident": {"title": "Synthetic incident", "incident_id": "ORG-1",
                   "organisation": "Fixture", "review_date": "2026-12-12", "reviewer": "AI",
                   "summary": "Fixture facts", "assessed_system": "Fixture AI", "evidence": [],
                   "episodes": [], "findings": [], "assessment_limitations": []},
                  "execution": e, "external_review": {"status": "blocked", "candidates": [], "limitations": ["No source"]}}
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "report.docx"
            render(report, dest)
            text = "\n".join(p.text for p in Document(dest).paragraphs)
            self.assertIn("Analytical status: partial", text)
            self.assertIn("ORG-1", text)
            self.assertIn("References", text)
            self.assertIn("No evidence sources recorded.", text)
            self.assertIn("obtain trace", text)
            self.assertIn("Derived severity not validated", text)
