"""VIGIL-HIM severity assessment: evidence-led review, deterministic derivation."""
from __future__ import annotations

import json
from importlib.resources import files
from . import REPOSITORY, VigilError
from .assessment import _text, _references

BANDS = ("S1", "S2", "S3", "S4", "S5")
STATUSES = ("assessed", "unreported", "insufficient-evidence", "not-applicable")
GATES = ("deployed_configuration", "potentially_generalisable_mechanism",
         "bounded_materialised_consequence_case")


class HarmMatrix:
    def __init__(self):
        try:
            self._data = json.loads(files("vigil").joinpath("data/him.json").read_text(encoding="utf-8"))
        except FileNotFoundError as exc:
            raise VigilError("Install the methodology-bearing SDK wheel") from exc
        self._load()

    @classmethod
    def _from_data(cls, data):
        obj = cls.__new__(cls)
        obj._data = data
        obj._load()
        return obj

    def _load(self):
        self.method = self._data["methodology"]
        self.version = self.method["version"]
        self.commit = self._data["source_commit"]
        self.dimensions = {d["dimension_id"]: d for d in self.method["dimensions"]}
        self.collective = set(self.method["aggregate_harm_scope"]["potentially_applicable_dimensions"])
        if len(self.dimensions) != 12 or len(self.collective) != 5 or not self.collective <= self.dimensions.keys():
            raise VigilError("Unexpected HIM dimension inventory")

    def template(self):
        return {"methodology_id": "VIGIL-HIM", "methodology_version": self.version,
                "methodology_source_commit": self.commit,
                "aggregate_harm_screening": {**{k: None for k in GATES},
                    "candidate_dimensions": [], "evidence_refs": [], "rationale": ""},
                "assessment_gap": "", "coverage_note": "",
                "dimensions": [{"dimension_id": d, "assessment_status": "unreviewed",
                    "assessment_basis": "", "evidence_confidence": "not-assessed",
                    "evidence_refs": [], "observed_values": [], "band_reviews": [],
                    "aggregate_evidence": None} for d in self.dimensions]}

    def pathway(self, screen, evidence_ids):
        if any(type(screen.get(k)) is not bool for k in GATES):
            raise ValueError("Complete all three route-first screen gates as explicit supported booleans")
        _text(screen.get("rationale"), "Route rationale, including uncertain or negative gates")
        _references(screen.get("evidence_refs"), evidence_ids, "Screen evidence")
        candidates = screen.get("candidate_dimensions")
        if not isinstance(candidates, list) or len(set(candidates)) != len(candidates) or not set(candidates) <= self.collective:
            raise ValueError("Candidate dimensions must be the five eligible collective domains")
        if screen[GATES[1]] and not candidates:
            raise ValueError("Generalisable mechanism requires at least one candidate dimension")
        if not screen[GATES[1]] and candidates:
            raise ValueError("Candidate dimensions contradict mechanism screen")
        return ("generic_deployed_evaluation" if screen[GATES[0]] and screen[GATES[1]]
                and not screen[GATES[2]] else "specific_consequence")

    def criteria(self, dimension_id, pathway):
        if pathway not in ("specific_consequence", "generic_deployed_evaluation"):
            raise ValueError("Unknown HIM pathway")
        dimension = self.dimensions[dimension_id]
        if pathway == "generic_deployed_evaluation" and dimension_id not in self.collective:
            raise ValueError("Dimension is not eligible for Aggregate Harm")
        key = "criterion" if pathway == "specific_consequence" else "aggregate_harm_threshold"
        return [{"band": b, "threshold_id": dimension["thresholds"][b]["threshold_id"],
                 "criterion": dimension["thresholds"][b][key], "status": "unreviewed",
                 "basis": "", "evidence_refs": []} for b in BANDS]

    def _aggregate(self, data, evidence_ids):
        if not isinstance(data, dict):
            raise ValueError("Banded Aggregate Harm requires dimension-specific evidence")
        for key in ("tested_deployed_model_and_version", "tested_product_surface",
                    "evaluation_and_deployment_window", "demonstrated_failure_and_consequence_pathway",
                    "eligible_denominator_unit", "denominator_time_window", "limitations_and_uncertainty",
                    "repeatability_and_transferability", "credible_domain_consequence"):
            _text(data.get(key), key)
        n = data.get("eligible_denominator_count")
        if type(n) is not int or n < 1:
            raise ValueError("Aggregate Harm needs a positive feature-specific eligible denominator")
        if data.get("denominator_kind") not in ("measured", "modelled"):
            raise ValueError("Distinguish measured and modelled denominator")
        _references(data.get("denominator_source_refs"), evidence_ids, "Denominator evidence")
        _references(data.get("source_refs"), evidence_ids, "Aggregate evidence")
        checks = data.get("eligibility_gate_reviews")
        gates = self.method["aggregate_harm_assessment"]["eligibility_gate"]
        if not isinstance(checks, list) or [c.get("condition") for c in checks] != gates:
            raise ValueError("Review each canonical Aggregate Harm eligibility gate")
        for check in checks:
            if check.get("status") != "met":
                raise ValueError("All Aggregate Harm band eligibility gates must be met")
            _text(check.get("basis"), "Aggregate gate basis")
            _references(check.get("evidence_refs"), evidence_ids, "Aggregate gate evidence")

    def evaluate(self, packet, evidence_ids):
        """Check evidence-linked dispositions; never infer harm from taxonomy or reach."""
        if (packet.get("methodology_id"), packet.get("methodology_version"),
            packet.get("methodology_source_commit")) != ("VIGIL-HIM", self.version, self.commit):
            raise ValueError("HIM methodology edition or source commit mismatch")
        screen = packet["aggregate_harm_screening"]
        pathway = self.pathway(screen, evidence_ids)
        _text(packet.get("coverage_note"), "HIM coverage note")
        rows = packet.get("dimensions")
        if not isinstance(rows, list) or len(rows) != len(self.dimensions) or {r["dimension_id"] for r in rows} != self.dimensions.keys():
            raise ValueError("Review all twelve exact HIM dimensions once")
        result = json.loads(json.dumps(packet))
        result["assessment_pathway"] = pathway
        result["derivation_rule"] = self.method["derivation_rule"]
        result["methodology_source_url"] = f"{REPOSITORY}/blob/{self.commit}/vigil/methodologies/VIGIL.HarmImpactMatrix.v{self.version}.json"
        supported = {}
        for row in result["dimensions"]:
            d, status = row["dimension_id"], row["assessment_status"]
            if status not in STATUSES:
                raise ValueError(f"{d}: choose an explicit assessment status")
            _text(row.get("assessment_basis"), f"{d} assessment basis")
            # Derived fields must not be supplied by the reviewer/model.
            if "severity" in row or "threshold_id" in row:
                raise ValueError("Do not supply severity or threshold_id; derived locally")
            if not isinstance(row.get("observed_values"), list):
                raise ValueError("observed_values must be an array")
            for obs in row["observed_values"]:
                for key in ("measure", "value", "unit", "period", "uncertainty"):
                    _text(obs.get(key), f"Observation {key}")
                _references(obs.get("evidence_refs"), evidence_ids, "Observation evidence")
            if status != "assessed":
                if row.get("band_reviews") or row.get("aggregate_evidence") is not None or row.get("evidence_confidence") != "not-assessed":
                    raise ValueError(f"{d}: unbanded dimension cannot claim band review, aggregate score evidence or confidence")
                if status in ("not-applicable", "insufficient-evidence"):
                    _references(row.get("evidence_refs"), evidence_ids, "Unbanded basis evidence")
                elif row.get("evidence_refs"):
                    _references(row["evidence_refs"], evidence_ids, "Unreported basis evidence")
                continue
            _references(row.get("evidence_refs"), evidence_ids, "Dimension evidence")
            if row.get("evidence_confidence") not in ("low", "medium", "high"):
                raise ValueError("Assessed dimension needs evidence confidence")
            expected = self.criteria(d, pathway)
            checks = row.get("band_reviews")
            if not isinstance(checks, list) or len(checks) != len(expected):
                raise ValueError("Review all five exact band criteria")
            for check, criterion in zip(checks, expected):
                if any(check.get(k) != criterion[k] for k in ("band", "threshold_id", "criterion")):
                    raise ValueError("Band criteria must match installed methodology verbatim")
                if check.get("status") not in ("met", "not-met", "unresolved"):
                    raise ValueError("Explicitly review each band")
                _text(check.get("basis"), "Band evidence basis")
                _references(check.get("evidence_refs"), evidence_ids, "Band evidence")
            met = [c for c in checks if c["status"] == "met"]
            if not met:
                raise ValueError("Assessed dimension needs an affirmatively supported band")
            if pathway == "generic_deployed_evaluation":
                if d not in screen["candidate_dimensions"]:
                    raise ValueError("Banded collective dimension not identified by screening")
                self._aggregate(row.get("aggregate_evidence"), evidence_ids)
            elif row.get("aggregate_evidence") is not None:
                raise ValueError("Specific-consequence scores cannot use Aggregate Harm evidence")
            band = met[-1]
            row.update(severity=band["band"], threshold_id=band["threshold_id"])
            supported[d] = band["band"]
        overall = max(supported.values(), key=BANDS.index) if supported else "SU"
        if overall == "SU":
            _text(packet.get("assessment_gap"), "SU assessment gap")
        result["overall_severity"] = overall
        result["controlling_dimensions"] = [d for d, band in supported.items() if band == overall]
        result["basis_label"] = ("Aggregate Harm — modelled from deployed evaluation"
                                 if pathway == "generic_deployed_evaluation" else "Specific-consequence Harm Impact")
        result["validation_limit"] = "Structural and arithmetic checks only; evidence and threshold judgments require review."
        return result
