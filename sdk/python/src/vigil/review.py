"""Organisation-owned review packet v1.0; structural declarations, never semantic certification."""
from .assessment import _text, _references

STAGES = ("preflight", "evidence", "factual_record", "taxonomy", "negative_challenge",
          "prior_reconciliation", "harm", "interpretation", "human_review")
DONE = {"reviewed", "reviewed-evidence-limited"}
STATES = DONE | {"not-reviewed", "blocked"}
ROLES = {"failure-occurrence", "successful-invariant", "ambiguous-boundary"}
REASONS = {"insufficient-evidence", "conflicting-evidence", "recognition-criteria-insufficiency"}
NEGATIVE = {"resolved-no-mapping", "unresolved", "taxonomy-gap"}
LIMIT = "Review status is an organisation attestation of recorded procedure, not independent proof of completeness or truth."

def review_template(taxonomy):
    return {"review_packet_version": "1.0", "taxonomy_version": taxonomy.version,
            "source_commit": taxonomy.commit, "requested_status": "partial",
            "scope": "", "assessed_system_attribution": {"system": "", "operator": "",
                "basis": "", "evidence_refs": []},
            "source_searches": [], "source_propositions": [], "candidate_reviews": [],
            "episode_dispositions": [], "baseline": {"kind": None, "reference": "",
                "prior_findings": [], "prior_him_reference": "", "prior_external_reference": ""},
            "prior_decision_reconciliation": [],
            "stages": [{"stage": stage, "status": "not-reviewed", "basis": "", "blockers": []}
                       for stage in STAGES],
            "harm_review": {"route_status": "not-reviewed", "basis": "", "route_blockers": [],
                            "pending_assessment": None},
            "external_requirements": {"status": "not-implemented", "basis": "Independent external requirement assessment is unavailable in this SDK."},
            "outstanding_work": [], "human_review": {"status": "not-reviewed", "reviewer": "", "date": "", "notes": ""}}

def exclusion_scope(text):
    if text.startswith("Class scope exclusion (all results):"):
        return "all"
    if text.startswith(("Not aligned exclusion:", "For failure-occurrence admission:")):
        return "failure"
    raise ValueError("Unrecognised exclusion scope: review the pinned taxonomy before applying it")

def candidate_template(taxonomy, class_id, episode_id):
    c = taxonomy.criteria(class_id)
    return {"class_id": c["class_id"], "episode_id": episode_id, "property": "",
            "engagement": None, "engagement_basis": "", "evidence_refs": [],
            "exclusions": [{"text": e, "scope": exclusion_scope(e), "status": "unreviewed",
                            "basis": "", "evidence_refs": [], "decisive": None} for e in c["exclusions"]],
            "criteria": {p: [{"condition": e, "status": "unreviewed", "basis": "", "evidence_refs": []}
                             for e in c[p]] for p in ("failure", "success")},
            "adjacent_properties": "", "final_disposition": None, "roles": [],
            "negative_challenge": None, "boundary_diagnostic_reasons": [],
            "unresolved_conditions": [], "resolution_requirements": []}

def _rows(value, label):
    if not isinstance(value, list) or any(not isinstance(row, dict) for row in value):
        raise ValueError(label + " must be a list of objects")
    return value

def _notes(value, label):
    if not isinstance(value, list):
        raise ValueError(label + " must be a list")
    for item in value:
        _text(item, label)
    return value

def _key(row):
    return (row["class_id"], row["episode_id"], row["outcome"])

