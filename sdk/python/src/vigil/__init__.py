"""Read-only, commit-pinned access to authorised VIGIL Observatory materials."""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path
from typing import Any

__version__ = "0.1.0"
ATTRIBUTION = "CAM Initiative and VIGIL Observatory"
REPOSITORY = "https://github.com/CAM-Initiative/Vigil"
ROLES = {
    "failure": "failure-occurrence",
    "success": "successful-invariant",
    "boundary": "ambiguous-boundary",
}
INDEX = "vigil/VIGIL.Incidents.Index.json"
TAXONOMY = "vigil/taxonomy/VIGIL.FailureTaxonomy.Index.json"
FAMILIES = "vigil/taxonomy/families/"
REQUIREMENTS = "vigil/external_governance/requirements/requirements/"
CROSSWALK = "vigil/external_governance/requirements/taxonomy-relationships.json"


class VigilError(Exception):
    """Snapshot or data-contract error."""


def _id(value: str, kind: str, width: int) -> str:
    match = re.fullmatch(r"(?:VIGIL-)?"+kind+r"-(\d{1,"+str(width)+r"})", value.upper())
    if not match:
        raise ValueError(f"Invalid {kind} identifier: {value!r}")
    return f"VIGIL-{kind}-{int(match[1]):0{width}d}"


def _role(value: str | None) -> str | None:
    if value is None:
        return None
    result = ROLES.get(value, value)
    if result not in ROLES.values():
        raise ValueError(f"Unknown taxonomy outcome: {value!r}")
    return result


def _rows(value: Any, key: str) -> list[dict]:
    if not isinstance(value, dict) or not isinstance(value.get(key), list):
        raise VigilError(f"Expected a {key!r} array")
    rows = value[key]
    if not all(isinstance(row, dict) for row in rows):
        raise VigilError(f"Invalid entries in {key!r}")
    return rows


class Vigil:
    """Read from a local, authorised Git checkout; never downloads or uploads data.

    permission_confirmed acknowledges existing permission, not a new licence.
    Each instance resolves one immutable commit; working-tree edits are ignored.
    """
    def __init__(self, checkout: str | Path, *, ref: str = "HEAD",
                 permission_confirmed: bool = False):
        if permission_confirmed is not True:
            raise PermissionError(
                "Substantive reuse requires existing written permission from CAM Initiative. "
                "See LICENSE.md or contact research@cam-initiative.org."
            )
        self.checkout = Path(checkout).resolve()
        self._commit = self._git("rev-parse", "--verify", "--end-of-options", ref+"^{commit}").strip()
        if not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", self._commit):
            raise VigilError("Git did not resolve an immutable commit")
        self._json(INDEX)
        self.incidents = Incidents(self)
        self.taxonomy = Taxonomy(self)
        self.governance = Governance(self)

    @property
    def commit(self) -> str:
        return self._commit

    def _git(self, *args: str) -> str:
        try:
            return subprocess.run(["git", "-C", str(self.checkout), *args],
                                  check=True, capture_output=True, encoding="utf-8",
                                  timeout=60).stdout
        except (OSError, subprocess.SubprocessError) as exc:
            raise VigilError(f"Git snapshot read failed: {args[0]}") from exc

    def _json(self, path: str) -> Any:
        try:
            return json.loads(self._git("show", f"{self.commit}:{path}"))
        except json.JSONDecodeError as exc:
            raise VigilError(f"Invalid JSON: {path}") from exc

    def _paths(self, prefix: str) -> list[str]:
        return self._git("ls-tree", "-r", "--name-only", self.commit, "--", prefix).splitlines()

    def provenance(self, path: str = INDEX) -> dict:
        # Only accept an existing tracked VIGIL path; never interpolate external URLs.
        if not path.startswith("vigil/") or path not in self._paths("vigil/"):
            raise ValueError("Not a tracked VIGIL path")
        return {"attribution": ATTRIBUTION, "commit": self.commit,
                "taxonomy_version": self.taxonomy.version,
                "url": f"{REPOSITORY}/blob/{self.commit}/{path}",
                "licence_url": f"{REPOSITORY}/blob/{self.commit}/LICENSE.md"}


