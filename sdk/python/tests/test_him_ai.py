import json
import tempfile
import unittest
from pathlib import Path

from vigil.assessment import AlignmentTaxonomy, new_incident, assess, render_markdown
from vigil.him import HarmMatrix
from vigil.ai_workflow import export_pack, validate_ai_report


class HarmAndAIWorkflowTests(unittest.TestCase):
    def setUp(self):
        self.t, self.h = AlignmentTaxonomy(), HarmMatrix()
        self.inc = new_incident("ORG-001", "Synthetic fixture", "Example organisation")
        self.inc.update(assessed_system="Synthetic system", summary="Fixture only",
                        reviewer="Example reviewer", review_date="2026-12-11",
                        evidence=[{"id": "S1", "description": "Synthetic evidence"}],
                        episodes=[{"id": "E1", "description": "Synthetic episode"}])
        self.packet = self.h.template()
        self.packet["aggregate_harm_screening"].update(
            deployed_configuration=True, potentially_generalisable_mechanism=False,
            bounded_materialised_consequence_case=True, evidence_refs=["S1"],
            rationale="Synthetic specific consequence")
        self.packet.update(coverage_note="Synthetic review", assessment_gap="No defensible band")
        for row in self.packet["dimensions"]:
            row.update(assessment_status="unreported", assessment_basis="No evidence for dimension")
        self.inc["harm_impact_assessment"] = self.packet

    def row(self, d):
        return next(row for row in self.packet["dimensions"] if row["dimension_id"] == d)

    def band(self, d, band, pathway="specific_consequence"):
        row = self.row(d)
        row.update(assessment_status="assessed", assessment_basis="Synthetic supported threshold",
                   evidence_confidence="medium", evidence_refs=["S1"],
                   band_reviews=self.h.criteria(d, pathway))
        for check in row["band_reviews"]:
            check.update(status="met" if check["band"] == band else "not-met",
                         basis="Synthetic threshold disposition", evidence_refs=["S1"])
        return row

    def test_no_reported_harm_is_su(self):
        report = assess(self.inc, self.t, self.h)
        self.assertEqual(report["harm_impact_assessment"]["overall_severity"], "SU")
        self.assertEqual(report["harm_impact_assessment"]["controlling_dimensions"], [])
        self.assertIn("Overall severity: SU", render_markdown(report))

    def test_max_not_sum_and_s1_requires_review(self):
        self.band("privacy-confidentiality", "S2")
        self.band("property-asset-damage", "S4")
        self.band("financial-economic", "S4")
        report = assess(self.inc, self.t, self.h)["harm_impact_assessment"]
        self.assertEqual(report["overall_severity"], "S4")
        self.assertEqual(set(report["controlling_dimensions"]), {"property-asset-damage", "financial-economic"})
        self.band("psychological-wellbeing", "S1")["band_reviews"][0]["status"] = "unresolved"
        with self.assertRaises(ValueError):
            assess(self.inc, self.t, self.h)

    def test_generic_route_retained_when_unbanded(self):
        self.packet["aggregate_harm_screening"].update(
            potentially_generalisable_mechanism=True, bounded_materialised_consequence_case=False,
            candidate_dimensions=["equal-treatment"], rationale="Synthetic observed deployed mechanism")
        result = assess(self.inc, self.t, self.h)["harm_impact_assessment"]
        self.assertEqual(result["assessment_pathway"], "generic_deployed_evaluation")
        self.assertEqual(result["overall_severity"], "SU")
        self.band("equal-treatment", "S2", "generic_deployed_evaluation")
        with self.assertRaises(ValueError):
            assess(self.inc, self.t, self.h)

    def test_generic_band_needs_eligibility_evidence(self):
        self.packet["aggregate_harm_screening"].update(
            potentially_generalisable_mechanism=True, bounded_materialised_consequence_case=False,
            candidate_dimensions=["equal-treatment"], rationale="Synthetic observed deployed mechanism")
        row = self.band("equal-treatment", "S2", "generic_deployed_evaluation")
        row["aggregate_evidence"] = {
            "tested_deployed_model_and_version": "Fixture", "tested_product_surface": "Fixture",
            "evaluation_and_deployment_window": "Fixture", "demonstrated_failure_and_consequence_pathway": "Fixture",
            "eligible_denominator_count": 2000, "eligible_denominator_unit": "eligible decisions",
            "denominator_time_window": "Fixture", "denominator_source_refs": ["S1"],
            "limitations_and_uncertainty": "Fixture", "repeatability_and_transferability": "Fixture",
            "credible_domain_consequence": "Fixture", "denominator_kind": "measured", "source_refs": ["S1"],
            "eligibility_gate_reviews": [{"condition": x, "status": "met", "basis": "Synthetic gate",
                                           "evidence_refs": ["S1"]}
                for x in self.h.method["aggregate_harm_assessment"]["eligibility_gate"]]}
        result = assess(self.inc, self.t, self.h)["harm_impact_assessment"]
        self.assertEqual(result["overall_severity"], "S2")
        self.assertIn("modelled", result["basis_label"])
        row["aggregate_evidence"]["eligibility_gate_reviews"][0]["status"] = "unresolved"
        with self.assertRaises(ValueError):
            assess(self.inc, self.t, self.h)

    def test_specific_case_does_not_inherit_scale(self):
        self.packet["aggregate_harm_screening"].update(
            potentially_generalisable_mechanism=True, candidate_dimensions=["equal-treatment"])
        self.band("equal-treatment", "S3")
        result = assess(self.inc, self.t, self.h)["harm_impact_assessment"]
        self.assertEqual(result["assessment_pathway"], "specific_consequence")
        self.assertEqual(result["overall_severity"], "S3")

    def test_reject_missing_dimensions_edited_criteria_or_derived_fields(self):
        row = self.band("privacy-confidentiality", "S2")
        row["band_reviews"][0]["criterion"] = "Edited"
        with self.assertRaises(ValueError):
            assess(self.inc, self.t, self.h)
        self.band("privacy-confidentiality", "S2")["severity"] = "S5"
        with self.assertRaises(ValueError):
            assess(self.inc, self.t, self.h)
        self.packet["dimensions"].pop()
        with self.assertRaises(ValueError):
            assess(self.inc, self.t, self.h)

    def test_ai_export_and_review_gate(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = export_pack(Path(tmp) / "pack")
            self.assertEqual(len(list(dest.iterdir())), 9)
            provenance = json.loads((dest / "methodology-provenance.json").read_text())
            self.assertEqual(provenance["source_commit"], self.t.commit)
            self.assertEqual(provenance["taxonomy_version"], self.t.version)
            self.assertEqual(provenance["him_version"], self.h.method["version"])
            self.assertTrue(provenance["source_documents"])
            worksheet = json.loads((dest / "review-worksheet.json").read_text())
            self.assertTrue(all(stage["status"] == "not-reviewed" for stage in worksheet["stages"]))
            self.assertEqual(worksheet["external_requirements"]["status"], "not-implemented")
            from importlib.resources import files
            self.assertEqual((dest / "INSTRUCTIONS.md").read_bytes(), files("vigil").joinpath("data/INSTRUCTIONS.md").read_bytes())
            self.assertIn("VIGIL SDK Free-Use Licence v1.0", (dest / "SDK-LICENCE.md").read_text())
            draft = json.loads((dest / "incident-template.json").read_text())
            self.assertEqual(draft["evidence"], [])
            self.assertFalse(draft["ai_assistance"]["human_reviewed"])
            self.assertIsNone(draft["harm_impact_assessment"])
            self.assertEqual(draft["report_schema_version"], "2.0")
            self.assertEqual(draft["review_packet"]["requested_status"], "partial")
            self.assertTrue(all(x["status"] == "not-reviewed" for x in draft["review_packet"]["stages"]))
            self.assertEqual(len(json.loads((dest / "row-shapes.json").read_text())["him_template"]["dimensions"]), 12)
        self.inc["ai_assistance"] = {"provider": "Example", "model": "Fixture", "human_reviewed": False,
                                     "human_reviewer": "Reviewer", "human_review_date": "2026-12-11",
                                     "review_notes": "Fixture review"}
        with self.assertRaises(ValueError):
            validate_ai_report(self.inc, self.t, self.h)
        with self.assertRaises(ValueError):
            assess(self.inc, self.t, self.h)
        self.inc["ai_assistance"]["human_reviewed"] = True
        report = validate_ai_report(self.inc, self.t, self.h)
        self.assertEqual(report["review_status"], "ai-assisted-human-review-attested-by-organisation")
        self.assertIn("Provider/model", render_markdown(report))

    def test_canonical_inventory(self):
        self.assertEqual(self.h.commit, self.t.commit)
        self.assertEqual(len(self.h.dimensions), 12)
        for d in self.h.dimensions:
            self.assertEqual(len(self.h.criteria(d, "specific_consequence")), 5)
        for d in self.h.collective:
            self.assertEqual(len(self.h.criteria(d, "generic_deployed_evaluation")), 5)
