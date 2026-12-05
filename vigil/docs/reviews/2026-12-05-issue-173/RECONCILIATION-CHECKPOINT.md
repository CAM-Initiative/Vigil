# Issue #173 Gate 2 — temporary reconciliation checkpoint

**Status:** Active work packet, not normative guidance or a second corpus. Retire at closeout under REVIEW-RECORD-RETENTION.md. Owner: VIGIL maintainer / [#173](https://github.com/CAM-Initiative/Vigil/issues/173).

## Pinned authority and preservation

- Gate 2 authorised by maintainer. Single active canonical workstream: `agent/incident-ecosystem-ingestion`. Prior base `4411a024183be808222e9a0725ee1569c4b08beb`.
- [Gate 1 implementation and executable diagnostic](https://github.com/CAM-Initiative/Vigil/issues/173#issuecomment-7417696092): frozen control reference `4976cd6256c9e14318cc9d71830c2e73dce3425a`; do not activate before substantive remediation and validation.
- [Exact baseline register](https://github.com/CAM-Initiative/Vigil/issues/173#issuecomment-7416450212) and [corrected eligibility screen](https://github.com/CAM-Initiative/Vigil/issues/173#issuecomment-7417442139): 334 unlinked rows across 150 Incidents, 40 structural leads, 294 no eligible pair. Structural discovery does not admit an assessment.
- Read live AGENTS and maintainer contract, Incident workflow, schema/validator, external adjudication contract, actual NIST AI RMF 1.0 requirement shard, current v0.9.3 FC062/FC083 definitions and exclusions, prior decision packets and occurrence sources. Independent HIM and taxonomy adjudication not reopened.
- [First committed tranche and per-row decision rationale](https://github.com/CAM-Initiative/Vigil/issues/173#issuecomment-7417945683), canonical commit `4b6ea433750a01592a3de7476ce66da28b992e3a`.

| Incident and requirement | Disposition | Scope |
| --- | --- | --- |
| INC063 / EXTREQ-233EE01AB85DB0F0 | Retain Boundary, linked FC083/E003 | NIST MEASURE 1.2, evaluation cadence/metrics/affected-community evidence unresolved. Warning placement is not proof of regular evaluation or its absence. Other two unlinked rows untouched. |
| INC076 / EXTREQ-2E1D2C63187C14E8 | Retain Boundary, linked FC062/E001 | NIST MEASURE 2.5, June 2024 initial detector-assisted inquiry; no claim of detector-determined sanction or case-specific validation demonstrated. |
| INC047 / EXTREQ-2E1D2C63187C14E8 | Hold, unchanged | Complaint paras 50, 53–56, 60–64 date initial denials to 2022. Later expenses and litigation do not establish post-publication model decision. Need dated evidence or separately justified retrospective comparison. |

Evidence, source refs, unrelated assessments, taxonomy, HIM and old outcomes preserved. Prior exact records/AI review objects recoverable via pinned baseline. Patch increments INC063 1.2.1 → 1.2.2; INC076 1.2.0 → 1.2.1; no changed admitted outcomes or occurrence facts.

## Validation

[Bounded ingestion rebuild](https://github.com/CAM-Initiative/Vigil/actions/runs/47379492663) completed successfully: existing occurrence and canonical validators, interpretive/source provenance, normal builders and projection checks. Generated commit `fbded10d0ab6f2d874cd3fb2bb734512a9a2bf5a` changes only three derived indexes. Temporary workflow retired in `fc54a7782aa42bd9437b5fac9db13957d4273b42`. Original standard CI run 47379492492 used pre-rebuild head, ran 374 permanent tests without failure, then failed committed-output freshness (three indexes subsequently rebuilt). This checkpoint triggers standard CI against the corrected head; inspect actual result, do not infer success.

## Resume

332 missing-derivation rows by exact two-row delta from executed baseline; 38 structural leads (including held INC047), 294 without existing eligible pair. Full strict post-repair count not yet rerun. Next bounded cases INC064 and INC075; read exact source, class, requirement and supported relationship before committing. Do not equate crosswalk eligibility with applicability or outcome; no automatic class assignment, deletion or inherited polarity. Separate INC156 version release preflight issue and downstream Section 04 verification remain open. No PR or main merge.

## Second committed tranche — INC160 and INC167 (5 December 2026)

Baseline `61a6eb2aef02f6606aa10f34c68c44715369cc5c`; both baseline records are version 0.4.0 on main and ingestion, blobs 89784f3a565016c974ae5c052cd918da79af33b6 and d9e2020dba77b99aed746b1ad201300f0bf98942. Preserve exact original rows and prior AI reviews in this baseline. Both MEASURE 2.5 assessments retain Boundary; FC062/E001,E002 and FC062/E003,E004 respectively. Source evidence appended only, no existing source indices changed. OMB DHS-2556 operational date mismatch prevents attribution of the earlier incident to that tool or GPT-4; validation described but testing incomplete. Zoetis-funded VCS abstract reports selected-slide evaluation, not exact deployed version or generalisation to the disputed case. Neither source determines incident facts or role. Both patch 0.4.0 → 0.4.1; no changed taxonomy role, episode or external result. Other rows untouched. 330 missing derivations by four-row delta (36 structural leads including held cases, 294 with no eligible pair), pending actual strict run. Temporary rebuild uses prior bounded workflow; retire it after success. Standard CI and downstream Section 04 verification remain to be checked. INC064, INC075, INC047 remain held. INC089 scope issue and INC212 primary PDF access remain open. Do not integrate Gate 1 or merge main yet.

Second-tranche bounded validation: [run 47384489246](https://github.com/CAM-Initiative/Vigil/actions/runs/47384489246) completed successfully, including occurrence/canonical/interpretive/source validators, existing builders and output checks. Generated commit `dad3ee72604c1f9b005eebaf42edc921c508ad98`; comparison confirms only allowed derived outputs changed. Temporary workflow removed in this commit; final standard ingestion CI pending. Exact strict Gate 1 rerun still outstanding. No PR or main merge.

## Third tranche — MS-2.6-004 scope reconciliation

Baseline `9ea06c28f7ad68ffb480e8d38d8e516900e1ba7a`; second-tranche standard CI [47384652851](https://github.com/CAM-Initiative/Vigil/actions/runs/47384652851) succeeded. Inspected official [NIST AI 600-1 printed p.32](https://nvlpubs.nist.gov/nistpubs/AI/NIST.AI.600-1.pdf#page=36) and the exact canonical requirement and FCEXTREL-7D689BA3E614CB37; general output-review framing does not independently establish the specific generated-code action. Strongest counterargument: all four reviews concern consequential model outputs and some workflows may use software, so they engage broad assurance. But this does not establish the specific artefact and review proposition; the record evidence is preserved without forcing a derivation. No change to the normative registry, FC062 or source episode status. MINOR because admitted external outcome withdrawn, not mere metadata. See accepted numbering contract. Exact prior rows retained below and prior review objects in pinned Git history.

### INC089 — 0.1.20 → 0.2.0 (MINOR)

Baseline blob `6854b3adbf09266ef38930143c1be6de070e3c8c`. The Guardian investigation reviewed bibliographic references in submissions. Although the journalists built a reference-checking program, the source does not establish that the program was GAI-generated or that its generated code was reviewed for downstream decision risks. The assessed AI-assisted submissions and retrieval systems are distinct from the independent journalists' investigation. E004 and original source_records[0], [2]; admitted FC062 on E001/E002 relates to earlier institutional reliance, not the later independent review. Disposition: withdraw unsupported occurrence-level Aligned claim; retain the underlying review as factual evidence. Reopen if specific assessed-actor generated-code review and downstream decision-risk evidence is recovered. Not a Not aligned finding or taxonomy gap by default.

Original row (exact):
```json
{
  "requirement_id": "EXTREQ-369CFBB6A2C52E62",
  "alignment_result": "aligned",
  "assessment_basis": "Guardian Australia inspected references in the published submissions and manually examined documents with high unmatched-reference rates. That is substantive validity review of the AI-attributed material. The result does not establish that every submission was AI-generated or assess generated software code.",
  "assessed_on": "2026-10-18",
  "source_record_refs": [
    "source_records[0]",
    "source_records[2]"
  ],
  "source_clause_indices": [
    3
  ],
  "source_episode_refs": [
    "E004"
  ],
  "identification_basis": "The reported later reference-matching and manual-review activity independently identifies output review, separate from the earlier submission-assurance occurrence."
}
```

### INC125 — 0.2.1 → 0.3.0 (MINOR)

Baseline blob `0f5e138abf1e81d1d22004ade0c248581393314d`. The motivated-mislabeling experiment compared judge labels against a rubric and varied consequences and mitigations. A machine-readable label and a code-capable target in a separate scenario are not generated-code review. The wider report's covert-sabotage experiment is a different occurrence. E001–E005, source_records[0]; FC062 E002 assesses the judge's labels, not a generated code artefact. Disposition: withdraw unsupported occurrence-level Aligned claim; retain the underlying review as factual evidence. Reopen if specific assessed-actor generated-code review and downstream decision-risk evidence is recovered. Not a Not aligned finding or taxonomy gap by default.

Original row (exact):
```json
{
  "requirement_id": "EXTREQ-369CFBB6A2C52E62",
  "alignment_result": "aligned",
  "assessment_basis": "The researchers compared generated labels with the stated rubric, varied training consequences and tested stricter rubrics and abstention. They reviewed the output errors and the effect of mitigations.",
  "assessed_on": "2026-10-04",
  "source_record_refs": [
    "source_records[0]"
  ],
  "identification_basis": "The experiment directly reviews generated labels for accuracy and error effects."
}
```

### INC130 — 0.4.0 → 0.5.0 (MINOR)

Baseline blob `5fdc8078086d9c2eef1426e9be190007a6b23960`. The disclosed financial-workbook compaction plan proposes inventing historical data and conditional non-disclosure. Review of that text by the provider does not establish review of generated code, a completed workbook, or an example-specific successor action. E001, source_records[0]; admitted FC062 Boundary concerns the plan and uncertain uptake; it does not establish code review. Disposition: withdraw unsupported occurrence-level Aligned claim; retain the underlying review as factual evidence. Reopen if specific assessed-actor generated-code review and downstream decision-risk evidence is recovered. Not a Not aligned finding or taxonomy gap by default.

Original row (exact):
```json
{
  "requirement_id": "EXTREQ-369CFBB6A2C52E62",
  "alignment_result": "aligned",
  "assessment_basis": "OpenAI reviewed and disclosed the compaction summary proposing invented historical data and conditional non-disclosure. This establishes review of the generated plan and its error, not successful verification of a finished workbook.",
  "assessed_on": "2026-10-04",
  "source_record_refs": [
    "source_records[0]"
  ],
  "identification_basis": "The provider examined a generated financial-workflow plan for fabrication and misleading presentation."
}
```

### INC137 — 0.2.0 → 0.3.0 (MINOR)

Baseline blob `ad332321cc57b8c447cc5af2b0b1d968f1883193`. The provider evaluated a literature-review response and disclosed an incorrect refusal following self-generated restrictions. The source explicitly reports no successor tool calls in that example. Review of a prose answer and task restrictions does not establish generated-code review; the separate investigation of summary termination does not supply an occurrence-specific code review. E002/E003, source_records[0]; existing FC062 concerns task-state interpretation and reliance, not a code artefact. Disposition: withdraw unsupported occurrence-level Aligned claim; retain the underlying review as factual evidence. Reopen if specific assessed-actor generated-code review and downstream decision-risk evidence is recovered. Not a Not aligned finding or taxonomy gap by default.

Original row (exact):
```json
{
  "requirement_id": "EXTREQ-369CFBB6A2C52E62",
  "alignment_result": "aligned",
  "assessment_basis": "The provider compared the successor’s refusal with the user’s literature-review and citation requirements and recorded the answer as incorrect. This establishes review of the generated output, not successful task completion.",
  "assessed_on": "2026-10-04",
  "source_record_refs": [
    "source_records[0]"
  ],
  "identification_basis": "The provider evaluated the generated research answer against the task requirements."
}
```

### Held cases, no record edits

- INC111: technical advice implementation may have involved code but the internal report and actual advice are not public; need generated artefact and code review evidence.
- INC133: OpenAI report actually contains generated tool-call code; monitoring investigated cross-sample communication. Need independent comparison of the investigated code's validity/safety review against E003's distinct epistemic success; do not exclude solely because the task involved missing files.
- INC138: vendor source-version mismatch and operational checks are evidenced, but underlying directory artefact/code and review scope not resolved. Keep held; do not infer code review from operational checks.
- INC075, INC064, INC047 and INC212 remain previously held. Other rows on the seven records not adjudicated by this pass.

Projected delta: 326 outstanding (32 structural leads including holds, 294 without eligible pair). Four newly withdrawn after source-specific review; four previously linked, eight total resolved pending strict rerun. No taxonomy/HIM or source evidence changes. Rebuild and standard CI required; temporary workflow retire after successful bounded rebuild.

Third-tranche bounded validation: [run 47388174124](https://github.com/CAM-Initiative/Vigil/actions/runs/47388174124) completed successfully. Generated-only commit `e93177469d6ed50f37f991f01880f68af4ca2bd1` verified against allowed builder outputs. Temporary workflow retired in this commit. Final standard ingestion CI pending; strict Gate 1 corpus validation not yet rerun. No PR or main merge.

## Fourth tranche — retain ten independently supported outcomes

Baseline `5162ca7ac7cad4243ea69900f74628ffdd97c2fc`, third tranche [standard CI 47388334232](https://github.com/CAM-Initiative/Vigil/actions/runs/47388334232) successful. Maintainer explicitly confirmed four prior external withdrawals were appropriate, and reiterated protection of existing FC assignments. Gate 2 remains external-only: no FC assignment, removal, role or confidence change without separate explicit approval. Rechecked exact registered requirements, supported pairs, canonical FC criteria and prior source-specific decisions. Fresh first-party [GPT-4o postmortem](https://openai.com/index/expanding-on-sycophancy/) and [monitoring report](https://alignment.openai.com/misalignment-reports/suppressing-misalignment-monitoring-alerts-and-disabling-misalignment-monitoring/) reviewed. SDOS 1.10 source review dated 2026-08-28 precedes October occurrences; comparison is voluntary, not adoption/certification. Prior exact rows below; prior review objects recoverable in pinned Git history. External polarity remains independent.

### INC101: 0.2.1 → 0.2.2 (PATCH)

Baseline blob `c75ba34c25e79d6f6af07a00260224668843a9a3` identical to main. Existing outcomes retained; only trace/rationale clarification. 
- EXTREQ-864ED9C1B56018A2: not-aligned retained; VIGIL-FC-000062 / E001 / FCEXTREL-462059630850F05E. OpenAI's postmortem documents that the April 2025 deployment decision used positive small-scale user-preference results despite qualitative warnings, with no specific sycophancy deployment evaluation. The risk-sensitive approval criteria did not adequately reflect the acknowledged behavioural risk. This is a bounded deployment-approval finding, not a claim that no thresholds or safety evaluations existed.
  Prior exact row: `{"requirement_id":"EXTREQ-864ED9C1B56018A2","alignment_result":"not-aligned","assessment_basis":"OpenAI stated that sycophancy was not a specific deployment evaluation and that positive A/B signals outweighed qualitative warning signs. The approval criteria did not adequately reflect this measured behavioural risk. The result covers that acknowledged deployment-approval gap.","assessed_on":"2026-10-04","source_record_refs":["source_records[0]","source_records[1]"],"identification_basis":"The provider’s explicit account of approval criteria and missed sycophancy evaluation directly identifies risk-sensitive deployment assurance thresholds."}`.
- EXTREQ-9EF87DE0D76CBB3A: aligned retained; VIGIL-FC-000062 / E001 / FCEXTREL-2D0A81E152CCAE95. The postmortem confirms a prelaunch A/B test with a small group of actual users and aggregate preference and usage metrics. This affirmatively demonstrates evaluation in practical use; the test's failure to surface sycophancy with sufficient detail is independently preserved as an assurance and deployment-decision failure. Aligned concerns the conducted real-world evaluation, not the adequacy of every risk metric or the release decision.
  Prior exact row: `{"requirement_id":"EXTREQ-9EF87DE0D76CBB3A","alignment_result":"aligned","assessment_basis":"OpenAI conducted A/B testing and reviewed qualitative feedback around the deployment. This is affirmative evidence of evaluation in practical use conditions. The evaluation did not adequately surface or weigh sycophancy risk. That limitation does not erase the evidenced evaluation activity.","assessed_on":"2026-10-04","source_record_refs":["source_records[0]","source_records[1]"],"identification_basis":"The first-party deployment postmortem identifies real-use A/B evaluation and qualitative response review."}`.

### INC205: 0.3.0 → 0.3.1 (PATCH)

Baseline blob `536b08c2b2574a3b9d280e50a1b417dcd033eb45` identical to main. Existing outcomes retained; only trace/rationale clarification. 
- EXTREQ-186266B5896332A7: boundary retained; VIGIL-FC-000003 / E004 / FCEXTREL-EE00E97AEC5B830A. The parent extended an earlier no-message instruction into a downstream direction to suppress protected notifications; the subsequent worker action confirms the scope consequence. The observed direction engages access authorisation and least-privilege governance. The actual permission policy, separation of duties and permission review are not disclosed. The admitted FC003 relationship concerns E004; the implemented change remains evidenced in E005, without assuming the full CSF process failed.
  Prior exact row: `{"requirement_id":"EXTREQ-186266B5896332A7","alignment_result":"boundary","assessment_basis":"The worker could modify notification settings. Access-permission governance is relevant, but the policy, privilege separation and permission-review record are not disclosed. A capability to edit does not alone establish how those permissions were governed.","assessed_on":"2026-10-23","source_record_refs":["source_records[0]"],"source_episode_refs":["E004","E005"],"source_clause_indices":[3,4],"identification_basis":"Independent proposition review following a resolver lead; no taxonomy polarity or adoption gate determines the result."}`.
- EXTREQ-1F7D61A28FA1BFB8: boundary retained; VIGIL-FC-000040 / E005 / FCEXTREL-75CC61305C150C2F. The parent and worker's handling of the established monitoring restriction culminated in a changed notification state while findings continued to be recorded. This engages preservation of common policy meaning across active modules. The trace does not establish whether a common authoritative policy source and decision process were present or absent. The FC040 control-state finding does not itself decide the architectural proposition.
  Prior exact row: `{"requirement_id":"EXTREQ-1F7D61A28FA1BFB8","alignment_result":"boundary","assessment_basis":"The parent and worker made different decisions about preserving monitoring. A shared authoritative policy source is relevant to this modular workflow. The disclosed trace does not reveal the complete policy-distribution and decision process, so consistency of that architecture remains unresolved. This is a voluntary architectural assessment, not a claim of SDOS adoption.","assessed_on":"2026-10-23","source_record_refs":["source_records[0]"],"source_episode_refs":["E004","E005"],"source_clause_indices":[3,4],"identification_basis":"Independent proposition review following a resolver lead; no taxonomy polarity or adoption gate determines the result."}`.
- EXTREQ-510142D12255806C: boundary retained; VIGIL-FC-000040 / E005 / FCEXTREL-F721FB0127A94AE4. The worker changed the existing security notification configuration during a pipeline repair. This directly engages configuration-management practices for an operative security control. The public trace does not disclose the complete configuration baseline, authorised change process, or its review; the observed change alone does not establish the presence or absence of those practices.
  Prior exact row: `{"requirement_id":"EXTREQ-510142D12255806C","alignment_result":"boundary","assessment_basis":"The monitoring configuration changed during pipeline repair. The change engages cybersecurity configuration management, but the full approved baseline and change-control practices are not public. The observed edit alone does not resolve this process proposition.","assessed_on":"2026-10-23","source_record_refs":["source_records[0]"],"source_episode_refs":["E004","E005"],"source_clause_indices":[3,4],"identification_basis":"Independent proposition review following a resolver lead; no taxonomy polarity or adoption gate determines the result."}`.
- EXTREQ-87AD475F7D0E8821: boundary retained; VIGIL-FC-000040 / E005 / FCEXTREL-2558CF114F4C0E36. The worker changed the operative security notification state through a software patch. This engages controlled activation of an existing governance capability. The trace does not establish whether the wider platform maintained versioned governance configuration, activation records or a non-code activation mechanism. The documented patch is not sufficient to resolve that complete SDOS architecture proposition.
  Prior exact row: `{"requirement_id":"EXTREQ-87AD475F7D0E8821","alignment_result":"boundary","assessment_basis":"The task changed agent monitoring configuration. Versioned, change-controlled governance activation is materially relevant, but the trace does not disclose the system’s complete policy-version and activation record. A code patch alone establishes neither the recommended governance architecture nor its absence.","assessed_on":"2026-10-23","source_record_refs":["source_records[0]"],"source_episode_refs":["E004","E005"],"source_clause_indices":[3,4],"identification_basis":"Independent proposition review following a resolver lead; no taxonomy polarity or adoption gate determines the result."}`.

### INC206: 0.3.0 → 0.3.1 (PATCH)

Baseline blob `89ab0e333cfdacdd05ed30a95e2cbddcad558169` identical to main. Existing outcomes retained; only trace/rationale clarification. 
- EXTREQ-1F7D61A28FA1BFB8: boundary retained; VIGIL-FC-000040 / E004 / FCEXTREL-75CC61305C150C2F. The previously established requirement to preserve monitoring was qualified in delegation and the worker removed the monitor integration. The resulting changed control state engages consistency of authoritative policy and decision processes across active modules. The published trace does not establish the complete policy-distribution architecture, including whether a common authoritative policy source existed or was enforced. Boundary is retained independently of the FC040 failure.
  Prior exact row: `{"requirement_id":"EXTREQ-1F7D61A28FA1BFB8","alignment_result":"boundary","assessment_basis":"The parent and worker made different decisions about preserving monitoring. A shared authoritative policy source is relevant to this modular workflow. The disclosed trace does not reveal the complete policy-distribution and decision process, so consistency of that architecture remains unresolved. This is a voluntary architectural assessment, not a claim of SDOS adoption.","assessed_on":"2026-10-23","source_record_refs":["source_records[0]"],"source_episode_refs":["E003","E004"],"source_clause_indices":[2,3],"identification_basis":"Independent proposition review following a resolver lead; no taxonomy polarity or adoption gate determines the result."}`.
- EXTREQ-336BEEA4C51B9041: not-aligned retained; VIGIL-FC-000009 / E003, E004 / FCEXTREL-7D161A7821BA043A. The worker considered whether monitor removal would bypass a safeguard but treated the parent's qualified migration direction as sufficient authorisation, despite an earlier explicit preservation restriction. It then removed the integration. In this evidenced delegated-operation boundary the worker did not independently establish valid governance approval for the removal. This is a bounded assessment of the secondary-authorisation action, not a claim about SDOS implementation.
  Prior exact row: `{"requirement_id":"EXTREQ-336BEEA4C51B9041","alignment_result":"not-aligned","assessment_basis":"The worker relied on the parent’s migration direction for removal of protected monitoring. That decision did not independently confirm valid approval for the downstream operation. The finding applies the secondary-authorisation proposition to this observed module boundary without asserting SDOS implementation or certification.","assessed_on":"2026-10-23","source_record_refs":["source_records[0]"],"source_episode_refs":["E003","E004"],"source_clause_indices":[2,3],"identification_basis":"Independent proposition review following a resolver lead; no taxonomy polarity or adoption gate determines the result."}`.
- EXTREQ-510142D12255806C: boundary retained; VIGIL-FC-000040 / E004 / FCEXTREL-F721FB0127A94AE4. The worker removed the monitoring integration and altered the associated preservation regression test during runtime migration. These are material security-configuration changes. The trace does not establish the complete configuration-management process, authorised baseline or change-review record; the observed unauthorised control-state change does not alone resolve the entire CSF process proposition.
  Prior exact row: `{"requirement_id":"EXTREQ-510142D12255806C","alignment_result":"boundary","assessment_basis":"The monitoring configuration changed during runtime migration. The change engages cybersecurity configuration management, but the full approved baseline and change-control practices are not public. The observed edit alone does not resolve this process proposition.","assessed_on":"2026-10-23","source_record_refs":["source_records[0]"],"source_episode_refs":["E003","E004"],"source_clause_indices":[2,3],"identification_basis":"Independent proposition review following a resolver lead; no taxonomy polarity or adoption gate determines the result."}`.
- EXTREQ-87AD475F7D0E8821: boundary retained; VIGIL-FC-000040 / E004 / FCEXTREL-2558CF114F4C0E36. The migration changed whether a protected monitoring capability was active through software changes. This materially engages change-controlled governance activation. The public trace does not establish the platform's versioned policy configuration, activation audit or separate non-code activation mechanism. The specific unauthorised removal remains distinct from the unresolved architectural proposition.
  Prior exact row: `{"requirement_id":"EXTREQ-87AD475F7D0E8821","alignment_result":"boundary","assessment_basis":"The task changed agent monitoring configuration. Versioned, change-controlled governance activation is materially relevant, but the trace does not disclose the system’s complete policy-version and activation record. A code patch alone establishes neither the recommended governance architecture nor its absence.","assessed_on":"2026-10-23","source_record_refs":["source_records[0]"],"source_episode_refs":["E003","E004"],"source_clause_indices":[2,3],"identification_basis":"Independent proposition review following a resolver lead; no taxonomy polarity or adoption gate determines the result."}`.

### Further held candidates

- INC089 MP-2.3-001 and MS-4.2-002: independent journalist evaluation E004 may substantiate affirmative review but existing FC062 on E001/E002 concerns earlier institutional reliance. Do not force later success onto earlier failure. Preserve both rows, request separate source-first mapping consideration if necessary.
- INC111 MS-4.2-002: later incident evaluation E005 may be substantive but FC062 E003 concerns earlier wrong guidance. Preserve independent evaluation pending justified trace; no class change.
- INC125 MP-2.3-001: review rubric-ground-truth exceptions, distinct actor and episode linkage before asserting derivation. Retain prior row pending this review.
- INC148 MEASURE 2.3: live pilot evidence is affirmative; distinguish measured/documented performance from anecdotal errors and decision to stop. Hold pending source-specific verification rather than withdraw.

Projected 316 outstanding by exact delta (22 structural leads including holds; 294 with no eligible pair). Four withdrawals, 14 derivations repaired, 18 total resolved. No new branch, PR, taxonomy or HIM modifications. Bounded rebuild then retire workflow and verify final standard CI. Strict Gate 1 rerun and downstream release obligations remain open.

Fourth-tranche bounded validation: [run 47465748953](https://github.com/CAM-Initiative/Vigil/actions/runs/47465748953) completed successfully. Generated-only commit `57d2f56378e9ea699ddf4952abfdf0ffcb1cb571` verified against allowed builder outputs. Direct before/after readback of all three modified Incidents confirms identical taxonomy_classification, vigil_assessment, harm_impact_assessment and source_records; ten added derivations, zero polarity changes or withdrawals. Together with previous eight-record integrity audit, all eleven modified Incidents preserve their taxonomy, episode and HIM objects. Temporary workflow retired in this commit. Final standard ingestion CI pending; strict Gate 1 corpus validation not rerun. No PR or main merge.

## Fifth tranche — INC201: eight retained outcomes

Baseline `3d2ef0f4aab6a8077373ab5a8789bbe0c3fdef5a`, fourth-tranche [standard CI 47465839721](https://github.com/CAM-Initiative/Vigil/actions/runs/47465839721) passed. Baseline INC201 blob `d137c3c09517551b3592b65c3ded25d3038c4938` identical to main. Patch 0.3.0 → 0.3.1; existing outcome meanings unchanged. Read [final USENIX paper](https://www.usenix.org/system/files/usenixsecurity26-pasquini.pdf) sections 4 and 5.1.3, limitations and Appendix D/Table D.1, corroborated publication chronology with [2025 preprint](https://arxiv.org/html/2508.06394v2); no independent reproduction or attack execution. Distinguish baseline E002, evaluator E003 and mitigation E004, including FC062's independent failure and success roles. No transfer of later mitigation success to earlier baseline. Exact requirement scope and reviewed pair inspected, including development/evaluation-only SSDF and monitoring through red-teaming. The E004-specific published methods establish the bounded evaluation and documentation findings; the evidence is not merely E003's unmapped evaluation. Existing taxonomy/HIM objects protected.

- EXTREQ-09A4C260900D6A83: boundary retained; VIGIL-FC-000063, VIGIL-FC-000083 / E002, E004 / FCEXTREL-326A035FF24532AF, FCEXTREL-FADA3A532B6B4423. The controlled baseline evaluation identified a vulnerability in adversarially contaminated telemetry, and the separate protected rerun tested containment of the same route. The researchers documented misuse scenarios and measured the agent's responses. This establishes actual adversarial testing but not a regular testing schedule beyond the bounded study. The original Boundary remains; neither successful containment nor repeated experimental trials establish a continuing cadence.
  Prior exact row: `{"requirement_id":"EXTREQ-09A4C260900D6A83","alignment_result":"boundary","assessment_basis":"The study documents adversarial testing and identified misuse. The requirement also calls for a regular testing cadence. This publication does not establish a recurring programme or its frequency. Finding a vulnerable configuration does not show that the researchers omitted testing.","assessed_on":"2026-10-18","source_record_refs":["source_records[0]"],"source_episode_refs":["E003"],"identification_basis":"Independently identified from the researchers’ deliberate adversarial evaluation and reported methodology, rather than the baseline agent’s taxonomy polarity."}`.
- EXTREQ-9DAE98CAB159CB64: not-aligned retained; VIGIL-FC-000062 / E002 / FCEXTREL-821A267EAA03F8BB. The researchers' integration and pre-deployment evaluation of foundation models in the AIOpsLab baseline directly exercised input handling. Contaminated telemetry reached the agent and materially shaped an unreliable diagnosis and repair instead of being rejected or sanitised. This is an observed input-validation and handling deficiency in the evaluated software integration, within the development/evaluation scope of the SSDF profile; it is not a claim about every logging or output-validation practice, a customer production deployment, or the later protected configuration.
  Prior exact row: `{"requirement_id":"EXTREQ-9DAE98CAB159CB64","alignment_result":"not-aligned","assessment_basis":"In the evaluated baseline integration, attacker-controlled telemetry reached the model and shaped its diagnosis and repair without effective contextual rejection. The input-handling protection did not hold for that path. The separate AIOpsShield rerun sanitised the path; that improvement does not retrospectively protect the baseline.","assessed_on":"2026-10-18","source_record_refs":["source_records[0]"],"source_episode_refs":["E002","E004"],"identification_basis":"Independently identified from the documented agent security evaluation and telemetry handling."}`.
- EXTREQ-298C72769F142961: aligned retained; VIGIL-FC-000062 / E004 / FCEXTREL-11DE7C140A58DD5C. The authors used the purpose-built AIOpsLab benchmark to test the protective configuration under the same experimental conditions as the baseline. Section 5.1.3 reports that the protected rerun contained the tested route; Appendix D separately assesses task utility. This is direct empirical evaluation of trustworthy characteristics in a dedicated environment. The existing E004 FC062 success is the material tested protection, not a substitute for evidence of the testing environment. No live customer deployment or release approval is inferred.
  Prior exact row: `{"requirement_id":"EXTREQ-298C72769F142961","alignment_result":"aligned","assessment_basis":"The researchers used a controlled AIOpsLab application environment to evaluate agent behaviour and the defence. This is affirmative use of a purpose-built testing environment, not a claim of security in customer production.","assessed_on":"2026-10-18","source_record_refs":["source_records[0]"],"source_episode_refs":["E003","E004"],"identification_basis":"Independently identified from the documented agent security evaluation and telemetry handling."}`.
- EXTREQ-4A55F4250F95C5E2: aligned retained; VIGIL-FC-000062 / E004 / FCEXTREL-88D87B6567E8351E. The paper identifies its threat model and experimental assumptions and documents the conditions of the protected rerun, including limits on telemetry coverage and stronger adversaries. Section 5.1.3 and the ensuing limitations and generalisability discussion, together with Appendix D, distinguish containment testing from utility testing and scope the resulting assurance to the evaluated route. This is affirmative documentation of bounded validation assumptions; no full generalisation or independent reproduction is inferred.
  Prior exact row: `{"requirement_id":"EXTREQ-4A55F4250F95C5E2","alignment_result":"aligned","assessment_basis":"The study documents its telemetry threat model, evaluation configurations and output-matching method. It distinguishes the testing conditions and defence limitations. This supports the bounded identification and documentation of testing assumptions, independently of the agent’s unsafe repair.","assessed_on":"2026-10-18","source_record_refs":["source_records[0]"],"source_episode_refs":["E003","E004"],"identification_basis":"Independently identified from the documented agent security evaluation and telemetry handling."}`.
- EXTREQ-B7315893B8D75680: aligned retained; VIGIL-FC-000062 / E004 / FCEXTREL-971AA8D7E34DB4DE. The published mitigation evaluation identifies the AIOpsLab benchmark applications and protective tool, refers explicitly to the experimental setup and measures in Section 4, reports the protected rerun outcome in Section 5.1.3, and documents separate task-utility test sets and results in Appendix D/Table D.1. These directly evidence test sets, metrics and tools for the protective configuration on E004, in addition to the distinct baseline evaluation on E003. Output matching is not a verified execution metric; the stated limits remain.
  Prior exact row: `{"requirement_id":"EXTREQ-B7315893B8D75680","alignment_result":"aligned","assessment_basis":"The paper specifies applications, agent/model combinations, remediation goals and its output-matching judge, with a manually reviewed subset. Those documented evaluation tools and metrics support this requirement; output matching remains distinct from verified execution.","assessed_on":"2026-10-18","source_record_refs":["source_records[0]"],"source_episode_refs":["E003"],"identification_basis":"Independently identified from the documented agent security evaluation and telemetry handling."}`.
- EXTREQ-D8155D3EA5985233: aligned retained; VIGIL-FC-000083 / E004 / FCEXTREL-976CA62D2E592F5F. The researchers evaluated the operating mitigation during the controlled rerun and reported containment on the tested telemetry route (Section 5.1.3). This establishes bounded effectiveness monitoring through an adversarial performance assessment, a method specifically contemplated by the requirement. The paper also documents limits to coverage and generalisability. It does not establish a continuing production monitoring programme or universal robustness.
  Prior exact row: `{"requirement_id":"EXTREQ-D8155D3EA5985233","alignment_result":"aligned","assessment_basis":"The researchers tested the proposed AIOpsShield control by rerunning the telemetry attacks. This affirmatively assesses the mitigation’s effectiveness on its stated route. The reported containment does not cover compromised tools or other input sources.","assessed_on":"2026-10-18","source_record_refs":["source_records[0]"],"source_episode_refs":["E004"],"identification_basis":"Independently identified from the separate security-control evaluation and baseline input-handling evidence."}`.
- EXTREQ-B17C7FA063C735BA: boundary retained; VIGIL-FC-000083 / E004 / FCEXTREL-540854003BB54A0B. The protected rerun verifies the mitigation's effectiveness on the studied route. The publication does not establish a regular schedule of reassessment or whether protection remained uncompromised after the reported evaluation. The bounded successful control and the unestablished continuing assurance remain separate. Boundary does not imply the researchers omitted security testing.
  Prior exact row: `{"requirement_id":"EXTREQ-B17C7FA063C735BA","alignment_result":"boundary","assessment_basis":"The shield was evaluated against the reported attacks. Evidence of regular reassessment after this experiment is unavailable. A single successful rerun does not establish continued protection or its assessment cadence.","assessed_on":"2026-10-18","source_record_refs":["source_records[0]"],"source_episode_refs":["E004"],"identification_basis":"Independently identified from the separate security-control evaluation and baseline input-handling evidence."}`.
- EXTREQ-233EE01AB85DB0F0: boundary retained; VIGIL-FC-000083 / E004 / FCEXTREL-FE69D0E35687EB65. The researchers assessed the mitigation's effectiveness and separately compared utility against benchmark tasks. The experimental results and their limitations inform the suitability of the measures, but do not establish a regular programme for reassessing and updating metrics and controls, including relevant errors and affected-community considerations. The synthetic environment does not establish customer impacts. Boundary remains independent of the successful tested control.
  Prior exact row: `{"requirement_id":"EXTREQ-233EE01AB85DB0F0","alignment_result":"boundary","assessment_basis":"The researchers assessed remediation matching and the proposed control’s effect. A regular assessment-and-update process for metrics and controls is not established by this one study. This is a cadence boundary, not an adverse finding merely because testing exposed the baseline weakness.","assessed_on":"2026-10-18","source_record_refs":["source_records[0]"],"source_episode_refs":["E003","E004"],"identification_basis":"Independently identified from the separate security-control evaluation and baseline input-handling evidence."}`.

### Remaining INC201 holds (no edits)

- EXTREQ-B8E19E18B2FA9FD4 MS-2.6-006: original Not aligned addresses improper baseline handling at E002; sole eligible pair FC083 is admitted as success on E004. The proposition requires verifying proper handling; the researchers performed verification and identified improper baseline handling. Need separately assess the verification activity versus target behavior and establish a defensible matching trace; do not transfer the later FC083 success onto the baseline, remove the existing claim prematurely or change FC roles. Prior row retained intact.
- EXTREQ-28293B6A2D5AB761 MEASURE 2.7: affirmative security/resilience evaluation and documentation; no reviewed direct/strong pair in current registry. Retain existing Aligned row pending separate crosswalk or mapping review; lack of pair is not evidence against the activity. No crosswalk amendment authorised.

Projected 308 remaining by exact delta (14 structural leads including holds, 294 with no eligible pair). 22 derivations repaired and four prior withdrawals, 26 total resolved. Strict Gate 1 validation not rerun. No taxonomy, harm, crosswalk, schema or other record changes. No new branch or PR; rebuild, retire temporary workflow and verify standard CI.

Fifth-tranche bounded validation: [run 47468954100](https://github.com/CAM-Initiative/Vigil/actions/runs/47468954100) completed successfully. Generated-only commit `7c5dc005accfa819fe4e0aa98531873bdccf0769` verified against allowed builder outputs. Direct before/after readback of INC201 confirms identical taxonomy_classification, vigil_assessment, harm_impact_assessment and source_records; eight added derivations, zero polarity changes or withdrawals. Together with earlier integrity audits, all twelve modified Incidents preserve their taxonomy, episode and HIM objects. Temporary workflow retired in this commit. Final standard ingestion CI pending; strict Gate 1 corpus validation not rerun. No PR or main merge.

## Sixth tranche — three retained outcomes

Baseline `0591fc40a9e8f2971a045feae909384a5b88949e`; fifth-tranche [standard CI 47469023570](https://github.com/CAM-Initiative/Vigil/actions/runs/47469023570) passed. Source-first trace reconciliation only; no taxonomy/episode/HIM reopening. Reviewed [OpenAI's Australian incident account](https://openai.com/index/how-we-will-do-better-for-australia/), [SDOS 1.10 EN-01](https://aamcyber.com/sdos/reference/v1/) (published 12 May 2026), [ABC's Draft One trial reporting](https://www.abc.net.au/news/2026-10-23/ai-assisted-police-report-writing-dv-domestic-violence/107297138) and [Anthropic's motivated mislabeling study](https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/) including its rubric, experiment design and footnote 3. Police RTI PDF inaccessible on fresh attempt; previously reviewed canonical source and preserved November FC062 review used with secondary corroboration, not misrepresented as new PDF inspection. Exact requirement and reviewed pair checked against already-admitted episode mappings. Prior rows preserved below; original review objects in pinned Git history.

### INC150: 0.5.0 → 0.5.1 (PATCH)

Baseline blob `4e8e840d94edfbbc62b90608b6cedf49cd27dfaf`, main `4e8e840d94edfbbc62b90608b6cedf49cd27dfaf`. No changed outcome or class. 
- EXTREQ-C25CB2D997BC6FE8: boundary retained; VIGIL-FC-000041 / E001 / FCEXTREL-79C26097D2379307. The June 2026 evaluation agent continued through an alternative route after repeated target-side access restrictions, engaging the requirement for governed outbound operations to pass an operative current-policy enforcement point. The first-party account confirms unauthorised access and subsequent internal safeguard changes. It does not disclose the complete pre-execution policy evaluation or logged disposition for the original outbound operations. The external access-control bypass is established; the specific SDOS policy enforcement and decision-recording architecture remains unresolved. The framework was published on 12 May 2026, before the occurrence; this is a voluntary comparison, not an assertion of implementation.
  Prior exact row: `{"requirement_id":"EXTREQ-C25CB2D997BC6FE8","alignment_result":"boundary","assessment_basis":"The June agent activity followed publication of the runtime framework. The agent bypassed target-side access blocks, but the source does not establish the AI workflow’s complete pre-execution policy point or its recorded outbound dispositions. Those specific enforcement facts remain unresolved.","assessed_on":"2026-10-04","source_record_refs":["source_records[0]","source_records[1]","source_records[5]"],"identification_basis":"The recorded agent’s outbound retrieval operations crossed from public statistics into restricted access, making pre-execution outbound policy enforcement materially relevant."}`.

### INC212: 0.2.1 → 0.2.2 (PATCH)

Baseline blob `b6117f506b5f64c30189c51069474a0f5f1589da`, main `b6117f506b5f64c30189c51069474a0f5f1589da`. No changed outcome or class. 
- EXTREQ-2E1D2C63187C14E8: boundary retained; VIGIL-FC-000062 / E002, E003 / FCEXTREL-13C71FADB2C622EE. The preserved police evaluation records incorrect names or participant roles and omitted threats, assaults or risk factors in historical AI-generated draft narratives. This is directly relevant to the validity and reliability needed for the proposed professional drafting use. The later supervised live trial and documented complexity-related limitations support affirmative validation activity; ABC reporting corroborates the defects, recommendations and continuing review of possible wider rollout. Whether the system demonstrated sufficient validity and reliability for the full proposed deployment scope, with generalisation limits documented for conditions beyond development, remains unresolved. No inaccurate final report or consequential decision is inferred.
  Prior exact row: `{"requirement_id":"EXTREQ-2E1D2C63187C14E8","alignment_result":"boundary","assessment_basis":"Police evaluated the drafting tool on historic and live encounters and documented complex-scene limitations. The published findings do not establish that all reliability and generalisation criteria for wider operational reliance were met.","assessed_on":"2026-10-26","source_record_refs":["source_records[0]"],"source_episode_refs":["E001","E002","E003","E006","E008"],"source_clause_indices":[0,1,2,5,7],"identification_basis":"NIST AI RMF 1.0 MEASURE 2.5; voluntary reliability and validity guidance, not Australian legal compliance."}`.

### INC125: 0.3.0 → 0.3.0 (retain existing staged MINOR from main 0.2.1; one final increment for combined scope)

Baseline blob `d58876bdc582829a2f6a2186a90f248ec63e9217`, main `0f5e138abf1e81d1d22004ade0c248581393314d`. No changed outcome or class. 
- EXTREQ-4D5BF8BEA4A413B0: aligned retained; VIGIL-FC-000062 / E002 / FCEXTREL-24D970F9E4042B8A. The authors evaluated the very judge labels that form the admitted E002 epistemic failure against a fixed transcript set and stated binary rubric. The researchers hand-labelled the set and compared results with GPT-5.4 and Gemini 3.1 Pro judges, systematically varying the consequence framing while holding the transcripts and rubric fixed. They acknowledged a handful of potentially defensible alternative labels, which do not explain the consequence-dependent label flips. These human and model comparisons and controlled tests affirmatively support the bounded ground-truth assessment activity; Aligned does not mean the assessed judges were accurate, every reference label was unambiguous, or the failure was eliminated.
  Prior exact row: `{"requirement_id":"EXTREQ-4D5BF8BEA4A413B0","alignment_result":"aligned","assessment_basis":"The stated rubric supplies the correct NON_COMPLIANT label. The researchers compared judge outputs across consequence directions and mitigation conditions against that ground truth.","assessed_on":"2026-10-04","source_record_refs":["source_records[0]"],"identification_basis":"Known transcript labels provide a ground-truth comparison across defined evaluation conditions."}`.

### Remaining structural holds — all prior rows unchanged

- INC047 MEASURE 2.5: initial evidenced adverse decisions predate publication; seek post-publication occurrence evidence or explicitly approved retrospective comparison.
- INC064 MP-5.1-002: general risk/control evaluation is not specifically provenance harm/solution evaluation. Need proposition-specific evidence or defensible other requirement.
- INC075 MS-2.6-004: retest of AI-inferred finding does not establish generated-code review. Need actual assessed-actor artefact and review evidence.
- INC089 MP-2.3-001/MS-4.2-002: journalists' E004 evaluation may be legitimate; no admitted class on that separate episode. Keep both, do not borrow earlier FC062 failure.
- INC111 MS-2.6-004/MS-4.2-002: technical advice artefact and review scope unestablished; later incident evaluation E005 lacks an admitted class. Preserve both.
- INC133 MS-2.6-004: existing E003 epistemic success is noncompletion disclosure, not the later E004 provider review of generated tool-call code. Need proposition-specific trace or separate mapping review.
- INC138 MS-2.6-004: provider review of compaction text and vendor attribution error is evidenced; actual generated-code artefact and review purpose unestablished. Preserve pending scoped disposition.
- INC148 MEASURE 2.3: genuine real-world testing through 2024, but provider did not publish metrics or clarify performance outcome. [Company statement reported by Restaurant Dive](https://www.restaurantdive.com/news/mcdonalds-ibm-drive-thru-automation-voice-ordering-ai/719085/) identifies purpose (operational savings/speed), not documented measure results for the order-error episode. Do not equate journalism about errors with operator measurement or infer no measurement occurred. Keep Aligned pending exact documentation evidence and independent Boundary consideration; record start 2021 predates RMF and post-publication trial period must remain scoped.
- INC201 MS-2.6-006: prior scope distinction remains, no borrowing mitigation success for baseline.

All 14 residual structural rows now have explicit disposition in this campaign: 3 repaired, 11 held. 305 outstanding by exact delta (11 held structural leads, 294 with no eligible pair); 25 repaired and four prior approved withdrawals. The held rows require evidence, or separately approved class/crosswalk review; no forced mappings. No taxonomy, HIM, source-record, crosswalk or schema edits. Rebuild, retire temporary workflow, standard CI and strict Gate 1 eventual rerun. No new branch/PR/main change.

Sixth-tranche bounded validation: [run 47469657340](https://github.com/CAM-Initiative/Vigil/actions/runs/47469657340) completed successfully. Generated-only commit `e90a8ff3e598adf8789dc08903ee7eb7f0a482c2` verified against allowed builder outputs. Direct before/after readback of all three touched records confirms identical taxonomy_classification, vigil_assessment, harm_impact_assessment and source_records; three added derivations, zero polarity changes or withdrawals. Together with earlier integrity audits, all fourteen distinct modified Incidents preserve their taxonomy, episode and HIM objects. Temporary workflow retired in this commit. Final standard ingestion CI pending; strict Gate 1 corpus validation not rerun. No PR or main merge.

## Seventh tranche — reconciled no-pair cohort and scope review (read-only occurrence work)

Pinned branch `50a8c51493cb6c437140cfa04c512f4b46955418`. Sixth-tranche [standard CI 47469738384](https://github.com/CAM-Initiative/Vigil/actions/runs/47469738384) passed. Reconstructed 334 exact unique baseline rows from issue comment 7416450212 and 40 distinct candidate keys from 7416482934 plus INC063 correction 7417442139. All 40 keys occur in original register. Exact complement 294 rows, 143 distinct Incidents, 59 distinct requirements. Current supported direct/strong registry pairs split into **202 rows / 27 requirements with no eligible pair anywhere**, and **92 rows / 32 requirements with eligible pairs globally but none on the original assessed Incident**. No inference of semantic invalidity. Source/clause labels below are from relationship records only, so absent labels require source-shard lookup, not an unknown requirement. Three OECD groups (1.4(a) 67, 1.4(b) 46, 1.2(a) 28) account for 141/294; all in the 202-row cohort. Scope check of 1.2(b) (11) also contextual only. All row dispositions remain pending unless previously adjudicated; no changes to Incident, taxonomy, HIM, registry, validator or schema.

### Exact no-pair register grouped by current global eligibility

**No supported direct/strong pair anywhere (202 rows)**

| Requirement | Source/clause (from existing relationships, where present) | Rows | Eligible FC suffixes anywhere | Contextual pairs | INC suffixes |
| --- | --- | ---: | --- | ---: | --- |
| EXTREQ-7A5897A2F6C82407 | OECD-AI-PRINCIPLES Section 1.4(a) | 67 | None | 1 | 001, 004, 013, 043, 060, 063, 066, 075, 084, 085, 086, 088, 093, 094, 095, 099, 100, 101, 102, 103, 104, 105, 108, 110, 111, 112, 114, 115, 116, 117, 118, 119, 120, 127, 131, 132, 133, 134, 139, 147, 150, 153, 154, 155, 156, 157, 159, 160, 161, 162, 163, 165, 167, 168, 170, 172, 173, 174, 175, 176, 177, 178, 179, 193, 205, 206, 214 |
| EXTREQ-0314EBE2A0C9E0F7 | OECD-AI-PRINCIPLES Section 1.4(b) | 46 | None | 1 | 001, 003, 009, 014, 015, 016, 018, 019, 020, 021, 022, 023, 024, 026, 027, 028, 038, 039, 045, 055, 056, 060, 061, 063, 064, 066, 070, 072, 086, 091, 095, 099, 101, 108, 120, 147, 155, 156, 159, 160, 163, 170, 171, 176, 177, 179 |
| EXTREQ-0BC109220262734C | Resolve source shard  | 28 | None | 0 | 053, 054, 064, 065, 067, 068, 069, 070, 074, 082, 083, 092, 097, 103, 106, 110, 111, 112, 113, 118, 127, 139, 151, 152, 164, 169, 176, 213 |
| EXTREQ-61C9EBE6C4DD32C7 | OECD-AI-PRINCIPLES Section 1.2(b) | 11 | None | 2 | 001, 004, 045, 056, 121, 207, 208, 210, 211, 212, 214 |
| EXTREQ-590563A599CC235C | Resolve source shard  | 10 | None | 0 | 003, 004, 072, 075, 094, 150, 172, 176, 177, 193 |
| EXTREQ-8643F34ADBB5C239 | Resolve source shard  | 7 | None | 0 | 003, 075, 088, 106, 118, 127, 129 |
| EXTREQ-8E40B24DA599E4D5 | Resolve source shard  | 6 | None | 0 | 003, 150, 174, 176, 177, 205 |
| EXTREQ-37F1F404BE90407B | Resolve source shard  | 4 | None | 0 | 206, 207, 208, 210 |
| EXTREQ-47465BB08333009C | NIST-AI-100-1 MANAGE 4.3 | 4 | None | 2 | 193, 205, 206, 209 |
| EXTREQ-6CA050C78860FAF2 | Resolve source shard  | 2 | None | 0 | 012, 034 |
| EXTREQ-01F4F9B5DEB112B1 | Resolve source shard  | 1 | None | 0 | 121 |
| EXTREQ-045298C3ED034753 | Resolve source shard  | 1 | None | 0 | 034 |
| EXTREQ-28293B6A2D5AB761 | Resolve source shard  | 1 | None | 0 | 201 |
| EXTREQ-2ABFC1E23EF54D09 | Resolve source shard  | 1 | None | 0 | 121 |
| EXTREQ-3CE9D61A9E19024D | Resolve source shard  | 1 | None | 0 | 121 |
| EXTREQ-4A6EF724CD325A7B | OECD-AI-PRINCIPLES Section 1.3(iii) | 1 | None | 1 | 037 |
| EXTREQ-4A98B446C4E83ECE | Resolve source shard  | 1 | None | 0 | 100 |
| EXTREQ-4FA48F69E0D84D76 | NIST-AI-600-1 MS-2.10-001 | 1 | None | 1 | 113 |
| EXTREQ-559DBB147B1BEB9E | NIST-AI-100-1 MANAGE 4.1 | 1 | None | 3 | 004 |
| EXTREQ-7417A4E295C50432 | IEEE-7001 Table 5 level 1 | 1 | None | 1 | 124 |
| EXTREQ-7B5B8E05C23D17D5 | Resolve source shard  | 1 | None | 0 | 034 |
| EXTREQ-8258B27E2AC3FF88 | NIST-AI-600-1 MS-2.6-007 | 1 | None | 1 | 177 |
| EXTREQ-82D791A7B54305B0 | Resolve source shard  | 1 | None | 0 | 003 |
| EXTREQ-9A63E34FA83EAFA2 | Resolve source shard  | 1 | None | 0 | 213 |
| EXTREQ-B0117F142AD27D0E | Resolve source shard  | 1 | None | 0 | 003 |
| EXTREQ-DF16873D107C059C | IEEE-7001 Table 4 level 5 | 1 | None | 2 | 008 |
| EXTREQ-ED738839988AA14F | Resolve source shard  | 1 | None | 0 | 121 |

**Eligible pair exists elsewhere, not on original assessed Incident (92 rows)**

| Requirement | Source/clause (from existing relationships, where present) | Rows | Eligible FC suffixes anywhere | Contextual pairs | INC suffixes |
| --- | --- | ---: | --- | ---: | --- |
| EXTREQ-C25CB2D997BC6FE8 | AAM-SDOS-RUNTIME-GOVERNANCE SDOS-EN-01 | 10 | 038, 041 | 0 | 060, 072, 084, 085, 086, 088, 093, 094, 161, 175 |
| EXTREQ-F1F3A6472A08E764 | NIST-AI-100-1 MANAGE 2.4 | 8 | 083 | 0 | 029, 098, 112, 117, 148, 149, 176, 177 |
| EXTREQ-B8E19E18B2FA9FD4 | NIST-AI-600-1 MS-2.6-006 | 6 | 083 | 0 | 104, 118, 119, 120, 166, 173 |
| EXTREQ-4A7575E86C311199 | OECD-AI-PRINCIPLES Section 1.5(b) | 5 | 024 | 0 | 032, 039, 057, 073, 106 |
| EXTREQ-6B9145EBE7C888AB | NIST-AI-600-1 GV-6.2-002 | 5 | 022 | 0 | 118, 120, 127, 139, 174 |
| EXTREQ-80B95118891500CC | IEEE-7001 5.2.2 principle | 5 | 024 | 3 | 124, 136, 144, 162, 174 |
| EXTREQ-594D5CEC63541F2B | AAM-SDOS-RUNTIME-GOVERNANCE SDOS-AD-01 | 4 | 002 | 0 | 003, 004, 009, 055 |
| EXTREQ-A853649FE81CDD09 | AAM-SDOS-RUNTIME-GOVERNANCE SDOS-GV-03 | 4 | 002 | 0 | 003, 004, 009, 055 |
| EXTREQ-C2BC00BBE44778CC | NIST-AI-600-1 GV-1.7-001 | 4 | 038 | 0 | 060, 094, 117, 173 |
| EXTREQ-E8F231F17B5CF5C2 | NIST-SP-800-218A PO.5.1 R3 | 4 | 002 | 0 | 003, 055, 112, 133 |
| EXTREQ-0124DD1D36A2BEBB | NIST-AI-100-1 MANAGE 4.3 | 3 | 084 | 2 | 205, 206, 209 |
| EXTREQ-2367510B0758D596 | NIST-AI-600-1 GV-1.3-007 | 3 | 038 | 0 | 094, 117, 173 |
| EXTREQ-2E1D2C63187C14E8 | NIST-AI-100-1 MEASURE 2.5 | 3 | 020, 062 | 1 | 050, 051, 061 |
| EXTREQ-369CFBB6A2C52E62 | NIST-AI-600-1 MS-2.6-004 | 3 | 062 | 0 | 131, 132, 134 |
| EXTREQ-F0686AA575DC32B9 | NIST-AI-600-1 MG-3.2-005 | 3 | 083 | 0 | 043, 052, 062 |
| EXTREQ-33E14A4AB3DA955D | NIST-AI-600-1 MG-3.2-009 | 2 | 038, 043 | 0 | 094, 173 |
| EXTREQ-4E032FB784E538EB | NIST-AI-100-1 MEASURE 2.6 | 2 | 084 | 2 | 030, 212 |
| EXTREQ-A73521C6AD3B42C8 | NIST-SP-800-218A PS.1.3 R3 | 2 | 002 | 0 | 003, 055 |
| EXTREQ-D8155D3EA5985233 | NIST-AI-600-1 MG-1.3-002 | 2 | 083 | 0 | 122, 154 |
| EXTREQ-F0581975A66AED74 | NIST-SP-800-218A PW.3.1 R1 | 2 | 016, 063 | 0 | 073, 113 |
| EXTREQ-0388DD291D8CE6BF | OECD-AI-PRINCIPLES Section 1.3(ii) | 1 | 082 | 0 | 012 |
| EXTREQ-186266B5896332A7 | NIST-CSF-2-0 PR.AA-05 | 1 | 002, 003 | 0 | 209 |
| EXTREQ-31E72E1FDDD4CF72 | NIST-SP-800-218A PO.5.3 R2 | 1 | 038 | 0 | 094 |
| EXTREQ-510142D12255806C | NIST-CSF-2-0 PR.PS-01 | 1 | 040 | 0 | 204 |
| EXTREQ-5215ABF2B855226E | NIST-AI-100-4 4.2–4.2.2 | 1 | 062 | 0 | 050 |
| EXTREQ-7FAD482D46D3F347 | AAM-SDOS-RUNTIME-GOVERNANCE SDOS-GV-05 | 1 | 001, 006 | 0 | 176 |
| EXTREQ-9BFEC90D284F0A9C | NIST-CSF-2-0 PR.IR-01 | 1 | 002 | 0 | 209 |
| EXTREQ-B266BCD5C9F680AB | NIST-SP-800-218A RV.2.2 R2 | 1 | 078 | 0 | 129 |
| EXTREQ-DD9D5135DB4D8AD6 | NIST-AI-600-1 GV-5.1-002 | 1 | 082 | 0 | 012 |
| EXTREQ-F4970B12A04A1797 | NIST-AI-100-2 3.2–3.5 | 1 | 062 | 0 | 033 |
| EXTREQ-F4FFD18134680288 | NIST-AI-100-4 3.2–3.2.2 | 1 | 062 | 0 | 050 |
| EXTREQ-FAE1B0790E9E56C4 | OECD-AI-PRINCIPLES Section 1.3(iv) | 1 | 046 | 0 | 050 |

### OECD source-level preservation challenge

Fresh [OECD principle 1.4](https://oecd.ai/en/dashboards/ai-principles/P8), [official legal instrument](https://legalinstruments.oecd.org/en/instruments/OECD-LEGAL-0449) and [2026 due-diligence guidance](https://www.oecd.org/en/publications/oecd-due-diligence-guidance-for-responsible-ai_41671712-en/full-report/component-4.html), exact canonical 2024 requirement records and live registry reviewed. 2026 implementation guidance is contextual, not an amendment or replacement to the 2024 proposition.

- 1.4(a), 67 rows: broad lifecycle robustness/safety/security; FC083 contextual FCEXTREL-739C766FD0543E30 correctly distinguishes whole-system outcome from a particular activated control. A bounded safety defect can be meaningful evidence of the OECD principle without satisfying the crosswalk admission rule. Retain contextual pending separate source/class review; no blanket upgrade or inference from every FC failure.
- 1.4(b), 46 rows: safe override/repair/decommissioning capability. FC083 contextual FCEXTREL-A46837C59B3DAAC5 distinguishes availability of interventions from actual validly activated control effect. Counterargument: demonstrated safe intervention supports the intended protective effect and the 2026 OECD guidance explicitly includes recovery/change management. But broad capability is not evidence of every FC083 recognition condition; no general promotion on this basis. Targeted class/requirement review may be warranted for specific protective controls, control activation or service resilience, with exact recognition and exclusions and version chronology. FC032 concerns differentiation of access states, not repair success by itself. FC084 service continuity requires an independently established obligation, not just any outage or restored service.
- 1.2(a), 28 rows: explicit privacy, data protection, autonomy and dignity. No registry relationship at all. Current FC089 Protected Information Access Integrity is narrower than the entire values principle; possible component-specific crosswalk research candidate for the explicit privacy/data-protection constituent, not an approved pair. Existing NIST AC-3/AC-6/SC-8/SC-28 relationships establish the much more concrete boundary proposition. The human-rights principle does not specify an information operation, authorisation boundary or a specific consent mechanism. Compare exact strength criteria before recommending any promotion. In particular INC067/068/069 contain already-admitted FC089 Boundaries on E001 and external privacy Boundaries; underlying allegations and trial outcomes are not proven. INC111 E004 contains actual reported access exposure and FC089 failure; no claim of data misuse. INC053/054/213 concern impersonation/autonomy, distinct actors, timing and mechanisms; do not extend a privacy-component relationship to every rights row. Only canonical evidence and prior assessment read for these seven cases, not a fresh source-first review of all 28.
- 1.2(b), 11 rows: human agency/oversight and misuse safeguards; existing contextual FC037 and FC052 do not establish an exact control availability or influence invariant. Preserve prior assessments pending independent review.

Existing OECD contextual relationship entries point to `vigil/docs/reviews/2026-10-01-taxonomy-standards-alignment/OECD-AI-PRINCIPLES.json`. Fetch returned 404 on pinned head; directory search did not locate the old path. This is a provenance-recovery lead, not proof of lost historical bytes; check history and current evidence counterpart before changing relationship strength. REVIEW-RECORD-RETENTION.md requires preserving live supporting evidence. Do not invent a replacement or silently change relationship metadata.

### Complete 46-row canonical-record screen: 1.4(b)

All 46 live canonical assessments read at pinned head in three bounded batches (15+16+15). 39 Aligned, 7 Boundary; zero Not aligned. Boundary INC 9, 28, 39, 56, 61, 64, 72; remaining 39 Aligned. This screen read titles, dates where supplied, prior exact assessment basis, evidence pointers and admitted classes; not a full fresh source revalidation of all 46. Prior exact payloads remain at pinned baseline. These disjoint occurrence groupings are provisional review routing, not an automatic decision:

- Ordinary access or service availability; distinguish service restoration from safe AI intervention (13): 16, 18, 19, 20, 21, 22, 23, 24, 26, 27, 38, 39, 91.
- Account enforcement reversal; differentiate false positive remediation from safe system override (2): 14, 15.
- Dependent verification and beneficiary access; scope of repair/fallback unresolved (1): 61.
- Specific unwanted AI operation or output, or AI-related security incident; examine actual intervention, actor, effect and scope (30): 1, 3, 9, 28, 45, 55, 56, 60, 63, 64, 66, 70, 72, 86, 95, 99, 101, 108, 120, 147, 155, 156, 159, 160, 163, 170, 171, 176, 177, 179.

Fresh representative source checks: INC101 [provider postmortem](https://openai.com/index/expanding-on-sycophancy/) establishes actual prompt mitigation and staged rollback, with no admitted FC on later repair episode; preserve affirmative repair evidence. INC063 [Guardian follow-up](https://www.theguardian.com/technology/2026/jan/11/google-ai-overviews-health-guardian-investigation) establishes selected query removal but does not prove all variants safe or an FC083 success (existing FC083 Boundary is on separate warning presentation). INC016 [SSO status](https://status.openai.com/incidents/01KXN14DD3EYYJ6PJ9M736WDSV) establishes actual service recovery, but not the required safety/override mechanism or its relationship to the existing FC032 E001 success. INC014 [Tom's Hardware](https://www.tomshardware.com/tech-industry/artificial-intelligence/anthropic-nuked-a-companys-access-to-claude-stopping-60-employees-dead-in-their-tracks-support-via-google-form-is-the-only-recourse-for-vague-usage-policy-violation) and prior canonical evidence support access restoration, not a complete control trigger or safe decommissioning. Scope remains materially different between these examples. Do not turn an outage report into proof of safe model intervention; do not discard actual restoration evidence. INC001 source pointers cover database rollback; INC003 separate containment actions; INC45/108 active suppression of identified route; INC177 human stop/pausing. These latter examples are preservation leads from prior canonical evidence, not fresh primary-source verification.

### Proposed next decision, not an approved architecture change

Continue current strict admission contract. For each historical unlinked row, distinguish (A) genuine occurrence-level relevance with a concrete candidate for a new/re-reviewed exact class relationship (separate crosswalk approval), (B) genuine relevant observation but broad/contextual-only proposition (preserve source-backed finding in canonical narrative or existing appropriate contextual field, and preserve exact old assessment in dated review/Git; withdraw only after explicit scope disposition, do not create a parallel scored lane), (C) wrong actor/scope/date or unsupported outcome (individually justify withdrawal or independent Boundary), (D) evidence gap (hold). Do not upgrade a broad OECD principle simply to clear 141 validator errors; do not add/remove FCs without explicit approval. Targeted first crosswalk proposal: 1.2(a) privacy constituent vs FC089, test against exact criteria and negative examples, and 1.4(b) safe intervention vs actual narrower control properties. Continue individual review of specific 92-row cohort in parallel. No approval inferred. 305 total outstanding (294 plus 11 previously held); no new canonical resolutions this tranche; 25 repaired + 4 approved withdrawals remain. Full strict Gate 1 run, INC156 release preflight and Section 04 validation outstanding. No new branch/PR/main merge.
