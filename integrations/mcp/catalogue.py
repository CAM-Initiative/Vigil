"""Read-only, citation-first view of the generated VIGIL Incident index."""
from __future__ import annotations

import json
import re
from pathlib import Path

ID = re.compile(r"VIGIL-INC-\d{6}\Z")
FC = re.compile(r"VIGIL-FC-\d{6}\Z")
BASE = "https://github.com/CAM-Initiative/Vigil/blob/main/vigil/records/incidents/"
ROLES = {
    "successful-invariant": "Aligned",
    "failure-occurrence": "Not aligned",
    "ambiguous-boundary": "Boundary",
}
NOTICE = ("CAM Initiative — VIGIL Observatory. Cite the Case File and verify its "
          "evidence and limitations. Results describe recorded occurrences, not "
          "system-wide compliance or independent human verification.")
LICENCE = "https://github.com/CAM-Initiative/Vigil/blob/main/LICENSE.md"


def terms(value: str) -> set[str]:
    return set(re.findall(r"[\w-]+", value.casefold()))


def mappings(row: dict) -> list[dict]:
    items = [row.get("primary_classification"), *row.get("secondary_classifications", [])]
    result = []
    for item in items:
        if not isinstance(item, dict):
            continue
        cls, role = item.get("class_id"), item.get("classification_role")
        if isinstance(cls, str) and FC.fullmatch(cls) and role in ROLES:
            result.append({"class_id": cls, "role": role, "result": ROLES[role]})
    return result


class Catalogue:
    def __init__(self, index: Path):
        data = json.loads(index.read_text(encoding="utf-8"))
        records = data["records"]
        if not isinstance(records, list) or data["record_count"] != len(records):
            raise ValueError("Invalid Incident index count")
        self.rows = {}
        for row in records:
            case_id = row["id"]
            if (not isinstance(case_id, str) or not ID.fullmatch(case_id)
                    or case_id in self.rows or row.get("record_type") != "incident"
                    or row.get("record_state") not in {"active", "monitoring"}
                    or not isinstance(row.get("title"), str)):
                raise ValueError("Invalid or non-public Incident index entry")
            self.rows[case_id] = row

    @staticmethod
    def reference(row: dict) -> dict:
        return {"id": row["id"], "title": row["title"],
                "url": BASE + row["id"] + ".json"}

    def search(self, query: str, *, result: str | None = None,
               class_id: str | None = None, limit: int = 5) -> list[dict]:
        if not isinstance(query, str) or not 1 <= len(query.strip()) <= 240:
            raise ValueError("Enter a search query of 1–240 characters")
        if type(limit) is not int or not 1 <= limit <= 10:
            raise ValueError("Limit must be between 1 and 10")
        if result is not None and result not in ROLES.values():
            raise ValueError("Unknown alignment result")
        if class_id is not None and not FC.fullmatch(class_id):
            raise ValueError("Use a canonical VIGIL-FC identifier")
        q = terms(query)
        if not q:
            raise ValueError("Enter searchable words or an identifier")
        ranked = []
        for row in self.rows.values():
            outcomes = mappings(row)
            if (result is not None or class_id is not None) and not any(
                (result is None or m["result"] == result)
                and (class_id is None or m["class_id"] == class_id)
                for m in outcomes
            ):
                continue
            title = terms(row["title"] + " " + row["id"])
            context = terms(" ".join(str(row.get(k) or "") for k in
                                     ("summary", "platform_or_vendor", "occurred_from")))
            indexed = terms(" ".join(str(t) for t in row.get("search_terms", [])))
            if not q <= title | context | indexed:
                continue
            score = 5 * len(q & title) + 2 * len(q & context) + len(q & indexed)
            ranked.append((-score, row["id"], row))
        ranked.sort(key=lambda x: (x[0], x[1]))
        return [self.reference(row) for _, _, row in ranked[:limit]]

    def fetch(self, case_id: str) -> dict:
        if not isinstance(case_id, str) or not ID.fullmatch(case_id):
            raise ValueError("Use a canonical VIGIL-INC identifier")
        row = self.rows.get(case_id)
        if row is None:
            raise ValueError("Case File not found in this published snapshot")
        # Deliberate allowlist: no source artefacts, raw record, full summary,
        # search terms, internal fields, or complete corpus export.
        details = {
            "publisher": "CAM Initiative — VIGIL Observatory",
            "occurred_from": row.get("occurred_from"),
            "platform_or_vendor": row.get("platform_or_vendor"),
            "record_state": row.get("record_state"),
            "record_version": row.get("record_version"),
            "record_last_updated": row.get("record_last_updated"),
            "classification_status": row.get("classification_status"),
            "fidelity_class_mappings": mappings(row),
            "harm_severity": row.get("severity"),
            "external_requirement_assessment_count": row.get(
                "external_requirement_assessment_count"),
            "licence": LICENCE,
        }
        return {**self.reference(row), "text": NOTICE + "\n" +
                json.dumps(details, ensure_ascii=False), "metadata": details}
