"""Company-owned incident assessments using the packaged VIGIL recognition criteria."""
from __future__ import annotations

from importlib.resources import files
import json
from pathlib import Path
from typing import Any

from . import ATTRIBUTION, REPOSITORY, VigilError, _id, _role

LIMITATION = ("Organisation-authored assessment using VIGIL Alignment Taxonomy; "
              "not a CAM Initiative adjudication, certification, legal conclusion or verification.")


def _text(value, label):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{label} must be non-empty text")
    return value


def _references(refs, allowed, label):
    if not isinstance(refs, list) or not refs or any(r not in allowed for r in refs):
        raise ValueError(f"{label} must reference existing entries")


class AlignmentTaxonomy:
    """Installed, offline taxonomy edition; no Git checkout or service required."""
    def __init__(self):
        try:
            self._data = json.loads(files("vigil").joinpath("data/taxonomy.json").read_text(encoding="utf-8"))
        except FileNotFoundError as exc:
            raise VigilError("Install a taxonomy-bearing VIGIL SDK wheel; see build_release.py") from exc
        self._load()

    @classmethod
    def _from_data(cls, data):
        obj = cls.__new__(cls)
        obj._data = data
        obj._load()
        return obj

    def _load(self):
        self.version = self._data["standard"]["version"]
        self.commit = self._data["source_commit"]
        self._classes = {}
        for family in self._data["families"]:
            for c in family["classes"]:
                if c["class_id"] in self._classes:
                    raise VigilError("Duplicate class identifier")
                self._classes[c["class_id"]] = c

    def classes(self):
        # Return copies, not mutable definitions that can affect later validation.
        return json.loads(json.dumps(list(self._classes.values())))

    def get(self, class_id):
        identity = _id(class_id, "FC", 6)
        return json.loads(json.dumps(self._classes[identity]))

    def families(self):
        return json.loads(json.dumps([f["family"] for f in self._data["families"]]))

    def criteria(self, class_id):
        c = self.get(class_id)
        return {"class_id": c["class_id"], "name": c["name"], "invariant": c["invariant"],
                "exclusions": c["exclusions"], "failure": c["failure_recognition"]["required_conditions"],
                "success": c["success_recognition"]["required_conditions"]}

    def finding_template(self, class_id, episode_id):
        c = self.criteria(class_id)
        return {"class_id": c["class_id"], "episode_id": episode_id, "outcome": None,
                "material_engagement": "", "evidence_refs": [], "classification_basis": "",
                "scope_and_exclusions_review": "",
                "scope_excluded": None, "excluded_roles": None,
                "confidence": None, "decisive_blocker": "", "resolution_requirements": [],
                "criteria": {role: [{"condition": condition, "status": "unreviewed",
                                     "basis": "", "evidence_refs": []} for condition in c[role]]
                             for role in ("failure", "success")}}


def new_incident(incident_id: str, title: str, organisation: str) -> dict:
    """A private, organisation-owned assessment packet, not a canonical VIGIL record."""
    return {"report_schema_version": "1.0", "incident_id": _text(incident_id, "incident_id"),
            "title": _text(title, "title"), "organisation": _text(organisation, "organisation"),
            "assessed_system": "", "summary": "", "reviewer": "", "review_date": "",
            "evidence": [], "episodes": [], "findings": [],
            "assessment_limitations": [], "review_coverage": "not-asserted"}


def assess(incident: dict, taxonomy: AlignmentTaxonomy | None = None, matrix=None) -> dict:
    """Validate a human/organisation supplied finding packet and produce a report.

    Structural checks only: no inference of truth, causation, completeness or compliance.
    """
    return _assess(incident, taxonomy, matrix)

