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
