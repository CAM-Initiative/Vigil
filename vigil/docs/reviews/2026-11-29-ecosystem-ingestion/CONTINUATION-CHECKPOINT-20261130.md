# Continuation checkpoint — 2026-11-30

AI analytical review, not human verification. Existing ingestion branch only; no main merge, schema or taxonomy amendment, or publication approval.

## Reconciliation

Prior class-linked candidate baseline: 462 rows (362 scoped exclusions, 16 retained assessments, 84 holds). All 84 holds revisited: 25 original and nine delta scope exclusions, one delta Aligned assessment, 49 remaining specific evidence holds. Newly admitted FC-077 and FC-025 generate 12 additional supported direct/strong relationships: 11 scope exclusions and one specific evidence hold. Current class-linked candidate accounting: **474 = 407 scoped exclusions + 17 admitted assessments + 50 specific evidence holds**. Counts are incident/class/requirement relationship candidates, not distinct external requirements or incidents. Scoped exclusions apply only to reviewed episodes, and holds are not findings.

Audit files: EVIDENCE-HOLDS-FOLLOWUP-243-251-20261130.json; EVIDENCE-HOLDS-FOLLOWUP-253-20261130.json; EVIDENCE-HOLDS-FOLLOWUP-249-252-DELTA-20261130.json; FC077-KEEPER-DISTRIBUTED-REVIEW-20261130.md; EXTERNAL-REQUIREMENT-FC077-DELTA-253.json; FC025-PUNGGOL-AND-REMAINING-CANDIDATES-20261130.md; EXTERNAL-REQUIREMENT-FC025-DELTA-247.json.

Canonical changes: INC-253 FC-077 Boundary (bab64f4); INC-249 E002 / FC-022 / NIST AI 600-1 GV-6.2-002 Aligned (694cd27); INC-247 E002/E003 FC-025 Successful invariant (b304d5b). Existing outcomes and harm assessments preserved. No new class proposed. Keeper original posts unavailable (403); secondary-source provider explanation preserved as a competing, not verified case-specific, explanation. INC-250 remains unclassified; FC-075, FC-016, FC-083 and FC-024 focused unresolved questions remain as documented in criterion reviews.

## Validation

CI recovery commit 5e4b554 passed run 46330986952. Subsequent audit-only commits 2cfb73f and b4e69f4 passed runs 46331300033 and 46331418745. Later canonical changes require a generated index and case-file example rebuild. Run 46332080761 passed all substantive validation and corpus tests (385 in the full-suite step); failed only generated-output freshness. Recover exact builder output, verify blob hashes and re-run CI; no manual generated edits. This checkpoint precedes the final rebuild, so do not treat the prior green run as validation of the new head.

## Remaining limits

Independent requirement discovery was a targeted screen of the registered source corpus, not an exhaustive manual assessment of each of 1,137 requirements against every episode. Class-linked assessment rows are reconciled as above. Evidence-dependent holds cannot be promoted without their specified evidence. Full independent coverage, any subsequent supported taxonomy-gap adjudication and publication decision remain separate. No human verification claimed.
