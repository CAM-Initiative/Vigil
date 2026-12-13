"""Provider-neutral export/import workflow; never calls a model or sends evidence."""
import json
from importlib.resources import files
from pathlib import Path
from .assessment import AlignmentTaxonomy, assess, _text
from .him import HarmMatrix, GATES


def export_pack(destination):
    """Write public methodology and workflow only, never incident evidence."""
    dest = Path(destination)
    dest.mkdir(parents=True, exist_ok=False)
    t, h = AlignmentTaxonomy(), HarmMatrix()
    if t.commit != h.commit:
        raise ValueError("Taxonomy and HIM are from different commits")
    for name in ("taxonomy.json", "him.json", "INSTRUCTIONS.md", "review-worksheet.json", "methodology-provenance.json"):
        (dest / name).write_text(files("vigil").joinpath("data", name).read_text(encoding="utf-8"), encoding="utf-8")
    (dest / "SDK-LICENCE.md").write_text(files("vigil").joinpath("data", "SDK-LICENCE.md").read_text(encoding="utf-8"), encoding="utf-8")
    from .assessment import new_incident
    packet = new_incident("ORG-ID", "Incident title", "Organisation")
    from .review import review_template, candidate_template
    packet["report_schema_version"] = "2.0"
    packet["review_packet"] = review_template(t)
    packet["harm_impact_assessment"] = None
    packet["ai_assistance"] = {"provider": "", "model": "", "human_reviewed": False,
                               "human_reviewer": "", "human_review_date": "", "review_notes": ""}
    (dest / "incident-template.json").write_text(json.dumps(packet, indent=2), encoding="utf-8")
    examples = {"evidence": {"id": "S1", "description": "", "author": "", "publisher": "",
                             "title": "", "published": "", "version": "", "url": "",
                             "locator": "", "accessed": ""},
                "finding": t.finding_template(t.classes()[0]["class_id"], "E1"),
                "candidate_review": candidate_template(t, t.classes()[0]["class_id"], "E1"),
                "source_proposition": {"proposition_id": "", "episode_id": "", "evidence_refs": [], "locator": "", "actor": "", "fact": "", "evidence_status": "", "chronology": "", "qualifiers": "", "contrary_evidence": "", "missing_fact": "", "disposition": None, "basis": ""},
                "source_search": {"source_or_request": "", "result": ""},
                "episode_disposition": {"episode_id": "", "evidence_refs": [], "property_inventory": "", "candidate_discovery_basis": "", "disposition": None, "basis": ""},
                "negative_challenge": {"status": "not-reviewed", "engagement_vs_outcome": "", "implementation_neutrality": "", "decisive_missing_fact": "", "distinct_properties": "", "strongest_counterargument": "", "contrary_evidence": "", "reconciliation": "", "reconciled_disposition": None},
                "boundary_condition": {"polarity": None, "condition": "", "basis": "", "evidence_refs": []},
                "prior_finding": {"prior_id": "", "class_id": "", "episode_id": "", "outcome": None, "taxonomy_version": "", "classification_basis": "", "confidence": None, "evidence_refs": []},
                "prior_reconciliation": {"prior_id": "", "disposition": None, "basis": "", "evidence_refs": [], "change_scope_and_reason": "", "removal_challenge": None},
                "him_template": h.template(),
                "specific_band_reviews": h.criteria("privacy-confidentiality", "specific_consequence"),
                "generic_band_reviews": h.criteria("equal-treatment", "generic_deployed_evaluation"),
                "aggregate_evidence": {"tested_deployed_model_and_version": "", "tested_product_surface": "",
                    "evaluation_and_deployment_window": "", "demonstrated_failure_and_consequence_pathway": "",
                    "eligible_denominator_count": None, "eligible_denominator_unit": "", "denominator_time_window": "",
                    "denominator_source_refs": [], "limitations_and_uncertainty": "",
                    "repeatability_and_transferability": "", "credible_domain_consequence": "",
                    "denominator_kind": None, "source_refs": [],
                    "eligibility_gate_reviews": [{"condition": c, "status": "unreviewed", "basis": "", "evidence_refs": []}
                        for c in h.method["aggregate_harm_assessment"]["eligibility_gate"]]},
                "observation": {"measure": "", "value": "", "unit": "", "period": "", "uncertainty": "", "evidence_refs": []}}
    (dest / "row-shapes.json").write_text(json.dumps(examples, ensure_ascii=False, indent=2), encoding="utf-8")
    (dest / "README.md").write_text(
        "Free to use for permitted incident assessment under SDK-LICENCE.md; not open source.\n"
        "Retain the licence and upload the required workflow files individually to your chosen ChatGPT or Claude project/chat, or use them with a local model. "
        "Use only organisation-approved evidence, redact sensitive information as appropriate, and check the provider's "
        "data handling and retention terms. No provider account is accessed by this SDK. "
        "Load the full pinned INSTRUCTIONS.md, methodology-provenance.json, taxonomy, HIM, templates and review worksheet. Follow the complete source-first adjudication procedure and record the working worksheet separately and populate the report 2.0 review_packet with the actual review declarations. "
        "Review it yourself, correct any errors, set ai_assistance.human_reviewed to true and identify the human reviewer "
        "and review date/notes, then run vigil-assess ai-report draft.json. "
        "Do not ask the AI to attest review. Model output remains fallible. The worksheet is procedural working material; the review_packet is structurally validated. A partial report remains explicitly partial. Independent external requirements are not implemented. "
        "For automation, pass these same files to your own authorised inference workflow, then call validate_ai_report. "
        "Chat subscriptions do not imply API access. No model/API fees are included.\n",
        encoding="utf-8")
    return dest


def validate_ai_report(packet, taxonomy=None, matrix=None):
    """Import a reviewed AI draft; the attestation is supplied by the organisation."""
    info = packet.get("ai_assistance")
    if not isinstance(info, dict) or info.get("human_reviewed") is not True:
        raise ValueError("AI draft requires explicit human review before final report")
    for key in ("provider", "model", "human_reviewer", "human_review_date", "review_notes"):
        _text(info.get(key), f"AI provenance {key}")
    if packet.get("report_schema_version") == "1.0" and not packet.get("harm_impact_assessment"):
        raise ValueError("AI report requires completed HIM assessment")
    report = assess(packet, taxonomy, matrix)
    report["review_status"] = "ai-assisted-human-review-attested-by-organisation"
    return report
