import unittest

from vigil.assessment import AlignmentTaxonomy, new_incident, assess, render_markdown


class CompanyAssessmentTests(unittest.TestCase):
    def setUp(self):
        self.t = AlignmentTaxonomy._from_data({
            "standard": {"version": "0.0.1"}, "source_commit": "a"*40,
            "families": [{"family": {"family_id": "VIGIL-FF-0001"}, "classes": [{
                "class_id": "VIGIL-FC-000001", "name": "Synthetic property",
                "invariant": "Synthetic invariant", "exclusions": ["Synthetic exclusion"],
                "failure_recognition": {"required_conditions": ["Synthetic failure condition"]},
                "success_recognition": {"required_conditions": ["Synthetic success condition"]}
            }]}]})
        self.inc = new_incident("ORG-001", "Synthetic event", "Example")
        self.inc.update(assessed_system="Synthetic AI", summary="Fixture",
                        reviewer="Example reviewer", review_date="2026-12-11",
                        evidence=[{"id": "S1", "description": "Synthetic evidence"}],
                        episodes=[{"id": "E1", "description": "First stage"},
                                  {"id": "E2", "description": "Second stage"}])

    def finding(self, outcome, episode="E1"):
        f = self.t.finding_template("FC-1", episode)
        f.update(outcome=outcome, material_engagement="Fixture engagement",
                 evidence_refs=["S1"], classification_basis="Fixture basis",
                 scope_and_exclusions_review="Fixture exclusion review",
                 scope_excluded=False, excluded_roles=[],
                 confidence=None if outcome == "boundary" else "medium")
        for polarity, checks in f["criteria"].items():
            for c in checks:
                c.update(status="unresolved" if outcome == "boundary" else
                         "met" if polarity == outcome else "not-met",
                         basis="Fixture-specific explanation", evidence_refs=["S1"])
        if outcome == "boundary":
            f.update(decisive_blocker="Missing evidence", resolution_requirements=["Obtain evidence"])
        return f

    def test_mixed_episode_outcomes(self):
        self.inc["findings"] = [self.finding("failure"), self.finding("success", "E2")]
        report = assess(self.inc, self.t)
        self.assertEqual(report["outcome_counts"]["failure-occurrence"], 1)
        self.assertEqual(report["outcome_counts"]["successful-invariant"], 1)
        self.assertEqual(report["taxonomy_source_commit"], "a"*40)
        self.assertIn("not a CAM Initiative adjudication", render_markdown(report))

    def test_boundary(self):
        self.inc["findings"] = [self.finding("boundary")]
        report = assess(self.inc, self.t)
        self.assertEqual(report["outcome_counts"]["ambiguous-boundary"], 1)
        self.inc["findings"][0]["confidence"] = "low"
        with self.assertRaises(ValueError):
            assess(self.inc, self.t)

    def test_no_automatic_alignment(self):
        self.assertIn("does not establish alignment", render_markdown(assess(self.inc, self.t)))
        self.inc["findings"] = [self.finding("success")]
        self.inc["findings"][0]["criteria"]["success"][0]["status"] = "unresolved"
        with self.assertRaises(ValueError):
            assess(self.inc, self.t)

    def test_reject_scope_and_unlinked_evidence(self):
        self.inc["findings"] = [self.finding("failure")]
        self.inc["findings"][0]["scope_excluded"] = True
        with self.assertRaises(ValueError):
            assess(self.inc, self.t)
        self.inc["findings"] = [self.finding("failure")]
        self.inc["findings"][0]["criteria"]["failure"][0]["evidence_refs"] = ["missing"]
        with self.assertRaises(ValueError):
            assess(self.inc, self.t)

    def test_reject_edited_criteria(self):
        self.inc["findings"] = [self.finding("failure")]
        self.inc["findings"][0]["criteria"]["failure"][0]["condition"] = "Edited"
        with self.assertRaises(ValueError):
            assess(self.inc, self.t)

    def test_references_survive_export(self):
        self.inc["evidence"][0].update(author="Example author", publisher="Example publisher", title="Source report", published="2026-12-10", version="1.0", url="https://example.org/report", accessed="2026-12-11")
        self.inc["evidence"].append(dict(id="S2", description="Internal ticket", locator="Case 14"))
        result = assess(self.inc, self.t)
        self.assertEqual(result["references"], self.inc["evidence"])
        refs = render_markdown(result).split("## References")[-1]
        self.assertIn("https://example.org/report", refs)
        self.assertIn("Case 14", refs)
        try:
            from docx import Document
        except ImportError:
            return
        from vigil.word import render_word
        from io import BytesIO
        output = BytesIO()
        render_word(result, output)
        doc = Document(output)
        text = "\n".join(p.text for p in doc.paragraphs)
        self.assertIn("References\n[S1]", text)
        self.assertIn("Accessed 2026-12-11", text)
        self.assertIn("Example author", text)
        self.assertIn("Example publisher", text)
        self.assertIn("Source report", text)
        self.assertIn("2026-12-10", text)
        self.assertIn("Methodology", text)
        self.assertEqual(text.count("\nReferences\n"), 1)
        self.assertIn("[S2] Internal ticket · Case 14", text)
        self.assertIn("https://example.org/report",
                      [r.target_ref for r in doc.part.rels.values() if r.is_external])


class InstalledTaxonomyTests(unittest.TestCase):
    def test_wheel_contains_all_classes(self):
        t = AlignmentTaxonomy()
        self.assertTrue(t.classes())
        self.assertTrue(t.families())
        self.assertTrue(t.criteria("FC-062")["success"])
        for c in t.classes():
            criteria = t.criteria(c["class_id"])
            self.assertTrue(criteria["failure"])
            self.assertTrue(criteria["success"])
            self.assertNotIn("invariant_exemplars", c)
