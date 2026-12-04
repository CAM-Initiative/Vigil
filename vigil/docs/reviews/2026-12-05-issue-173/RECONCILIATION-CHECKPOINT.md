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