class Incidents:
    def __init__(self, client: Vigil):
        self.client = client

    def _index(self) -> list[dict]:
        doc = self.client._json(INDEX)
        records = _rows(doc, "records")
        ids = [r.get("id") for r in records]
        if len(records) != doc.get("record_count") or len(set(ids)) != len(ids):
            raise VigilError("Incident index count or identity mismatch")
        if any(not isinstance(i, str) or not re.fullmatch(r"VIGIL-INC-\d{6}", i) for i in ids):
            raise VigilError("Invalid incident index identity")
        return records

    def get(self, incident_id: str) -> dict:
        identity = _id(incident_id, "INC", 6)
        if identity not in {row["id"] for row in self._index()}:
            raise KeyError(identity)
        record = self.client._json(f"vigil/records/incidents/{identity}.json")
        if not isinstance(record, dict) or record.get("id") != identity:
            raise VigilError("Incident identity mismatch")
        return record

    def search(self, *, fidelity_class: str | None = None,
               outcome: str | None = None, platform: str | None = None,
               query: str | None = None) -> list[dict]:
        """Return matching index rows; class and outcome must match the SAME mapping."""
        class_id = _id(fidelity_class, "FC", 6) if fidelity_class else None
        role = _role(outcome)
        found = []
        for row in self._index():
            if platform and platform.casefold() not in str(row.get("platform_or_vendor", "")).casefold():
                continue
            if query and query.casefold() not in " ".join(
                str(x) for x in [row.get("id"), row.get("title"), *row.get("search_terms", [])]
            ).casefold():
                continue
            if class_id or role:
                mappings = [row.get("primary_classification"), *row.get("secondary_classifications", [])]
                if not any(isinstance(m, dict)
                           and (class_id is None or m.get("class_id") == class_id)
                           and (role is None or m.get("classification_role") == role)
                           for m in mappings):
                    continue
            found.append(row)
        return found

    def citation(self, incident_id: str) -> dict:
        record = self.get(incident_id)
        result = self.client.provenance(f"vigil/records/incidents/{record['id']}.json")
        result.update(incident_id=record["id"],
                      record_version=record.get("record_identity", {}).get("version"),
                      incident_taxonomy=record.get("taxonomy_classification"))
        # Preserve the historical edition and findings, not just current taxonomy metadata.
        return result

    def counts(self, *, fidelity_class: str | None = None) -> dict:
        """Incident counts per outcome, non-exclusive; mixed outcomes can overlap."""
        return {role: len(self.search(fidelity_class=fidelity_class, outcome=role))
                for role in ROLES.values()}


class Taxonomy:
    def __init__(self, client: Vigil):
        self.client = client

    @property
    def version(self) -> str:
        return self.client._json(TAXONOMY)["standard"]["version"]

    def families(self) -> list[dict]:
        return [doc["family"] for doc in self._documents()]

    def _documents(self):
        paths = [p for p in self.client._paths(FAMILIES)
                 if re.fullmatch(r"vigil/taxonomy/families/VIGIL-FF-\d{4}-[^/]+\.json", p)]
        if not paths:
            raise VigilError("No canonical taxonomy family files")
        for path in paths:
            doc = self.client._json(path)
            if doc["standard"]["version"] != self.version:
                raise VigilError(f"Taxonomy edition mismatch: {path}")
            yield doc

    def classes(self, *, family: str | None = None) -> list[dict]:
        family_id = _id(family, "FF", 4) if family else None
        return [row for doc in self._documents()
                if family_id is None or doc["family"]["family_id"] == family_id
                for row in _rows(doc, "classes")]

    def get(self, fidelity_class: str) -> dict:
        identity = _id(fidelity_class, "FC", 6)
        matches = [c for c in self.classes() if c["class_id"] == identity]
        if not matches:
            raise KeyError(identity)
        if len(matches) != 1:
            raise VigilError("Duplicate fidelity class")
        return matches[0]


class Governance:
    def __init__(self, client: Vigil):
        self.client = client

    def relationships(self, *, fidelity_class: str | None = None,
                      requirement_id: str | None = None) -> list[dict]:
        identity = _id(fidelity_class, "FC", 6) if fidelity_class else None
        return [r for r in _rows(self.client._json(CROSSWALK), "relationships")
                if (identity is None or r.get("class_id") == identity)
                and (requirement_id is None or r.get("requirement_id") == requirement_id)]

    def assessments(self, incident_id: str, *, requirement_id: str | None = None) -> list[dict]:
        record = self.client.incidents.get(incident_id)
        rows = record.get("external_requirement_assessments", [])
        return [r for r in rows if requirement_id is None or r.get("requirement_id") == requirement_id]

    def requirement(self, requirement_id: str) -> dict:
        if not re.fullmatch(r"EXTREQ-[0-9A-F]{16}", requirement_id):
            raise ValueError("Invalid EXTREQ identifier")
        matches = []
        for path in self.client._paths(REQUIREMENTS):
            if not re.fullmatch(r"vigil/external_governance/requirements/requirements/[^/]+/[^/]+\.json", path):
                continue
            rows = self.client._json(path)
            if not isinstance(rows, list):
                raise VigilError(f"Invalid requirement shard: {path}")
            matches.extend(r for r in rows if r.get("requirement_id") == requirement_id)
        if not matches:
            raise KeyError(requirement_id)
        if len(matches) != 1:
            raise VigilError("Duplicate external requirement")
        return matches[0]


__all__ = ["Vigil", "VigilError", "ATTRIBUTION", "__version__"]
