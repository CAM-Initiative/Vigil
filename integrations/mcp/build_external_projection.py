"""Build a private development external projection from the exact Git commit.

Distribution requires separate approval of the external data and licence.
Does not include incident records, private evidence or raw source artefacts.
"""
import argparse
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = "vigil/external_governance/requirements"

def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args], text=True, encoding="utf-8")

def build(commit):
    commit = git("rev-parse", commit + "^{commit}").strip()
    def read(path):
        return json.loads(git("show", f"{commit}:{path}"))
    relationships = [r for r in read(BASE + "/taxonomy-relationships.json")["relationships"]
                     if r["review_status"] == "supported" and r["strength"] in {"direct", "strong-supporting"}]
    index = read(BASE + "/requirements-index.json")["requirements"]
    wanted = {r["requirement_id"] for r in relationships}
    shards = {f"{BASE}/requirements/{r['external_source_id']}/{r['source_version']}.json"
              for r in index if r["requirement_id"] in wanted}
    requirements = [r for path in sorted(shards) for r in read(path) if r["requirement_id"] in wanted]
    if {r["requirement_id"] for r in requirements} != wanted or len(requirements) != len(wanted):
        raise ValueError("Missing or duplicate external requirement records")
    # Exact canonical analytical propositions with source metadata and qualifications.
    # Do not export unrelated registry entries or raw third-party evidence.
    return {"projection_version": "1.0", "source_commit": commit,
            "distribution_status": "private-development-review-required",
            "relationships": relationships, "requirements": requirements}

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--ref", default="HEAD")
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    a.output.write_text(json.dumps(build(a.ref), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