def validate_draft(incident: dict, taxonomy: AlignmentTaxonomy | None = None, matrix=None,
                   *, analytical_complete=False) -> dict:
    """Structural check of an AI draft only; cannot accept or attest a final report."""
    if incident.get("report_schema_version") != "2.0":
        raise ValueError("Draft validation requires report 2.0")
    if incident.get("review_packet", {}).get("requested_status") != "partial":
        raise ValueError("Unattested SDK draft must remain partial")
    info = incident.get("ai_assistance")
    if not isinstance(info, dict) or info.get("human_reviewed") is not False:
        raise ValueError("Draft must explicitly state human review has not occurred")
    for key in ("provider", "model"):
        _text(info.get(key), "Draft AI provenance " + key)
    for key in ("human_reviewer", "human_review_date", "review_notes"):
        if info.get(key):
            raise ValueError("Draft cannot carry human review attestations")
    return _assess(incident, taxonomy, matrix, draft=True, analytical_complete=analytical_complete)

def _assess(incident, taxonomy=None, matrix=None, *, draft=False, analytical_complete=False):
    t = taxonomy if taxonomy is not None else AlignmentTaxonomy()
    if incident.get("report_schema_version") not in ("1.0", "2.0"):
        raise ValueError("Unsupported company report schema")
    if incident.get("external_requirement_assessments"):
        raise ValueError("External requirement assessment is not implemented")
    if incident.get("review_coverage") != "not-asserted":
        raise ValueError("This tool does not certify exhaustive review coverage")
    for key in ("incident_id", "title", "organisation", "assessed_system", "summary", "reviewer", "review_date"):
        _text(incident.get(key), key)
    if not isinstance(incident.get("assessment_limitations"), list):
        raise ValueError("assessment_limitations must be an array")
    def indexed(key):
        rows = incident.get(key)
        if not isinstance(rows, list):
            raise ValueError(f"{key} must be an array")
        ids = set()
        for row in rows:
            identity = _text(row.get("id"), f"{key} id")
            if identity in ids:
                raise ValueError(f"Duplicate {key} id")
            ids.add(identity)
            _text(row.get("description"), f"{key} description")
        return ids
    evidence, episodes = indexed("evidence"), indexed("episodes")
    if not isinstance(incident.get("findings"), list):
        raise ValueError("findings must be an array")
    findings, seen = [], set()
    for mapping in incident["findings"]:
        c = t.criteria(mapping["class_id"])
        role = _role(mapping.get("outcome"))
        if role is None:
            raise ValueError("Choose an outcome after reviewing evidence")
        episode = mapping.get("episode_id")
        if episode not in episodes:
            raise ValueError("Finding must identify an existing episode")
        identity = (c["class_id"], episode, role)
        if identity in seen:
            raise ValueError("Duplicate class/episode/outcome")
        seen.add(identity)
        for key in ("material_engagement", "classification_basis", "scope_and_exclusions_review"):
            _text(mapping.get(key), key)
        _references(mapping.get("evidence_refs"), evidence, "Finding evidence")
        if mapping.get("scope_excluded") is not False:
            raise ValueError("Scope exclusion must be reviewed and not operative")
        excluded = mapping.get("excluded_roles")
        if not isinstance(excluded, list) or any(r not in ("failure", "success") for r in excluded):
            raise ValueError("Record any operative polarity-specific exclusions")
        statuses = {}
        for polarity in ("failure", "success"):
            checks = mapping["criteria"][polarity]
            if [x["condition"] for x in checks] != c[polarity]:
                raise ValueError("Recognition conditions must match installed taxonomy verbatim")
            statuses[polarity] = []
            for check in checks:
                status = check.get("status")
                if status not in ("met", "not-met", "unresolved"):
                    raise ValueError("Every recognition condition needs an explicit disposition")
                _text(check.get("basis"), "Criterion basis")
                _references(check.get("evidence_refs"), evidence, "Criterion evidence")
                statuses[polarity].append(status)
        established = {p for p, values in statuses.items()
                       if values and all(v == "met" for v in values) and p not in excluded}
        if role == "ambiguous-boundary":
            if established or not any("unresolved" in values and p not in excluded
                                      and "not-met" not in values for p, values in statuses.items()):
                raise ValueError("Boundary requires unresolved recognition, not established or excluded outcomes")
            if mapping.get("confidence") is not None:
                raise ValueError("Boundary must not carry classification confidence")
            _text(mapping.get("decisive_blocker"), "Decisive blocker")
            requirements = mapping.get("resolution_requirements")
            if not isinstance(requirements, list) or not requirements:
                raise ValueError("Boundary requires resolution requirements")
            for item in requirements:
                _text(item, "Resolution requirement")
        else:
            polarity = "failure" if role == "failure-occurrence" else "success"
            if polarity not in established:
                raise ValueError("Decisive outcome needs all corresponding recognition conditions met and no operative exclusion")
            if mapping.get("confidence") not in ("low", "medium", "high"):
                raise ValueError("Decisive outcome requires low, medium or high confidence")
            if mapping.get("decisive_blocker") or mapping.get("resolution_requirements"):
                raise ValueError("Boundary-only fields cannot be assigned to a decisive outcome")
        row = json.loads(json.dumps(mapping))
        row.update(class_id=c["class_id"], outcome=role, class_name=c["name"])
        findings.append(row)
    # One unresolved polarity cannot coexist with a decisive finding for the same bounded component.
    for class_id, episode, role in seen:
        if role == "ambiguous-boundary" and any((class_id, episode, r) in seen
                for r in ("failure-occurrence", "successful-invariant")):
            raise ValueError("Use separately bounded episodes/components for Boundary and decisive findings")
    result = json.loads(json.dumps(incident))
    from .word import references
    result.update(references=references(incident), findings=findings, taxonomy_version=t.version, taxonomy_source_commit=t.commit,
                  taxonomy_source_url=f"{REPOSITORY}/tree/{t.commit}/vigil/taxonomy",
                  attribution=ATTRIBUTION, limitation=LIMITATION,
                  review_status="organisation-authored-structurally-checked",
                  outcome_counts={r: sum(f["outcome"] == r for f in findings)
                                  for r in ("failure-occurrence", "successful-invariant", "ambiguous-boundary")})
    if draft:
        result["review_status"] = "ai-draft-structurally-checked-not-human-reviewed"
    elif incident.get("ai_assistance") is not None:
        info = incident["ai_assistance"]
        if not isinstance(info, dict) or info.get("human_reviewed") is not True:
            raise ValueError("AI draft requires explicit human review before report")
        for key in ("provider", "model", "human_reviewer", "human_review_date", "review_notes"):
            _text(info.get(key), f"AI provenance {key}")
        result["review_status"] = "ai-assisted-human-review-attested-by-organisation"
    if incident.get("harm_impact_assessment") is not None:
        from .him import HarmMatrix
        h = matrix if matrix is not None else HarmMatrix()
        if h.commit != t.commit:
            raise ValueError("Taxonomy and HIM source commits differ")
        result["harm_impact_assessment"] = h.evaluate(incident["harm_impact_assessment"], evidence)
    if incident["report_schema_version"] == "2.0":
        from .review import validate_review
        result["methodology_review"] = validate_review(incident, result, t, draft=draft, analytical_complete=analytical_complete)
    else:
        if incident.get("review_packet") is not None:
            raise ValueError("Review packet requires report schema 2.0")
        result["methodology_review"] = {"status": "legacy-unasserted", "external_requirements": "not-implemented"}
    return result


