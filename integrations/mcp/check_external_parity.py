"""Compare portable candidates with actual canonical resolver across all classes.

Development-only local check; no Incident corpus writes.
"""
import argparse
import json
from pathlib import Path
from portable_external import resolve

def check(projection):
    import sys
    root = Path(__file__).resolve().parents[2]
    sys.path.insert(0, str(root / "vigil/scripts"))
    from resolve_clause_external_requirements import resolve_clause
    from external_requirements_io import load_requirements
    from vigil.assessment import AlignmentTaxonomy
    t = AlignmentTaxonomy()
    if projection["source_commit"] != t.commit:
        raise ValueError("Projection and installed SDK source pins differ")
    rel = json.loads((root / "vigil/external_governance/requirements/taxonomy-relationships.json").read_text())["relationships"]
    ids = {r["requirement_id"] for r in load_requirements()}
    count = 0
    for c in t.classes():
        cid = c["class_id"]
        for role in ("failure-occurrence", "successful-invariant", "ambiguous-boundary"):
            clause = {"adjudication_status": "mapped", "taxonomy_relationships": [
                {"class_id": cid, "canonical_taxonomy_mapping": True, "relationship": role}]}
            canonical = resolve_clause(clause, rel, ids)
            portable = resolve({"findings": [{"class_id": cid, "episode_id": "FIXTURE", "outcome": role}]}, projection)
            left = [(r["requirement_id"], r["derived_from_class_ids"], r["relationship_ids"]) for r in canonical]
            right = [(r["requirement_id"], r["class_ids"], r["relationship_ids"]) for r in portable]
            if left != right:
                raise ValueError(f"Resolver parity mismatch: {cid} {role}")
            count += 1
    return count

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("projection", type=Path)
    a = p.parse_args()
    print(f"Canonical/portable resolver parity: {check(json.loads(a.projection.read_text()))} class-role cases")
