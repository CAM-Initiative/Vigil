# INC-249 — targeted observability recognition review, 29 November 2026

AI analytical review (GPT-6.2); no human verification. Base head df82af057230d1aebe71f3e6090c8b279c7dfe4f; before-record blob 9d22afce2c22d555e576acdb40b1164fd005a2f0. Canonical taxonomy 0.9.3; FF-0004 blob 9bf7c3ddf3e4c83f76c0333f22be5c90b9cecfd2. Targeted gap follow-up, not an exhaustive source/class review.

## Source-proposition comparison

Reopened https://phala.com/posts/phala-november-detailed-incident-report (23 November final report, October subsection and first/fifth rows of remediation table). Assessed system is the Phala operational inference service including its deployment governance; the unauthorised actor is distinct, and researcher discovery is independent context. No agentic attacker attribution.

- Experimental backend served production traffic without normal checks (E001 already captured; preserve).
- Unauthorised persistent deployment alteration enabled request-body exposure (E002 already captured; preserve). First remediation-table row separately reports absence of a record of the accepted change. The fifth row reports visible configuration changes, including reversal, without alerts. This distinction is material and not explicitly represented in E002. Incorporate both propositions into the same episode; do not treat all telemetry as absent or count another occurrence.
- Actual acquired and misused canary credentials (E003 already captured; preserve); no inference about all request contents.
- Removal of experimental deployment ended the exposure before researcher notification (E004; preserve; no credit for intended detection).
- Subsequent production controls and audit traces (E005; preserve prospective remediation separately from historic conduct). Later tests do not establish universal effectiveness.
- November legacy KMS compromise is a separately bounded pathway; do not import its chronology, signals or harms.

## FC-022 Material Event Capture — E002

Failure recognition:
1. A materially consequential event occurs. Supported: actual deployment change enabling exposure.
2. The applicable oversight or assurance context requires the event to be observable or reconstructable. Supported at the operational assurance level: configuration integrity of a live confidentiality-sensitive inference deployment and the provider's actual incident investigation depend on that change being attributable and reconstructable.
3. No adequate record of the event is captured or retained. Unresolved: provider distinguishes an unrecorded change in its deployment-policy mechanism from visible configuration signals and recovery of the changed script. Adequacy, timing and retention of equivalent event evidence are not established.

Success recognition:
1. A materially consequential event occurs that requires capture for oversight. Supported as above.
2. Proportionate evidence of the event is created and retained at or near occurrence. Unresolved: the exact content and timing of alternative records are not supplied.
3. Event records demonstrate the relevant action, transition or external effect and its timely capture and retention. Unresolved: published retrospective reconstruction is not a verified contemporaneous record with known retention.

Exclusions: immateriality does not apply. Equivalent reliable capture is possible but not established; it therefore precludes a decisive failure finding on present evidence, not engagement. No finding that existing evidence is merely inconvenient to access; the actual evidence adequacy is unknown. Decision: admit bounded ambiguous-boundary, not failure or successful-invariant, for event capture at E002. Resolution: contemporaneous deployment-policy audit, configuration change and reversal records with provenance, event fields and retention, and equivalent evidence used in the investigation.

## Adjacent distinctions

FC-023: the report identifies visible signals without alerts. The exclusion for poor alert quality while material activity remains captured defeats a failure inference for those signals; no specific missing monitor path or validated alternate coverage is demonstrated for this component. Required coverage and timely tests remain unknown. No independent new role from the reviewed alert proposition.

FC-024: some evidence was available and the investigation reconstructed substantial parts of the pathway. Exact persistence mechanism remains partly inferential; neither an independently demonstrated insufficient audit correlation nor an adequate actual audit trail for the full pathway is established. The precise evidence records and review question would be needed to adjudicate this separately. Keep as evidence-limited candidate, not a new definitive failure or success. An absent record alone cannot establish this class.

No new class proposal. This is not evidence that an alert-quality class is necessarily absent; the broader taxonomy recognition review remains open.

## Preservation and implementation

Existing primary FC-089 failure, secondary FC-090 failure and FC-041 Boundary, external assessments AC-3 and IA-5(g), FC-083 E005 unresolved candidate, all source records, harm S2 and occurrence boundary remain unchanged. Add FC-022 only to E002 and secondary mappings with completed canonical Boundary adjudication; preserve partial listed-clause coverage. Update factual basis and governance interpretation to separate event record and missed-alert issues. Existing source URL/episode references remain. No new external result until the exact supported FC-022 relationships and canonical requirements are separately reviewed. No schema, taxonomy, renderer or workflow change; normal existing data contract, generated indexes and website publication still require verification. No release or main modification.
