import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
INCIDENTS = ROOT / "vigil" / "records" / "incidents"
SCHEMA = ROOT / "vigil" / "VIGIL.Schema.json"


def load(incident_id: str) -> dict:
    return json.loads((INCIDENTS / f"{incident_id}.json").read_text(encoding="utf-8"))


class RegistrySourceRoleTests(unittest.TestCase):
    def test_schema_admits_explicit_harm_evidence_role(self):
        schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
        self.assertIn("harm-evidence", schema["$defs"]["source_role"]["enum"])

    # Incident-specific evidentiary and severity decisions are research records.
    # Their dated review history is not a permanent validity condition.


if __name__ == "__main__":
    unittest.main()
