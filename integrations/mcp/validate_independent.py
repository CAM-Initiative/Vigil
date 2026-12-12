"""Local structural validation of an AI draft against the installed pinned SDK.

Does not create human attestations, change canonical records, or call services.
"""
import argparse
import json
from pathlib import Path
from portable_completion import closure, DONE
from portable_external import validate_external

def validate(report, projection=None):
    from vigil.assessment import AlignmentTaxonomy, validate_draft
    from vigil.him import HarmMatrix
    if report.get("plugin_report_version") != "1.0":
        raise ValueError("Unsupported plugin report envelope")
    e = report["execution"]
    i = report["incident"]
    if e["pathway"] != "independent" or e["human_review_status"] != "not-reviewed":
        raise ValueError("This validator is for independent AI drafts before human review")
    state = closure(e)
    taxonomy, him = AlignmentTaxonomy(), HarmMatrix()
    if e["source_commit"] != taxonomy.commit or him.commit != taxonomy.commit:
        raise ValueError("Installed SDK edition differs from report source pin")
    external = report["external_review"]
    external_stage = next(r for r in e["stages"] if r["stage"] == "external_requirements")
    if external_stage["status"] != external["status"]:
        raise ValueError("External stage and review statuses disagree")
    if external_stage["status"] in DONE and projection is None:
        raise ValueError("Completed external review requires pinned projection")
    external_result = validate_external(report, projection) if projection is not None else {
        "status": external["status"], "limitation": "Projection unavailable; external review not validated"}
    derived = validate_draft(i, taxonomy, him,
                             analytical_complete=state["analytical_status"] != "partial")
    return {"closure": state, "external": external_result,
            "sdk_draft": derived["methodology_review"], "review_status": derived["review_status"],
            "derived_him": derived.get("harm_impact_assessment"),
            "limitation": "Structural checks only; no human approval or semantic certification."}

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("report", type=Path)
    p.add_argument("--external-projection", type=Path)
    a = p.parse_args()
    report = json.loads(a.report.read_text(encoding="utf-8"))
    projection = json.loads(a.external_projection.read_text(encoding="utf-8")) if a.external_projection else None
    print(json.dumps(validate(report, projection), ensure_ascii=False, indent=2))
