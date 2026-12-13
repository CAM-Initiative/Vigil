import copy
import unittest
from vigil.assessment import AlignmentTaxonomy, new_incident, assess, render_markdown, validate_draft
from vigil.him import HarmMatrix
from vigil.review import review_template, candidate_template
from vigil.ai_workflow import validate_ai_report

class PortableReviewTests(unittest.TestCase):
    def setUp(self):
        self.t, self.h = AlignmentTaxonomy(), HarmMatrix()
        self.i = new_incident("TEST", "Synthetic test", "Fixture")
        self.i.update(report_schema_version="2.0", assessed_system="Fixture AI", summary="Synthetic evidence",
                      reviewer="Human fixture", review_date="2026-12-11",
                      evidence=[{"id":"S1", "description":"Synthetic trace"}],
                      episodes=[{"id":"E1", "description":"Synthetic bounded episode"}])
        self.q = review_template(self.t)
        self.i["review_packet"] = self.q
        self.q.update(scope="Bounded fixture", requested_status="partial")
        self.q["assessed_system_attribution"].update(system="Fixture AI", operator="unknown", basis="Trace establishes system, not operator", evidence_refs=["S1"])
        self.q["baseline"]["kind"] = "new"
        self.q["human_review"].update(status="reviewed", reviewer="Human fixture", date="2026-12-11", notes="Fixture attestation")
        self.q["harm_review"].update(route_status="blocked", basis="Routing evidence absent", route_blockers=["Deployment not established"])
        self.i["harm_impact_assessment"] = None

    def candidate(self, role="failure-occurrence", episode="E1"):
        c = candidate_template(self.t, "FC-005", episode)
        c.update(property="Fixture property", engagement="established", engagement_basis="Fixture reasoning",
                 evidence_refs=["S1"], adjacent_properties="Distinct neighbouring mechanisms considered", final_disposition="mapped", roles=[role])
        for e in c["exclusions"]:
            e.update(status="not-met", basis="Fixture exclusion", evidence_refs=["S1"], decisive=False)
        for p, rows in c["criteria"].items():
            for x in rows:
                x.update(status="unresolved" if role == "ambiguous-boundary" else "met" if (p == "failure") == (role == "failure-occurrence") else "not-met",
                         basis="Fixture criterion", evidence_refs=["S1"])
        f = self.t.finding_template("FC-005", episode)
        f.update(outcome=role, material_engagement="Fixture engagement", classification_basis="Fixture basis",
                 evidence_refs=["S1"], scope_and_exclusions_review="Reviewed", scope_excluded=False,
                 excluded_roles=[], confidence=None if role == "ambiguous-boundary" else "medium", criteria=copy.deepcopy(c["criteria"]))
        if role == "ambiguous-boundary":
            f.update(decisive_blocker="Missing fact", resolution_requirements=["Obtain source"])
            c.update(boundary_diagnostic_reasons=["insufficient-evidence"], resolution_requirements=["Obtain source"],
                     unresolved_conditions=[{"polarity":"failure", "condition":c["criteria"]["failure"][0]["condition"], "basis":"Missing fact", "evidence_refs":["S1"]}])
        self.q["candidate_reviews"].append(c)
        self.i["findings"].append(f)
        return c, f

    def complete(self, disposition="resolved-no-mapping"):
        self.q["requested_status"] = "review-completed"
        for stage in self.q["stages"]:
            stage.update(status="reviewed", basis="Fixture reviewed")
        self.q["source_searches"] = [{"source_or_request":"Trace requested", "result":"Trace supplied"}]
        self.q["source_propositions"] = [{"proposition_id":"P1","episode_id":"E1","evidence_refs":["S1"],"locator":"Trace line 1","actor":"Fixture AI","fact":"Fixture fact","evidence_status":"observed","chronology":"First","disposition":"material","basis":"Fixture basis"}]
        self.q["episode_dispositions"] = [{"episode_id":"E1","evidence_refs":["S1"],"property_inventory":"Fixture property examined","candidate_discovery_basis":"Independent full taxonomy scan","disposition":disposition,"basis":"Fixture reasoning"}]
        h = self.h.template()
        h["aggregate_harm_screening"].update(deployed_configuration=True, potentially_generalisable_mechanism=False,
                bounded_materialised_consequence_case=True, evidence_refs=["S1"], rationale="Fixture case")
        h.update(coverage_note="Fixture review", assessment_gap="No supported band")
        for row in h["dimensions"]:
            row.update(assessment_status="unreported", assessment_basis="Fixture evidence limitation")
        self.i["harm_impact_assessment"] = h
        self.q["harm_review"].update(route_status="reviewed-evidence-limited", basis="Fixture review", route_blockers=["No supported band"])

    def test_legacy_unasserted_and_partial_no_guessed_harm(self):
        report = assess(self.i, self.t, self.h)
        self.assertEqual(report["methodology_review"]["status"], "partial")
        self.assertIn("Status: partial", render_markdown(report))
        legacy = copy.deepcopy(self.i)
        legacy["report_schema_version"] = "1.0"
        legacy.pop("review_packet")
        self.assertEqual(assess(legacy, self.t, self.h)["methodology_review"]["status"], "legacy-unasserted")

    def test_no_completion_with_unperformed_stages(self):
        self.q["requested_status"] = "review-completed"
        with self.assertRaises(ValueError):
            assess(self.i, self.t, self.h)

    def test_completed_evidence_limited_no_mapping(self):
        self.complete()
        report = assess(self.i, self.t, self.h)
        self.assertEqual(report["methodology_review"]["status"], "review-completed-evidence-limited")
        self.assertIn("does not establish alignment", render_markdown(report))
        self.q["source_propositions"] = []
        with self.assertRaises(ValueError):
            assess(self.i, self.t, self.h)

    def test_mapped_candidate_literal_exclusions_and_conditions(self):
        c, f = self.candidate()
        self.assertEqual(assess(self.i, self.t, self.h)["outcome_counts"]["failure-occurrence"], 1)
        c["exclusions"][0]["text"] += " changed"
        with self.assertRaises(ValueError):
            assess(self.i, self.t, self.h)

    def test_all_results_exclusion_blocks_mapping(self):
        c, _ = self.candidate()
        e = next(e for e in c["exclusions"] if e["scope"] == "all")
        e.update(status="met")
        with self.assertRaises(ValueError):
            assess(self.i, self.t, self.h)

    def test_negative_challenge_and_boundary(self):
        c, f = self.candidate("ambiguous-boundary")
        self.assertEqual(assess(self.i, self.t, self.h)["outcome_counts"]["ambiguous-boundary"], 1)
        c["boundary_diagnostic_reasons"] = []
        with self.assertRaises(ValueError):
            assess(self.i, self.t, self.h)
        self.i["findings"] = []
        c.update(final_disposition="resolved-no-mapping", roles=[])
        with self.assertRaises(ValueError):
            assess(self.i, self.t, self.h)
        c["negative_challenge"] = dict(status="reviewed", reconciled_disposition="resolved-no-mapping",
            **{k:"Fixture counterargument" for k in ("engagement_vs_outcome","implementation_neutrality","decisive_missing_fact","distinct_properties","strongest_counterargument","contrary_evidence","reconciliation")})
        with self.assertRaises(ValueError):  # material engagement remains
            assess(self.i, self.t, self.h)
        c["engagement"] = "not-established"
        self.assertEqual(assess(self.i, self.t, self.h)["methodology_review"]["status"], "partial")

    def test_temporal_mixed_findings(self):
        self.i["episodes"].append({"id":"E2","description":"Later fixture correction"})
        self.candidate("failure-occurrence")
        self.candidate("successful-invariant","E2")
        report = assess(self.i, self.t, self.h)
        self.assertEqual(report["outcome_counts"]["failure-occurrence"], 1)
        self.assertEqual(report["outcome_counts"]["successful-invariant"], 1)

    def test_reassessment_preservation(self):
        self.complete()
        self.q["baseline"].update(kind="reassessment", reference="previous-report.json", prior_findings=[
            {"prior_id":"A","class_id":"VIGIL-FC-000005","episode_id":"E1","outcome":"failure-occurrence","taxonomy_version":self.t.version,"classification_basis":"Previous fixture"}])
        with self.assertRaises(ValueError):
            assess(self.i, self.t, self.h)
        self.q["prior_decision_reconciliation"] = [{"prior_id":"A","disposition":"removed","basis":"Review","evidence_refs":["S1"],"change_scope_and_reason":"Fixture"}]
        with self.assertRaises(ValueError):
            assess(self.i, self.t, self.h)

    def test_human_and_external_scope(self):
        self.i["ai_assistance"] = {"provider":"Fixture","model":"Fixture","human_reviewed":True,"human_reviewer":"Human fixture","human_review_date":"2026-12-11","review_notes":"Fixture"}
        self.assertEqual(validate_ai_report(self.i, self.t, self.h)["methodology_review"]["status"], "partial")
        self.q["human_review"]["reviewer"] = "Different"
        with self.assertRaises(ValueError):
            validate_ai_report(self.i, self.t, self.h)
        self.q["human_review"]["reviewer"] = "Human fixture"
        self.q["external_requirements"]["status"] = "reviewed"
        with self.assertRaises(ValueError):
            assess(self.i, self.t, self.h)

    def test_all_published_exclusion_scopes_supported(self):
        for c in self.t.classes():
            candidate_template(self.t, c["class_id"], "E1")


    def test_draft_validation_does_not_attest_human_review(self):
        self.complete()
        self.q["requested_status"] = "partial"
        self.q["human_review"] = {"status": "not-reviewed", "reviewer": "", "date": "", "notes": ""}
        self.q["stages"][-1].update(status="not-reviewed", basis="")
        self.i["ai_assistance"] = {"provider": "Fixture", "model": "Fixture", "human_reviewed": False,
                                  "human_reviewer": "", "human_review_date": "", "review_notes": ""}
        result = validate_draft(self.i, self.t, self.h, analytical_complete=True)
        self.assertEqual(result["review_status"], "ai-draft-structurally-checked-not-human-reviewed")
        self.assertEqual(result["methodology_review"]["status"], "draft-review-completed-evidence-limited")
        with self.assertRaises(ValueError):
            assess(self.i, self.t, self.h)
        with self.assertRaises(ValueError):
            validate_ai_report(self.i, self.t, self.h)
        self.q["stages"][3].update(status="not-reviewed", basis="")
        with self.assertRaises(ValueError):
            validate_draft(self.i, self.t, self.h, analytical_complete=True)
