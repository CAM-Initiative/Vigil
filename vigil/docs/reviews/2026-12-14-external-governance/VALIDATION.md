# Validation and publication limits

Checks ran locally against catalogue commit [e416e66d](https://github.com/CAM-Initiative/Vigil/commit/e416e66dcd077a59e8ebdd9d4ca52c26789d9fbc) with the baseline at [6859c385](https://github.com/CAM-Initiative/Vigil/commit/6859c385514da38f36b698a75620e499f90026a6). Review material sits in a separate commit. The working branch does not publish an Incident revision or taxonomy release. No hosted PR, merge or deployment checks are claimed.

## Results

| Check | Result |
|---|---|
| External source registry and requirements | Both builders and both `validate --check-generated` runs passed. There are 114 source versions and 1,225 canonical requirements. The source queue still lists 97 review-required or review-due versions. Four earlier summary length warnings concern IEEE 7003, ISO/IEC 27001, ISO/IEC 27002 and NIST IR 8587. |
| Source fidelity | `--strict-unassured` passed. All 19 historically complete sources have assured bounded extraction. This test leaves partial and provisional scopes visible. |
| Metadata | Default contract and report build passed. **Optional corpus-wide `--strict` exits 2.** See the exact comparison below. |
| Repository tests | All 374 tests passed under Python 3.12. Includes external sources, requirements, assessments, metadata, fidelity, supporting authority, EU re-extraction, clause resolution, projection, public records, taxonomy and provenance. |
| SDK | Built and installed wheels under Python 3.10.22 and 3.12.14. All 31 tests passed on each with the live checkout enabled, including the optional snapshot test. Criteria, initialisation, candidate, schema-version, exclusion and packaged licence smoke checks passed on both. |
| Incidents and publication | Public builder, jurisdiction check, record checks, independent occurrence assessments, source and interpretive provenance, system components, authorship and publication filter checks passed. The builder creates raw examples. The required publication filter restores the exclusions for INC-032 and INC-043. No net changes to publication files. |
| Taxonomy and rights | Both working and published-release checks passed for 0.9.3, 18 families and 83 classes. The single-release guard, branch ownership and rights checks passed. No change to definitions or release history. |
| Preservation | All 1,188 earlier IDs and 817 pairs retained, including their classes, strengths and review status. No duplicate pair or relationship ID. The 47 new and 68 renewed pairs match the full reviewed objects and recomputed requirement and class SHA-256 digests. No previously eligible path lost. |
| Retrospective comparison | Compared the two crosswalks using the maintained resolver against the same clauses within each snapshot. No same-clause candidate was previously eligible by another route. The CSV holds 898 work rows and 50 alternate ingestion rows. The four ingestion changes were compared separately. |
| Scope and build stability | The external and public rebuilds left the committed data unchanged after the publication filter. The Incident tree, taxonomy, schemas, templates, scripts, tests and public projections match main. The implementation passes `git diff --check`. A trial three-way tree comparison to ingestion reported no content conflict. |

## Strict metadata result

The command below was also run on a clean copy of the baseline data and scripts. The generated report on that copy had 1,115 complete records, 73 unresolved and 584 unresolved field decisions. The expanded report has 1,154 complete, 71 unresolved and 568 unresolved field decisions. All 71 remaining rows are identical to the earlier queue by ID and contents. The only removals are the reviewed Article 85 filing right and Article 86 explanation right. No new entry is incomplete. The [machine-readable queue](../../../external_governance/requirements/metadata-review-report.json) identifies every outstanding EU record and field.

The EU registry still requires re-extraction of legacy material. Resolve each remaining actor, object, timing, artefact, evidence, method, applicability and exception decision against the operative provision. Splitting an existing proposition can require an identity migration and consumer review. No blanket completion or semantic validator change was made. These checks do not prove legal interpretation, human approval or empirical effectiveness.

## Reproduction

From the repository root with the workflow schema dependency and Python 3.12, run the source and requirements builders before validation. The strict metadata command runs last because it intentionally reports the outstanding queue.

```bash
export PYTHONPATH=vigil/scripts
python vigil/scripts/manage-external-sources.py build
python vigil/scripts/manage-external-sources.py validate --check-generated
python vigil/scripts/manage-external-requirements.py build
python vigil/scripts/manage-external-requirements.py validate --check-generated
python vigil/scripts/validate-external-requirement-fidelity.py --strict-unassured
python vigil/scripts/validate-external-requirement-metadata.py --write-report
python vigil/scripts/build-vigil-public-records.py
python vigil/scripts/build-vigil-jurisdiction-index.py --check
python -m unittest discover -s vigil/tests -p 'test_*.py'
python vigil/scripts/validate-vigil-records.py
python vigil/scripts/validate-occurrence-requirement-assessments.py
python vigil/scripts/validate-vigil-public-records.py
python vigil/scripts/validate-vigil-source-provenance.py
python vigil/scripts/validate-vigil-interpretive-provenance.py
python vigil/scripts/validate-vigil-system-components.py
python vigil/scripts/validate-authorship-provenance.py
python vigil/scripts/validate-vigil-rights.py
python vigil/taxonomy/validate_taxonomy.py
python vigil/taxonomy/validate_taxonomy.py --published-release
python vigil/taxonomy/filter_publication_case_examples.py
python vigil/taxonomy/filter_publication_case_examples.py --check
git diff --exit-code -- vigil
python vigil/scripts/validate-external-requirement-metadata.py --strict
```

For the SDK, run the wheel build, install and smoke checks in [the SDK workflow](../../../../.github/workflows/vigil-sdk.yml) separately in each clean environment, with `VIGIL_LIVE_CHECKOUT` set to the absolute repository root for the test run. The [retrospective notes](RETROSPECTIVE.md#reproduce-and-review) describe the resolver comparison.

## Evidence and operational ownership

* The original October Core review paths had been retired. The 68 renewed links now resolve inside the governed evidence directory. Five other Core links retain their live evidence. Elsewhere 643 unchanged historical links still name 16 review files absent from the working tree. All 16 paths were located in [the pre-cleanup tree](https://github.com/CAM-Initiative/Vigil/tree/290b8d82c5e238e8ccdea82aa018e491e6d229fb/vigil/docs/reviews/2026-10-01-taxonomy-standards-alignment). Those archived decisions do not amount to a current substantive re-review. The external governance maintainer can reconcile them by source without changing historical eligibility by inference.
* SP 800-53 and CSF coverage remains bounded. The Playbook is dynamic. ISO editions were checked through national-body metadata with direct ISO access blocked. Licensed text and permitted processing rights remain outstanding. Treaty status and implementation need jurisdiction-specific confirmation. [Frameworks](FRAMEWORKS.md) and [the additional comparisons](TAXONOMY.md#additional-authoritative-comparisons) detail these limits.
* The [website consumer](https://github.com/CAM-Initiative/cam-governance-catalogue/blob/8d5ca8acb7dc2cd8701d58d3c5384cc22f800638/src/lib/vigilExternalKnowledge.ts) reads the requirements index, aggregate, scope and registry. Existing IDs, envelope fields, source keys and normative-force vocabulary remain compatible. All 1,225 IDs match between the full and indexed views. All source keys resolve across the 114 scope and registry entries. The SDK wheel omits external mappings from its portable taxonomy. Its live reader passed the integration test. The resolver now returns additional candidates. No assessment is generated by this change.
* Release remains open. After an approved VIGIL publication, the catalogue maintainer should refresh the pinned data, verify counts, downloads, source details, corrected wording, unavailable-source behaviour and unchanged Case File results on a rebuilt site, then check the deployed service. No renderer or schema change was identified. No downstream issue or PR was linked or opened. Downstream change authority, release and deployment evidence are outstanding. No change to any other repository was made.
