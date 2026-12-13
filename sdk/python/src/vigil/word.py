"""Shared offline Word template. Only document creation requires python-docx."""
from urllib.parse import urlsplit


def references(incident):
    """Project approved citation fields only, preserving evidence IDs."""
    fields = ("id", "description", "author", "publisher", "title", "published",
              "version", "url", "locator", "accessed")
    return [{key: row[key] for key in fields if row.get(key)}
            for row in incident["evidence"]]


def citation(row):
    parts = [str(row[k]) for k in ("author", "publisher", "title", "published", "version",
                                    "description", "locator") if row.get(k)]
    if row.get("accessed"):
        parts.append("Accessed " + str(row["accessed"]))
    return "[" + row["id"] + "] " + " · ".join(dict.fromkeys(parts))


def add_references(document, incident, commit):
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.opc.constants import RELATIONSHIP_TYPE as RT
    from docx.shared import RGBColor

    def link(url):
        p = document.add_paragraph()
        p.style = "Normal"
        run = p.add_run(url)
        run.underline = True
        run.font.color.rgb = RGBColor.from_string("006963")
        node = OxmlElement("w:hyperlink")
        node.set(qn("r:id"), p.part.relate_to(url, RT.HYPERLINK, is_external=True))
        node.append(run._r)
        p._p.append(node)

    document.add_heading("References", 1).paragraph_format.page_break_before = True
    if not incident["evidence"]:
        document.add_paragraph("No evidence sources recorded.")
    for row in references(incident):
        p = document.add_paragraph(citation(row))
        url = row.get("url")
        if url:
            target = urlsplit(url)
            if target.scheme not in ("http", "https") or not target.hostname or target.username is not None:
                raise ValueError("Use an approved public HTTP(S) URL or a protected locator")
            p.paragraph_format.keep_with_next = True
            link(url)
    if commit:
        document.add_heading("Methodology", 2)
        document.add_paragraph("CAM Initiative • VIGIL taxonomy and Harm Impact Matrix")
        link("https://github.com/CAM-Initiative/Vigil/tree/" + commit + "/vigil")


def render_word(assessment, destination):
    """Use the result of assess, validate_ai_report or validate_draft."""
    review = assessment.get("review_packet", {})
    execution = dict(analytical_status=assessment["methodology_review"]["status"],
                     human_review_status=review.get("human_review", {}).get("status", "not recorded"),
                     source_commit=assessment["taxonomy_source_commit"], stages=review.get("stages", []),
                     outstanding_work=review.get("outstanding_work", []),
                     validation=[assessment["review_status"]])
    return render_document(dict(incident=assessment, execution=execution,
                                derived_him=assessment.get("harm_impact_assessment"),
                                external_review=dict(status="not implemented in standalone SDK", candidates=[])),
                           destination, execution["analytical_status"])


def render_document(report, destination, analytical_status):
    from docx import Document
    from docx.shared import Pt, RGBColor
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    i, e, x = report["incident"], report["execution"], report["external_review"]
    d = Document()
    normal = d.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(11)
    for name in ("Title", "Heading 1", "Heading 2"):
        d.styles[name].font.name = "Calibri"
        d.styles[name].font.color.rgb = RGBColor.from_string("183047")
    d.sections[0].header.paragraphs[0].text = "VIGIL ALIGNMENT METHODOLOGY | ORGANISATION-OWNED REPORT"
    footer = d.sections[0].footer.paragraphs[0]
    label = "Draft for review" if e["human_review_status"] == "not-reviewed" else "Organisation review record"
    footer.text = f"Private investigation | {label} | Not CAM certification"
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    d.add_heading(i["title"], 0)
    d.add_paragraph("AI incident investigation and adjudication report")
    d.add_paragraph(f"Incident: {i['incident_id']} | Organisation: {i['organisation']}")
    d.add_paragraph(f"Date: {i['review_date']} | Reviewer: {i['reviewer']}")
    d.add_paragraph(f"Analytical status: {analytical_status} | Human review: {e['human_review_status']}")
    d.add_paragraph(f"Methodology source commit: {e['source_commit']}")
    q = i.get("review_packet", {})
    d.add_paragraph(f"Taxonomy: {q.get('taxonomy_version', i.get('taxonomy_version', 'not established'))}")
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
    for episode in i["episodes"]:
        d.add_paragraph(f"{episode['id']} — {episode['description']}", style="Heading 2")
        for fact in q.get("source_propositions", []):
            if fact["episode_id"] == episode["id"] and fact["disposition"] == "material":
                d.add_paragraph(f"{fact['chronology']} — {fact['fact']} [{', '.join(fact['evidence_refs'])}]")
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
    h = report.get("derived_him") or e.get("derived_him")
    validated = bool(h)
    if not h:
        d.add_paragraph("Derived severity not validated. See the input HIM packet and validation record; no severity is inferred by this renderer.")
        h = i.get("harm_impact_assessment")
    if h:
        d.add_paragraph(f"Methodology: {h.get('methodology_version', 'not recorded')} | Pathway: {h.get('assessment_pathway', 'not established')}")
        if validated:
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
    interpretation = report.get("interpretation") or {}
    section("Integrated interpretation", report.get("integrated_interpretation") or interpretation.get("conclusion") or i["summary"])
    section("Proposed corrective actions and verification")
    lines(report.get("recommended_actions") or interpretation.get("proposed_checks", []))
    section("Review coverage, outstanding work and validation")
    for r in e["stages"]:
        d.add_paragraph(f"{r['stage']}: {r['status']} — {r['basis']}" + (f"; {r['remaining_action']}" if r.get("remaining_action") else ""), style="List Bullet")
    lines(e.get("outstanding_work", []))
    for v in e.get("validation", []):
        d.add_paragraph(str(v.get("review_status") or v.get("status") or v.get("limitation") or "See structured validation record") if isinstance(v, dict) else str(v))
    section("Human review and sign-off")
    d.add_paragraph("Human review: " + e["human_review_status"])
    d.add_paragraph("Organisation-owned assessment. Not independent verification, legal advice, compliance certification or CAM endorsement.")
    d.add_paragraph("Detailed criterion, source-proposition and prior-decision audit is retained in the authorised investigation workspace; the structured JSON is supplied when requested.")
    add_references(d, i, e["source_commit"])
    d.save(destination)
    # Verify the actual OOXML can be reopened.
    check = Document(destination)
    if i["title"] not in [p.text for p in check.paragraphs]:
        raise ValueError("Word report read-back failed")
    return destination
