"""Local, non-certifying integration closure check; no evidence transmission."""
STAGES = ("preflight", "evidence", "factual_record", "taxonomy", "negative_challenge",
          "prior_reconciliation", "harm", "external_requirements", "interpretation", "validation")
DONE = {"completed", "completed-evidence-limited"}
STATES = DONE | {"pending", "in-progress", "blocked"}

def closure(execution):
    """Check declared work state, independently of human attestation and reasoning mode."""
    if execution.get("pathway") not in {"independent", "observatory"}:
        raise ValueError("Select a pathway")
    rows = execution["stages"]
    if [r["stage"] for r in rows] != list(STAGES):
        raise ValueError("Record all required stages once in order")
    pending = []
    for r in rows:
        status = r["status"]
        if status not in STATES:
            raise ValueError("Unknown stage status")
        if not str(r.get("basis", "")).strip():
            raise ValueError("Record actual stage basis")
        if status in DONE and not r.get("audit_refs"):
            raise ValueError("Completed stage requires actual audit references")
        if status in {"completed-evidence-limited", "blocked", "pending", "in-progress"} and not r.get("remaining_action"):
            raise ValueError("Record limitation, recovery or next action")
        if status not in DONE and r["stage"] != "validation":
            pending.append(r["stage"])
    if execution.get("outstanding_work"):
        pending.append("outstanding_work")
    status = "partial" if pending else ("completed-evidence-limited" if any(r["status"] == "completed-evidence-limited" for r in rows if r["stage"] != "validation") else "completed")
    if execution.get("analytical_status") != status:
        raise ValueError("Declared analytical status contradicts recorded stages")
    return {"analytical_status": status, "pending": pending,
            "validation_stage": rows[-1]["status"],
            "limitation": "Declared state only; not semantic certification or human attestation."}
