# Retrospective assessment queue · 14 December 2026

**REVIEW · open.** The external governance workstream owns this temporary [change list](retrospective.csv). AI-generated, with no human review or verification claimed. No Incident has been adjudicated by this comparison. Retire the worksheet when the campaign closes.

## How many cases need review?

| Snapshot | Records scanned | Mapped / all clauses | Assessments preserved | Records touched | Added routes | New clause candidates | Already eligible clauses¹ | New Incident–requirement pairs² | Of these, no prior assessment |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| work | 247 | 605 / 1498 | 1551 | 169 | 916 | 898 | 0 | 600 | 600 |
| ingestion | 4 | 16 / 28 | 8 | 4 | 52 | 50 | 0 | 27 | 27 |

¹ Each count here is a clause–requirement pair that already resolved through another class. An added route is one newly eligible class–requirement link on one mapped clause. Several routes can lead to a single candidate.

² A requirement is newly eligible for the whole Incident only if it was absent from the previous resolver results across **all** its clauses. Prior assessments are checked separately, including those without episode links.

The work snapshot uses the Incident tree at `6859c385514da38f36b698a75620e499f90026a6`. Ingestion lists only the records that differ at `90660b04415677c1d8698c86673256371781d668`. Treat revised versions as alternatives to the work rows for those IDs. Never add the snapshots together. The baseline resolver and external catalogue match across those commits.

| Ingestion record | Version | Delta rows |
|---|---|---:|
| VIGIL-INC-000156 | 0.5.2 | 31 |
| VIGIL-INC-000199 | 0.4.1 | 1 |
| VIGIL-INC-000257 | 0.1.2 | 15 |
| VIGIL-INC-000258 | 0.1.1 | 3 |

## Reconcile existing assessments before considering additions

| Snapshot | Change | No assessment | Same episode | Other episode | Unscoped |
|---|---|---:|---:|---:|---:|
| work | New candidate | 898 | 0 | 0 | 0 |
| work | Added route | 0 | 0 | 0 | 0 |
| ingestion | New candidate | 50 | 0 | 0 | 0 |
| ingestion | Added route | 0 | 0 | 0 | 0 |

The CSV gives one row per snapshot, Incident, clause and requirement with at least one added route. Indices are zero-based. Each list uses spaces. Read added class IDs and relationship IDs together in matching positions. Source references identify the clause evidence. `prior_assessment_indices` refers to the existing `external_requirement_assessments` array. An unscoped entry lacks episode and clause references. A match only locates prior work. It does not establish relevance, rule out a new episode or justify a duplicate assessment.

## Coverage by new eligible link

