# Decision brief — Issues #142 and #176

Status: proposed maintainer decisions, not adopted. 4 December 2026. Owner: VIGIL maintainer. Working branch: `work/adjudication-continuity-sop-20261204`. Baseline main: `4ad225b7447382305a3ca8e6015bb06356eb05c9`.

## Recovered authority

- [#142](https://github.com/CAM-Initiative/Vigil/issues/142): prospective new-ID processing completion declaration; no schema or validator approved.
- [#176](https://github.com/CAM-Initiative/Vigil/issues/176): historical challenged no-mapping review posture; distinct from completion and substantive classification.
- The [original Gate 1 decision paper](https://github.com/CAM-Initiative/Vigil/blob/13ec043a881aec19fa87fe89ec36f4701f0dd5a9/vigil/docs/reviews/2026-10-28-incident-architecture-gate1/GATE1-DECISION.md) is recoverable from merged PR #178's pinned head. Versioning implementation was approved; challenge and storage schema were not. The old working-branch link no longer resolves.
- Existing Incident adjudication workflow requires genuine completion evidence in temporary checklists, status distinctions, and explicit preservation of accepted decisions. This SOP branch adds mandatory context recovery and scoped decision preservation. Neither establishes actual review completion by itself.

## #142 — recommended prospective completion decision

**Recommend declining the proposed canonical processing_review field for now**, not declining substantive completion review. Use the existing per-Incident completion checklist and review/PR evidence; attach its exact baseline, actually completed stages and independent external assessment disposition to the existing work packet. Preserve a durable substantive outcome and appropriate existing review provenance in the Incident before retirement. Do not convert absence of an external assessment into a claim of unperformed review.

Examples: a completed candidate review retaining no EXTREQ rows is reviewed-none-retained; partial taxonomy may be evidence-limited completion; a missing search remains not-reviewed; an inaccessible decisive source is blocked with the exact blocker. A historical record with no recovered completion audit remains unknown, not failed or certified. Existing new-ID checklist is a procedural obligation, not an additional machine validity constraint.

Pass/fail delta: none. Affected canonical fields: none. No historical backfill, renderer change, new test or validator. Future evidence that a machine-verifiable declaration is essential would require a fresh Gate 1 proposal with measured impact and alternatives. Tradeoff: the present mechanism cannot automatically prove completion across the corpus; it is inspectable process evidence, not a certification. Closure: maintainer explicitly accepts/rejects the proposed field decision and records the choice in the issue; if accepted, promote the adopted method to existing workflow, retire this temporary brief after reconciliation.

## #176 — recommended challenge posture decision

Prefer Stage 0: version-pinned temporary review tracking, not a canonical review_challenge marker or public label at this stage. A challenge is not a taxonomy classification, confidence downgrade, finding of invalidity or authority to revise harm. Identify each item using exact Incident, episode, source/claim anchor, baseline and original candidate/reason. Record prior outcome, actual source-first review status, specific decisive unknown or evidence, and final disposition when established. Distinguish queued/unreviewed, evidence-limited completed review, independently supported revision and blocked work. Preserve accepted no-mapping findings until a justified change is made; do not label a candidate accepted because another class now maps to that episode.

The [25 November identity join on #133](https://github.com/CAM-Initiative/Vigil/issues/133) found 230/230 frozen episode identities, 26 mapped, one unresolved and 203 still no-mapping. These counts are historical comparison evidence, not proof that 26 original challenges are complete or that 203 remain unreviewed. Reconcile the original candidate/criterion and current decision one at a time using the existing audit register; do not create another parallel registry. Where the source-level evidence or historical decision is unavailable, record the blocker. Accepted occurrence reasoning belongs in canonical Incident and superseded process history in pinned Git history.

Pass/fail delta: none. No new field, enum, website label, mass flagging, validator or record edit is proposed. No claim of completed 230-item reconciliation. A persistent published challenge marker would need separate Gate 1 approval and Gate 2 before any population changes. Tradeoff: no public real-time status for in-progress review; the substantive record remains authoritative. Closure: explicit maintainer decision on posture plus demonstrable reconciliation of original acceptance criteria (or explicitly approved revised scope/hold); do not close on design choice alone.

## Separate dependencies and stop conditions

#133 remains the substantive remediation lane. #187 is explicitly paused by maintainer direction of 25 November; this brief does not resume it. #179 is separately scoped publisher infrastructure and credential/PR authority, not a justification for modifying CI in this branch. Neither proposed decision authorises substantive incident re-adjudication, canonical schema or test changes, or PR creation. No human approval is asserted by this brief.