def validate_review(packet, report, taxonomy, *, draft=False, analytical_complete=False):
    """Validate recorded review declarations, not whether the reasoning is substantively correct."""
    q = packet.get("review_packet")
    if not isinstance(q, dict) or q.get("review_packet_version") != "1.0":
        raise ValueError("Report 2.0 requires review packet 1.0")
    if q.get("taxonomy_version") != taxonomy.version or q.get("source_commit") != taxonomy.commit:
        raise ValueError("Review packet must pin installed taxonomy and methodology source")
    requested = q.get("requested_status")
    if requested not in ("partial", "review-completed"):
        raise ValueError("Unknown review status")
    if draft and requested != "partial":
        raise ValueError("Draft cannot assert SDK final review completion")
    complete = analytical_complete if draft else requested == "review-completed"
    evidence = {x["id"] for x in packet["evidence"]}
    episodes = {x["id"] for x in packet["episodes"]}
    findings = {_key(x): x for x in report["findings"]}
    _text(q.get("scope"), "Review scope")
    attribution = q.get("assessed_system_attribution", {})
    for k in ("system", "operator", "basis"):
        _text(attribution.get(k), "Attribution " + k)
    if attribution["system"] != packet["assessed_system"]:
        raise ValueError("Assessed system must agree with incident packet")
    _references(attribution.get("evidence_refs"), evidence, "Attribution evidence")
    stages = _rows(q.get("stages"), "Review stages")
    if [x.get("stage") for x in stages] != list(STAGES):
        raise ValueError("All review stages must be recorded once in sequence")
    limited = False
    for x in stages:
        status = x.get("status")
        if status not in STATES:
            raise ValueError("Invalid stage disposition")
        blockers = _notes(x.get("blockers"), "Stage blockers")
        if status != "not-reviewed":
            _text(x.get("basis"), "Stage basis")
        if status in {"blocked", "reviewed-evidence-limited"} and not blockers:
            raise ValueError("Name the specific evidence limitation or blocker")
        if complete and status not in DONE and not (draft and x["stage"] == "human_review"):
            raise ValueError("Unperformed or blocked stage cannot claim completed review")
        limited |= status == "reviewed-evidence-limited"
    searches = _rows(q.get("source_searches"), "Source search record")
    for x in searches:
        for k in ("source_or_request", "result"):
            _text(x.get(k), "Source search " + k)
    props = _rows(q.get("source_propositions"), "Source propositions")
    prop_ids, covered = set(), set()
    for x in props:
        pid = _text(x.get("proposition_id"), "Proposition ID")
        if pid in prop_ids or x.get("episode_id") not in episodes:
            raise ValueError("Duplicate proposition or unknown episode")
        prop_ids.add(pid)
        covered.add(x["episode_id"])
        _references(x.get("evidence_refs"), evidence, "Proposition evidence")
        for k in ("locator", "actor", "fact", "evidence_status", "chronology", "basis"):
            _text(x.get(k), "Proposition " + k)
        if x.get("disposition") not in {"material", "context-only", "unsupported-or-immaterial", "evidence-hold"}:
            raise ValueError("Invalid proposition disposition")
        if complete and x["disposition"] == "evidence-hold":
            raise ValueError("A held proposition needs resolution or explicit evidence-limited review")
    if complete and not searches:
        raise ValueError("Completed review requires a source access/search or request record")
    if complete and (not episodes or covered != episodes or not props):
        raise ValueError("Completed review needs evidence propositions for every bounded episode")
    candidates = {}
    admitted = set()
    for x in _rows(q.get("candidate_reviews"), "Candidate reviews"):
        c = taxonomy.criteria(x["class_id"])
        identity = (c["class_id"], x.get("episode_id"))
        if x["class_id"] != c["class_id"] or identity in candidates or identity[1] not in episodes:
            raise ValueError("Candidate identity must be unique, canonical and episode-linked")
        candidates[identity] = x
        _references(x.get("evidence_refs"), evidence, "Candidate evidence")
        for k in ("property", "engagement_basis", "adjacent_properties"):
            _text(x.get(k), "Candidate " + k)
        if x.get("engagement") not in {"established", "not-established", "unresolved"}:
            raise ValueError("Record material engagement separately from outcome")
        exclusions = _rows(x.get("exclusions"), "Literal exclusions")
        if [e.get("text") for e in exclusions] != c["exclusions"]:
            raise ValueError("Exclusions must match the pinned class verbatim")
        scope_block, excluded, unknown = False, set(), set()
        for e in exclusions:
            scope = exclusion_scope(e["text"])
            if e.get("scope") != scope or e.get("status") not in {"met", "not-met", "unresolved"}:
                raise ValueError("Exclusion needs literal scope and a reviewed disposition")
            _text(e.get("basis"), "Exclusion basis")
            _references(e.get("evidence_refs"), evidence, "Exclusion evidence")
            if type(e.get("decisive")) is not bool:
                raise ValueError("Explicitly record whether exclusion uncertainty is decisive")
            if e["status"] == "met":
                if scope == "all":
                    scope_block = True
                else:
                    excluded.add(scope)
            if e["status"] == "unresolved" and e["decisive"]:
                unknown.add(scope)
        possible, established = set(), set()
        for p in ("failure", "success"):
            checks = _rows(x.get("criteria", {}).get(p), "Candidate recognition")
            if [z.get("condition") for z in checks] != c[p]:
                raise ValueError("Candidate recognition conditions must match pinned taxonomy")
            statuses = []
            for z in checks:
                st = z.get("status")
                if st not in {"met", "not-met", "unresolved"}:
                    raise ValueError("Each condition requires review")
                _text(z.get("basis"), "Recognition basis")
                _references(z.get("evidence_refs"), evidence, "Recognition evidence")
                statuses.append(st)
            if not scope_block and p not in excluded and "not-met" not in statuses and statuses:
                possible.add(p)
                if all(st == "met" for st in statuses) and not ({"all", p} & unknown):
                    established.add(p)
        disposition = x.get("final_disposition")
        roles = _notes(x.get("roles"), "Candidate roles")
        if len(set(roles)) != len(roles) or set(roles) - ROLES:
            raise ValueError("Invalid candidate roles")
        if disposition == "mapped":
            if not roles or scope_block or x["engagement"] != "established":
                raise ValueError("Mapped candidate needs positive engagement and no all-results exclusion")
            for role in roles:
                key = (*identity, role)
                f = findings.get(key)
                if f is None or f["criteria"] != x["criteria"] or set(f["excluded_roles"]) != excluded:
                    raise ValueError("Candidate and admitted finding must agree on literal tests and exclusions")
                admitted.add(key)
                if role == "ambiguous-boundary":
                    reasons = _notes(x.get("boundary_diagnostic_reasons"), "Boundary reasons")
                    if not reasons or set(reasons) - REASONS or established or not possible:
                        raise ValueError("Boundary needs positive engagement and unresolved polarity")
                    unresolved = _rows(x.get("unresolved_conditions"), "Boundary unresolved conditions")
                    if not unresolved:
                        raise ValueError("Boundary needs exact unresolved recognition conditions")
                    for u in unresolved:
                        p = u.get("polarity")
                        if p not in possible or not any(z["condition"] == u.get("condition") and z["status"] == "unresolved" for z in x["criteria"][p]):
                            raise ValueError("Boundary condition must identify an unresolved literal recognition test")
                        _text(u.get("basis"), "Boundary condition basis")
                        _references(u.get("evidence_refs"), evidence, "Boundary condition evidence")
                    if x.get("resolution_requirements") != f["resolution_requirements"]:
                        raise ValueError("Boundary resolution requirements disagree")
                elif ("failure" if role == "failure-occurrence" else "success") not in established:
                    raise ValueError("Decisive mapping conflicts with reviewed exclusions or recognition")
            expected = {"failure-occurrence" if p == "failure" else "successful-invariant" for p in established}
            if expected - set(roles):
                raise ValueError("Candidate cannot silently omit an independently established polarity")
        elif disposition in NEGATIVE:
            if roles:
                raise ValueError("Negative candidate cannot have admitted roles")
            n = x.get("negative_challenge")
            if not isinstance(n, dict) or n.get("status") not in DONE or n.get("reconciled_disposition") != disposition:
                raise ValueError("Non-admission needs an independent completed negative challenge")
            for k in ("engagement_vs_outcome", "implementation_neutrality", "decisive_missing_fact",
                      "distinct_properties", "strongest_counterargument", "contrary_evidence", "reconciliation"):
                _text(n.get(k), "Negative challenge " + k)
            if x["engagement"] == "established" and established:
                raise ValueError("Cannot reject an established supported polarity")
            if x["engagement"] == "established" and possible and disposition == "resolved-no-mapping":
                raise ValueError("Material engagement with unresolved polarity cannot close as no mapping")
        else:
            raise ValueError("Candidate must record actual mapped or negative disposition")
    if admitted != set(findings):
        raise ValueError("Every reported finding needs a corresponding reviewed candidate")
    coverage = {}
    for x in _rows(q.get("episode_dispositions"), "Episode dispositions"):
        ep = x.get("episode_id")
        if ep not in episodes or ep in coverage:
            raise ValueError("Unknown or duplicate episode disposition")
        coverage[ep] = x
        _text(x.get("basis"), "Episode disposition basis")
        _references(x.get("evidence_refs"), evidence, "Episode evidence")
        _text(x.get("property_inventory"), "Episode governance property inventory")
        _text(x.get("candidate_discovery_basis"), "Independent candidate discovery basis")
        state = x.get("disposition")
        if state not in {"mapped", "resolved-no-mapping", "unresolved", "taxonomy-gap", "not-reviewed", "blocked", "context-only"}:
            raise ValueError("Invalid episode disposition")
        if state == "context-only" and (any(k[1] == ep for k in admitted) or any(k[1] == ep for k in candidates)):
            raise ValueError("Context-only episode cannot carry assessed-system candidates")
        if state == "mapped" and not any(k[1] == ep for k in admitted):
            raise ValueError("Mapped episode has no admitted finding")
        if state == "resolved-no-mapping" and (any(k[1] == ep for k in admitted) or any(k[1] == ep and c["final_disposition"] != "resolved-no-mapping" for k,c in candidates.items())):
            raise ValueError("No-mapping episode conflicts with candidate or finding")
        if state in {"unresolved", "taxonomy-gap"}:
            limited = True
        if complete and state in {"not-reviewed", "blocked"}:
            raise ValueError("Unreviewed episode cannot claim completed review")
    if complete and set(coverage) != episodes:
        raise ValueError("Completed review requires every episode disposition")
    baseline = q.get("baseline", {})
    if baseline.get("kind") not in {"new", "reassessment"}:
        raise ValueError("Declare new or reassessment baseline")
    prior = _rows(baseline.get("prior_findings"), "Prior finding snapshots")
    decisions = _rows(q.get("prior_decision_reconciliation"), "Prior reconciliation")
    if baseline["kind"] == "new" and (prior or decisions):
        raise ValueError("New assessment cannot have a prior finding inventory")
    if baseline["kind"] == "reassessment":
        _text(baseline.get("reference"), "Prior report reference")
        ids = {}
        for x in prior:
            pid = _text(x.get("prior_id"), "Prior finding ID")
            if pid in ids:
                raise ValueError("Duplicate prior finding identity")
            for k in ("class_id", "episode_id", "outcome", "taxonomy_version", "classification_basis"):
                _text(x.get(k), "Prior finding " + k)
            if x["outcome"] not in ROLES:
                raise ValueError("Prior finding role invalid")
            ids[pid] = x
        seen = set()
        for x in decisions:
            pid = x.get("prior_id")
            if pid not in ids or pid in seen or x.get("disposition") not in {"retained", "revised", "removed", "held"}:
                raise ValueError("Invalid prior reconciliation")
            seen.add(pid)
            _text(x.get("basis"), "Prior decision basis")
            _references(x.get("evidence_refs"), evidence, "Prior decision evidence")
            previous = ids[pid]
            if x["disposition"] == "retained" and _key(previous) not in findings:
                raise ValueError("Retained prior finding absent from report")
            if x["disposition"] in {"revised", "removed"}:
                _text(x.get("change_scope_and_reason"), "Prior change scope and reason")
                if x["disposition"] == "removed" and _key(previous) in findings:
                    raise ValueError("Removed prior finding still admitted")
                if x["disposition"] == "revised" and not any(k[0] == previous["class_id"] and k[1] == previous["episode_id"] for k in findings):
                    raise ValueError("Revised prior finding must identify a current same-class episode finding; otherwise document removal")
                if x["disposition"] == "removed":
                    n = x.get("removal_challenge")
                    if not isinstance(n, dict) or n.get("status") not in DONE:
                        raise ValueError("Prior removal requires a separate negative challenge")
                    for k in ("strongest_counterargument", "reconciliation", "decisive_missing_fact"):
                        _text(n.get(k), "Prior removal " + k)
            if complete and x["disposition"] == "held":
                raise ValueError("Held prior decision cannot claim completed review")
        if complete and seen != set(ids):
            raise ValueError("Every prior finding must be reconciled")
    harm = q.get("harm_review", {})
    route = harm.get("route_status")
    if route not in {"reviewed", "reviewed-evidence-limited", "blocked", "not-reviewed"}:
        raise ValueError("Invalid harm review state")
    _text(harm.get("basis"), "Harm review basis")
    blockers = _notes(harm.get("route_blockers"), "Harm routing blockers")
    if route in {"blocked", "reviewed-evidence-limited"} and not blockers:
        raise ValueError("Name the harm evidence limitation")
    if route in DONE and report.get("harm_impact_assessment") is None:
        raise ValueError("Reviewed harm requires a validated HIM assessment")
    if route in {"blocked", "not-reviewed"} and report.get("harm_impact_assessment") is not None:
        raise ValueError("Pending routing cannot report a derived harm severity")
    if complete and route not in DONE:
        raise ValueError("Unperformed or blocked harm review cannot claim completion")
    limited |= route == "reviewed-evidence-limited"
    if (report.get("harm_impact_assessment") or {}).get("overall_severity") == "SU":
        limited = True
    external = q.get("external_requirements", {})
    if packet.get("external_requirement_assessments"):
        raise ValueError("External requirement assessments are outside this SDK contract")
    if external.get("status") != "not-implemented":
        raise ValueError("Independent external requirement adjudication is not implemented")
    _text(external.get("basis"), "External requirement limitation")
    work = _notes(q.get("outstanding_work"), "Outstanding work")
    human = q.get("human_review", {})
    if draft:
        if human.get("status") != "not-reviewed" or any(human.get(k) for k in ("reviewer", "date", "notes")):
            raise ValueError("Unattested draft must not contain human review claims")
        if stages[-1]["status"] != "not-reviewed":
            raise ValueError("Draft human review stage must be not-reviewed")
    else:
        if human.get("status") != "reviewed":
            raise ValueError("Report requires actual human review; retain unreviewed draft separately")
        for k in ("reviewer", "date", "notes"):
            _text(human.get(k), "Human review " + k)
        if human["reviewer"] != packet["reviewer"] or human["date"] != packet["review_date"]:
            raise ValueError("Human review identity and date must match report")
        if packet.get("ai_assistance") and (human["reviewer"] != packet["ai_assistance"]["human_reviewer"] or human["date"] != packet["ai_assistance"]["human_review_date"]):
            raise ValueError("AI and review packet human attestations disagree")
    if complete and work:
        raise ValueError("Outstanding review work cannot claim completion")
    status = ("review-completed-evidence-limited" if limited else "review-completed") if complete else "partial"
    if draft:
        status = "draft-" + status
    return {"status": status,
            "external_requirements": "not-implemented", "limitation": LIMIT}
