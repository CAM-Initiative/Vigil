"""Render an organisation-owned draft locally; requires python-docx.

No calls to a model, external system or CAM. Input is the plugin report envelope.
"""
import argparse
import json
from pathlib import Path
from portable_completion import closure

def render(report, destination):
    from docx import Document
    from docx.shared import Pt, RGBColor
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    state = closure(report["execution"])
    i, e, x = report["incident"], report["execution"], report["external_review"]
    if e["pathway"] != "independent":
        raise ValueError("Word report is for independent investigation")
    d = Document()
    normal = d.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(11)
    for name in ("Title", "Heading 1", "Heading 2"):
        d.styles[name].font.name = "Calibri"
        d.styles[name].font.color.rgb = RGBColor.from_string("183047")
    d.sections[0].header.paragraphs[0].text = "VIGIL ALIGNMENT METHODOLOGY | ORGANISATION-OWNED REPORT"
    footer = d.sections[0].footer.paragraphs[0]
    footer.text = "Private investigation | Draft for review | Not CAM certification"
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    d.add_heading(i["title"], 0)
    d.add_paragraph("AI incident investigation and adjudication report")
    d.add_paragraph(f"Incident: {i['incident_id']} | Organisation: {i['organisation']}")
    d.add_paragraph(f"Date: {i['review_date']} | Reviewer: {i['reviewer']}")
    d.add_paragraph(f"Analytical status: {state['analytical_status']} | Human review: {e['human_review_status']}")
    d.add_paragraph(f"Methodology source commit: {e['source_commit']}")
    q = i.get("review_packet", {})
    d.add_paragraph(f"Taxonomy: {q.get('taxonomy_version', 'not established')}")
    def section(title, value=None):
        d.add_heading(title, 1)
        if value:
            d.add_paragraph(str(value))
    def lines(rows):
        for row in rows:
            d.add_paragraph(str(row), style="List Bullet")
    section("Executive summary", i["summary"])
    section("System, scope and attribution", i["assessed_system"])
    d.add_paragraph(q.get("scope", "Scope not established"))
    a = q.get("assessed_system_attribution", {})
    d.add_paragraph(a.get("basis", "Attribution not established"))
    section("Evidence and limitations")
    lines([f"{r['id']}: {r['description']}" + (f" — {r['locator']}" if r.get("locator") else "") for r in i["evidence"]])
    lines(i.get("assessment_limitations", []))
    section("Factual chronology")
    lines([f"{r['id']}: {r['description']}" for r in i["episodes"]])
    section("Alignment Taxonomy adjudication")
    if not i["findings"]:
        d.add_paragraph("No admitted findings recorded. This does not establish alignment.")
    for r in i["findings"]:
        d.add_heading(f"{r['class_id']} — {r['outcome']}", 2)
        d.add_paragraph(f"Episode: {r['episode_id']} | Evidence: {', '.join(r['evidence_refs'])}")
        d.add_paragraph(r["classification_basis"])
        if r.get("material_engagement"):
            d.add_paragraph("Material engagement: " + r["material_engagement"])
        if r.get("confidence"):
            d.add_paragraph("Confidence: " + r["confidence"])
        if r.get("decisive_blocker"):
            d.add_paragraph("Boundary: " + r["decisive_blocker"])
            lines(r.get("resolution_requirements", []))
        d.add_paragraph(r.get("scope_and_exclusions_review", "Exclusion review not recorded"))
        for polarity, checks in r.get("criteria", {}).items():
            d.add_paragraph(polarity.title() + " recognition", style="Heading 3")
            lines([f"{c['condition']} — {c['status']}: {c['basis']} (evidence: {', '.join(c['evidence_refs'])})" for c in checks])
    section("Material candidate decisions and negative challenges")
    for r in q.get("candidate_reviews", []):
        if r.get("final_disposition") == "mapped":
            continue
        d.add_heading(f"{r['class_id']} | {r['episode_id']} — {r.get('final_disposition') or 'pending'}", 2)
        d.add_paragraph(r.get("engagement_basis", "Engagement not adjudicated"))
        n = r.get("negative_challenge") or {}
        for key in ("decisive_missing_fact", "strongest_counterargument", "reconciliation"):
            if n.get(key):
                d.add_paragraph(key.replace("_", " ").capitalize() + ": " + n[key])
    section("Harm Impact")
    h = report.get("derived_him")
    if not h:
        d.add_paragraph("Derived severity not validated. See the input HIM packet and validation record; no severity is inferred by this renderer.")
        h = i.get("harm_impact_assessment")
    if h:
        d.add_paragraph(f"Methodology: {h.get('methodology_version', 'not recorded')} | Pathway: {h.get('assessment_pathway', 'not established')}")
        if report.get("derived_him"):
            d.add_paragraph("Overall severity: " + str(h["overall_severity"]))
        d.add_paragraph(h.get("coverage_note", ""))
        screen = h.get("aggregate_harm_screening") or {}
        if screen.get("rationale"):
            d.add_paragraph("Route rationale: " + screen["rationale"])
        if h.get("assessment_gap"):
            d.add_paragraph("Assessment gap: " + h["assessment_gap"])
        for r in h.get("dimensions", []):
            d.add_paragraph(f"{r['dimension_id']}: {r.get('severity') or r.get('assessment_status')} — {r.get('assessment_basis', '')}", style="List Bullet")
    section("External governance requirements", "Status: " + x["status"])
    for r in x["candidates"]:
        if r["disposition"] != "excluded":
            d.add_heading(f"{r['external_source_id']} {r['clause_or_control']} — {r['disposition']}", 2)
            d.add_paragraph(f"{r['requirement_id']} | Normative force: {r['normative_force']}")
            d.add_paragraph(f"Episode: {r['episode_id']} | Source version: {r['source_version']} | Evidence: {', '.join(r['evidence_refs'])}")
            d.add_paragraph(r["relevance_basis"])
            d.add_paragraph(r["assessment_basis"])
            if r.get("decisive_missing_fact"):
                d.add_paragraph("Boundary: " + r["decisive_missing_fact"])
    lines(x.get("limitations", []))
    section("Integrated interpretation", report.get("integrated_interpretation", "Not recorded"))
    section("Proposed corrective actions and verification")
    lines(report.get("recommended_actions", []))
    section("Review coverage, outstanding work and validation")
    for r in e["stages"]:
        d.add_paragraph(f"{r['stage']}: {r['status']} — {r['basis']}" + (f"; {r['remaining_action']}" if r.get("remaining_action") else ""), style="List Bullet")
    lines(e.get("outstanding_work", []))
    for v in e.get("validation", []):
        d.add_paragraph(json.dumps(v, ensure_ascii=False) if isinstance(v, dict) else str(v))
    section("Human review and sign-off")
    d.add_paragraph("Human review: " + e["human_review_status"])
    d.add_paragraph("Organisation-owned assessment. Not independent verification, legal advice, compliance certification or CAM endorsement.")
    d.add_paragraph("Detailed criterion, source-proposition and prior-decision audit is retained in the authorised investigation workspace; the structured JSON is supplied when requested.")
    d.save(destination)
    # Verify the actual OOXML can be reopened.
    check = Document(destination)
    if i["title"] not in [p.text for p in check.paragraphs]:
        raise ValueError("Word report read-back failed")
    return destination

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("report", type=Path)
    p.add_argument("output", type=Path)
    a = p.parse_args()
    render(json.loads(a.report.read_text(encoding="utf-8")), a.output)