| Source | Provision | Class | Relationship | Work clauses | Ingestion clauses |
|---|---|---|---|---:|---:|
| COE-AI-CONVENTION-CETS-225 | Article 14(2)(c) | VIGIL-FC-000042 | FCEXTREL-14747867867D1A78 | 21 | 2 |
| EU-AI-ACT-2024-1689 | Article 26(10), fifth subparagraph | VIGIL-FC-000022 | FCEXTREL-DCD71F9B2EEABD32 | 23 | 1 |
| EU-AI-ACT-2024-1689 | Article 26(10), fifth subparagraph | VIGIL-FC-000045 | FCEXTREL-7839C1CDBDDCEB25 | 8 | 0 |
| EU-AI-ACT-2024-1689 | Article 26(10), third subparagraph, second sentence | VIGIL-FC-000046 | FCEXTREL-3A2A6A394503D142 | 13 | 0 |
| EU-AI-ACT-2024-1689 | Article 50(5), first sentence | VIGIL-FC-000082 | FCEXTREL-E564266FB3B115EC | 32 | 0 |
| EU-AI-ACT-2024-1689 | Article 73(6), second subparagraph | VIGIL-FC-000041 | FCEXTREL-B896616C94CA7F50 | 17 | 1 |
| EU-AI-ACT-2024-1689 | Article 74(12) | VIGIL-FC-000045 | FCEXTREL-EA9555523374A4B4 | 8 | 0 |
| EU-AI-ACT-2024-1689 | Article 74(13) | VIGIL-FC-000045 | FCEXTREL-B9DC1B107C6E0235 | 8 | 0 |
| EU-AI-ACT-2024-1689 | Article 85, second sentence | VIGIL-FC-000041 | FCEXTREL-F2442CFC9BAF7822 | 17 | 1 |
| EU-AI-ACT-2024-1689 | Article 85, second sentence | VIGIL-FC-000042 | FCEXTREL-8536ADF28DBA859A | 21 | 2 |
| NIST-AI-100-1 | GOVERN 5.2 | VIGIL-FC-000042 | FCEXTREL-E08B554BB3F4712D | 21 | 2 |
| NIST-AI-100-1 | GOVERN 6.2 | VIGIL-FC-000084 | FCEXTREL-9BEF687CE3B97718 | 7 | 3 |
| NIST-AI-100-1 | MANAGE 4.1 | VIGIL-FC-000042 | FCEXTREL-CDB546E7AA4344DA | 21 | 2 |
| NIST-AI-100-1 | MANAGE 4.1 | VIGIL-FC-000084 | FCEXTREL-661BD03C234157F8 | 7 | 3 |
| NIST-AI-100-1 | MAP 5.1 | VIGIL-FC-000062 | FCEXTREL-6C16F083216CCBFF | 189 | 10 |
| NIST-AI-100-1 | MEASURE 3.3 | VIGIL-FC-000042 | FCEXTREL-37B85A2D1569A2BE | 21 | 2 |
| NIST-CSF-2-0 | RS.AN-06 | VIGIL-FC-000022 | FCEXTREL-6D2DD97255C80D2E | 23 | 1 |
| NIST-CSF-2-0 | RS.AN-06 | VIGIL-FC-000027 | FCEXTREL-D9B9AFBD6200CE21 | 3 | 0 |
| NIST-CSF-2-0 | RS.AN-07 | VIGIL-FC-000027 | FCEXTREL-B5FC78313C9AEA68 | 3 | 0 |
| NIST-SP-800-53 | AC-12 | VIGIL-FC-000038 | FCEXTREL-29F03A11A3E77AA7 | 10 | 0 |
| NIST-SP-800-53 | AC-12(2) | VIGIL-FC-000032 | FCEXTREL-81D28607778366A4 | 14 | 0 |
| NIST-SP-800-53 | AC-2(13) | VIGIL-FC-000038 | FCEXTREL-55BC2CDEB47423EB | 10 | 0 |
| NIST-SP-800-53 | AC-2(4) | VIGIL-FC-000022 | FCEXTREL-C1EF3D66720D74FF | 23 | 1 |
| NIST-SP-800-53 | AC-3(10) | VIGIL-FC-000022 | FCEXTREL-403742E55432FED0 | 23 | 1 |
| NIST-SP-800-53 | AU-10 | VIGIL-FC-000025 | FCEXTREL-BC756F62A110C54F | 64 | 0 |
| NIST-SP-800-53 | AU-11 | VIGIL-FC-000022 | FCEXTREL-3046074C7954BAFF | 23 | 1 |
| NIST-SP-800-53 | AU-11(1) | VIGIL-FC-000044 | FCEXTREL-2FB34913454B66AE | 0 | 0 |
| NIST-SP-800-53 | AU-12(1) | VIGIL-FC-000024 | FCEXTREL-2BD641C066F4C567 | 20 | 1 |
| NIST-SP-800-53 | AU-12(c) | VIGIL-FC-000022 | FCEXTREL-0072404E8FAEB975 | 23 | 1 |
| NIST-SP-800-53 | AU-3 | VIGIL-FC-000022 | FCEXTREL-1B3C65E8EE86119C | 23 | 1 |
| NIST-SP-800-53 | AU-3 | VIGIL-FC-000024 | FCEXTREL-D83ADEEA87F5D6B3 | 20 | 1 |
| NIST-SP-800-53 | AU-6(3) | VIGIL-FC-000030 | FCEXTREL-B31C34CE6DAB6503 | 3 | 0 |
| NIST-SP-800-53 | AU-7 | VIGIL-FC-000027 | FCEXTREL-CC815DDA5F5CD028 | 3 | 0 |
| NIST-SP-800-53 | AU-9(a) | VIGIL-FC-000027 | FCEXTREL-58825AA4CDCE4BBC | 3 | 0 |
| NIST-SP-800-53 | AU-9(a) | VIGIL-FC-000089 | FCEXTREL-94D840F675F9F679 | 78 | 3 |
| NIST-SP-800-53 | CA-2(1) | VIGIL-FC-000072 | FCEXTREL-630C14FF59448B91 | 2 | 0 |
| NIST-SP-800-53 | CP-10 | VIGIL-FC-000084 | FCEXTREL-D4DC7001F4E897F5 | 7 | 3 |
| NIST-SP-800-53 | CP-9(a) | VIGIL-FC-000035 | FCEXTREL-2E2828E00DF40088 | 3 | 0 |
| NIST-SP-800-53 | IR-4(3) | VIGIL-FC-000084 | FCEXTREL-49A659A94F5F2C1C | 7 | 3 |
| NIST-SP-800-53 | IR-4(4) | VIGIL-FC-000030 | FCEXTREL-2897B25217BFCB1A | 3 | 0 |
| NIST-SP-800-53 | IR-5 | VIGIL-FC-000022 | FCEXTREL-AE640B3E8DECDC42 | 23 | 1 |
| NIST-SP-800-53 | IR-6(a) | VIGIL-FC-000042 | FCEXTREL-7B896D96908B5402 | 21 | 2 |
| NIST-SP-800-53 | PM-26(c) | VIGIL-FC-000042 | FCEXTREL-61D1A2DDD4541BB6 | 21 | 2 |
| NIST-SP-800-53 | SI-12 | VIGIL-FC-000022 | FCEXTREL-0016E0BA972EDC48 | 23 | 1 |
| NIST-SP-800-53 | SI-12 | VIGIL-FC-000035 | FCEXTREL-C59170B4F9D0AE93 | 3 | 0 |

## Reproduce and review

Run `vigil/scripts/resolve_clause_external_requirements.py` on each clause at both catalogue revisions, keeping each snapshot's Incident content fixed. The comparison used `resolve_clause` and `external_requirements_io.load_requirements` on the canonical shards. The expanded `taxonomy-relationships.json` SHA-256 is `38d1271d31b1638a49427117ef905fe89832a1c44faaccaf6036eb75d0aaf057`. Resolver eligibility increased from 451 to 496 supported direct or strong-supporting pairs. No previously eligible pair was lost. Only newly available class–requirement pairs appear above. A zero count means no mapped clause uses that route in that snapshot.

1. Verify the version, episode and evidence against the live record. After integration or any amendment, rerun the comparison before acting.
2. Check prior decisions and recover the exact proposition, applicable actor, object, date, jurisdiction, lifecycle, conditions and exclusions. Check technical scope independently of voluntary adoption.
3. Evaluate each relevant proposition independently. Preserve evidence on both the intended safeguard and collateral effects. Class roles do not determine external outcomes. No row implies a finding, a priority, an automatic backfill or a missing assessment defect.