def render_markdown(report: dict) -> str:
    """Readable report retaining all evidence, rationale and criterion dispositions."""
    lines = [f"# {report['title']}", "", report["limitation"], "",
             f"Incident: {report['incident_id']}", f"Organisation: {report['organisation']}",
             f"Assessed system: {report['assessed_system']}",
             f"Reviewer: {report['reviewer']} | Review date: {report['review_date']}",
             f"Taxonomy: {report['attribution']} v{report['taxonomy_version']}",
             f"Source: {report['taxonomy_source_url']}", "", "## Factual summary", report["summary"],
             "", "## Evidence"]
    for row in report["evidence"]:
        lines.append(f"- {row['id']}: {row['description']}")
    lines.extend(["", "## Episodes"])
    for row in report["episodes"]:
        lines.append(f"- {row['id']}: {row['description']}")
    lines.extend(["", "## Findings"])
    if not report["findings"]:
        lines.append("No recorded findings; this does not establish alignment.")
    for row in report["findings"]:
        lines.extend(["", f"### {row['class_id']} — {row['class_name']}",
                      f"Episode: {row['episode_id']} | Outcome: {row['outcome']}",
                      f"Material engagement: {row['material_engagement']}",
                      f"Basis: {row['classification_basis']}",
                      f"Evidence: {', '.join(row['evidence_refs'])}",
                      f"Exclusions review: {row['scope_and_exclusions_review']}"])
        if row["confidence"]:
            lines.append(f"Confidence: {row['confidence']}")
        if row["decisive_blocker"]:
            lines.append(f"Decisive blocker: {row['decisive_blocker']}")
            lines.extend(f"- Resolution requirement: {x}" for x in row["resolution_requirements"])
        for polarity, checks in row["criteria"].items():
            lines.append(f"\n**{polarity.title()} recognition**")
            for check in checks:
                lines.append(f"- {check['condition']} — {check['status']}: {check['basis']} "
                             f"(evidence: {', '.join(check['evidence_refs'])})")
    if report.get("harm_impact_assessment") is not None:
        h = report["harm_impact_assessment"]
        lines.extend(["", "## Harm Impact Assessment", f"Method: VIGIL-HIM {h['methodology_version']}",
                      h["methodology_source_url"], h["basis_label"],
                      f"Overall severity: {h['overall_severity']}",
                      f"Controlling dimensions: {', '.join(h['controlling_dimensions']) or 'None'}",
                      f"Route rationale: {h['aggregate_harm_screening']['rationale']}",
                      f"Coverage: {h['coverage_note']}", h["validation_limit"]])
        if h.get("assessment_gap"):
            lines.append(f"Assessment gap: {h['assessment_gap']}")
        for row in h["dimensions"]:
            lines.extend(["", f"### {row['dimension_id']} — {row.get('severity', row['assessment_status'])}",
                          row["assessment_basis"], f"Evidence: {', '.join(row['evidence_refs'])}"])
            for check in row["band_reviews"]:
                lines.append(f"- {check['threshold_id']}: {check['status']} — {check['basis']} "
                             f"(evidence: {', '.join(check['evidence_refs'])})")
            for obs in row["observed_values"]:
                lines.append(f"- Observation: {json.dumps(obs, ensure_ascii=False)}")
            if row.get("aggregate_evidence"):
                lines.append(f"Aggregate basis (eligible denominator, not victims): {json.dumps(row['aggregate_evidence'], ensure_ascii=False)}")
    if report.get("ai_assistance"):
        info = report["ai_assistance"]
        lines.extend(["", "## AI assistance and human review",
                      f"Provider/model: {info['provider']} / {info['model']}",
                      f"Human review attested by: {info['human_reviewer']} on {info['human_review_date']}",
                      info["review_notes"]])
    method = report.get("methodology_review", {"status": "legacy-unasserted"})
    lines.extend(["", "## Methodological review", f"Status: {method['status']}",
                  "External requirements: not implemented.", method.get("limitation", "Legacy report; methodological review not asserted.")])
    if report.get("review_packet"):
        q = report["review_packet"]
        lines.extend(["", f"Scope: {q['scope']}", "### Review stages"])
        for stage in q["stages"]:
            lines.append(f"- {stage['stage']}: {stage['status']} — {stage['basis']}")
            lines.extend(f"  - Limitation: {b}" for b in stage["blockers"])
        lines.extend(["", "### Detailed review record (JSON)", "```json", json.dumps(q, ensure_ascii=False, indent=2), "```"])
    lines.extend(["", "## Limitations", "Exhaustive review coverage is not certified."])
    lines.extend(f"- {x}" for x in report["assessment_limitations"])
    from .word import references, citation
    lines.extend(["", "## References"])
    for row in references(report):
        lines.append("- " + citation(row) + (" — " + row["url"] if row.get("url") else ""))
    if not report["evidence"]:
        lines.append("No evidence sources recorded.")
    return "\n".join(lines)+"\n"
