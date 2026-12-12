"""Offline resolver and structural validation of independent external review.

Only reviewed relationships and canonical requirement records from a pinned
projection may be used. No network calls, private evidence stays with host.
"""
import json
from pathlib import Path

ROLES = {"failure-occurrence", "successful-invariant", "ambiguous-boundary"}
DONE = {"completed", "completed-evidence-limited"}

def resolve(incident, projection):
    requirements = {r["requirement_id"]: r for r in projection["requirements"]}
    if len(requirements) != len(projection["requirements"]):
        raise ValueError("Duplicate requirement ID")
    by_class = {}
    for r in projection["relationships"]:
        if r["review_status"] == "supported" and r["strength"] in {"direct", "strong-supporting"}:
            if r["requirement_id"] not in requirements:
                raise ValueError("Eligible relationship missing requirement")
            by_class.setdefault(r["class_id"], []).append(r)
    out = {}
    for finding in incident["findings"]:
        if finding["outcome"] not in ROLES:
            raise ValueError("Noncanonical finding role")
        for r in by_class.get(finding["class_id"], []):
            key = (finding["episode_id"], r["requirement_id"])
            row = out.setdefault(key, {"episode_id": key[0], "requirement_id": key[1],
                                      "class_ids": set(), "relationship_ids": set(),
                                      "requirement": requirements[key[1]]})
            row["class_ids"].add(r["class_id"])
            row["relationship_ids"].add(r["relationship_id"])
    return [{**row, "class_ids": sorted(row["class_ids"]), "relationship_ids": sorted(row["relationship_ids"])}
            for _, row in sorted(out.items())]

def validate_external(report, projection):
    ext = report["external_review"]
    commit = report["execution"]["source_commit"]
    if projection["source_commit"] != commit or ext["source_commit"] != commit:
        raise ValueError("External source pin mismatch")
    incident = report["incident"]
    if incident["review_packet"]["source_commit"] != commit:
        raise ValueError("Incident source pin mismatch")
    expected = {(x["episode_id"], x["requirement_id"]): x for x in resolve(incident, projection)}
    seen = set()
    evidence = {r["id"] for r in incident["evidence"]}
    status = ext["status"]
    if status not in DONE | {"pending", "in-progress", "blocked"}:
        raise ValueError("Unknown external review status")
    for row in ext["candidates"]:
        key = (row["episode_id"], row["requirement_id"])
        if key in seen or key not in expected:
            raise ValueError("Duplicate or ineligible external candidate")
        seen.add(key)
        target = expected[key]
        for field in ("class_ids", "relationship_ids"):
            if sorted(row[field]) != target[field]:
                raise ValueError("Incorrect external derivation")
        for field in ("source_version", "external_source_id", "clause_or_control", "normative_force"):
            if row[field] != target["requirement"][field]:
                raise ValueError("External requirement metadata mismatch: " + field)
        if row["disposition"] not in {"aligned", "not-aligned", "boundary", "excluded"}:
            raise ValueError("Unknown external disposition")
        for field in ("relevance_basis", "assessment_basis"):
            if not isinstance(row.get(field), str) or not row[field].strip():
                raise ValueError("Missing independent assessment basis")
        refs = row["evidence_refs"]
        if not refs or any(r not in evidence for r in refs):
            raise ValueError("Invalid external evidence references")
        if row["disposition"] == "boundary" and not str(row.get("decisive_missing_fact", "")).strip():
            raise ValueError("Boundary needs decisive missing fact")
    if status in DONE and seen != set(expected):
        raise ValueError("Incomplete external candidate review")
    if status not in DONE and not ext.get("limitations"):
        raise ValueError("Record external limitations")
    return {"status": status, "eligible": len(expected), "reviewed": len(seen),
            "limitation": "Structural eligibility and coverage only; no semantic certification."}

def main():
    import argparse
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("report", type=Path)
    p.add_argument("projection", type=Path)
    p.add_argument("--resolve", action="store_true")
    a = p.parse_args()
    report = json.loads(a.report.read_text(encoding="utf-8"))
    projection = json.loads(a.projection.read_text(encoding="utf-8"))
    if report["execution"]["source_commit"] != projection["source_commit"]:
        raise ValueError("Source pin mismatch")
    result = resolve(report["incident"], projection) if a.resolve else validate_external(report, projection)
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
