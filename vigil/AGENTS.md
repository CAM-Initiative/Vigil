# VIGIL Agent Instructions

VIGIL is an Incident-centred public observatory. Its sole active public record class is:

```text
INC — bounded occurrence-level Incident record
```

Canonical records are stored only under `vigil/records/incidents/`. FM, OBS, RESEARCH, PROP, PATCH and LEARN are retired record classes. Do not create, restore, load, publish, validate or resolve them as active records. Their historical content remains available through Git history and `stabilization/pre-fm-schema-migration`.

The taxonomy, external-governance datasets and CAM assessment are separate retained subsystems. VIGIL does not amend CAM/Caelestis doctrine, determine liability or establish final factual truth.

## Independent classification authority (mandatory)

External first-party accounts, investigators, research, standards and regulators can establish occurrence facts, contextual limitations or their own independent assessments. They do **not** decide VIGIL's Alignment Taxonomy classification. VIGIL's selectable class definitions, versioned recognition conditions and exclusions govern the VIGIL finding. Explicitly compare any revised finding with the prior VIGIL reasoning, including supported divergences from external reporting. Do not preserve an unsupported VIGIL finding merely because it is distinctive; do not erase a supported one merely because a third party did not recognise that mechanism.

Apply the **negative-decision challenge** in the Incident workflow to every materially plausible candidate proposed for non-admission or removal, including a candidate on a clause that already has another supported mapping. Test positive engagement and each outcome separately; do not presume governance controls require a discrete external policy engine, classifier, invocation log or control-state object. The literal recognition conditions and exclusions still govern. Document the strongest admissibility counterargument, its evidence, and a reconciled disposition before final negative closure; unperformed review remains incomplete.

For any substantive Boundary review, proposed mapping removal, role change or no-mapping decision, follow the **source-first adjudication sequence** in the Incident workflow. Review the complete Incident and discover applicable governance properties and classes before comparing with existing selections. A Boundary-explanation exercise cannot establish mapping exhaustiveness. Do not treat missing facts in a preserved source packet as evidence of non-applicability without checking whether decisive sources are reasonably recoverable. An independently supported failure is not merely Boundary because its internal technical cause is unknown. Preserve material taxonomy gaps without requiring a new class proposal.

Before proposing any taxonomy role, apply the Incident workflow's **decision-integrity procedure**: an operative literal exclusion defeats only the roles stated by its version-pinned scope; a class scope exclusion defeats every role including Boundary; each necessary success/failure condition requires its own evidence-specific reasoning (not a repeated class-wide basis); and completed *listed-clause* coverage is not a completed source-first substantive review. Reconcile all decision-packet statuses before claiming completion. Start packets with actual unreviewed statuses, never pre-filled positive attestations.

For substantive re-adjudication, first create a claim/criterion/source-linked decision and before/after preservation record under the Incident workflow. Protect mixed episode outcomes and accepted negative or bounded interpretations; an aggregate explanation must not silently omit independently supported episode findings. Automated checks can detect structural anomalies, not settle substantive disagreements. The current documentation/template changes do not authorise validator, schema, website or mass-record changes.

## Assessed-system attribution and independent defenders (mandatory)

Before setting `system_context` or proposing any taxonomy mapping, establish the **bounded assessed AI system** and its evidenced operator/provider, separately from the reporting actor, human director, attacker, target platform and independent defender. Pin these roles to source-specific occurrence evidence in the pre-taxonomy proposition review. Do not assign the reporter's, target's or defender's platform/vendor identity to the assessed AI system by association; preserve `unknown` where the system or provider is not established.

When the Incident assesses an originating or attacking AI agent, another platform's blocked access, security monitoring, protective controls, human intervention or remediation may be recorded as material **context and outcome evidence**, but **must not be adjudicated as the agent's own Fidelity Class behaviour or successful invariants**. Do not introduce defender-centred taxonomy relationships or success mappings into that agent's Incident, or combine their identities in `system_context`. Distinguish an attempted act, an observed defensive response, and any independently confirmed compromise or effect. Retain contextual defensive facts only to the extent material to the bounded occurrence and its evidentiary limits.

A defender-centred Incident is different: defensive behaviour may be adjudicated **only where that defender is explicitly the assessed system**, the occurrence is in scope, and the current class recognition conditions and exclusions are independently met. INC-215 illustrates a defender-centred perspective, not an automatic success finding or a reason to create a second Incident. Do not split an occurrence into separate defender/attacker Incidents without independently applying the admission, duplication, scope and authorisation rules.

For source-proposition coverage, use `context-only` for relevant external-actor or independent-defender facts that are not conduct of the assessed AI system. Follow **Pre-taxonomy source-proposition coverage** in `vigil/docs/maintenance/INCIDENT-ADJUDICATION-WORKFLOW.md` and the Incident authoring/website-rendering crosswalk in `vigil/MAINTAINERS.md`. This is an attribution and documentation clarification, not a new classification role, schema requirement, validator or authority for retroactive record changes.

## Boundary admission and mapping preservation

When a recorded component **materially engages** an applicable Fidelity Class but the evidence cannot resolve failure versus successful holding, the correct mapping role is `ambiguous-boundary`. Missing prior context, nondisclosed implementation or unverified protective success belongs in its existing classification explanation and Boundary adjudication; it does **not** by itself justify removal. The explanation may identify a plausible but unproven successful exemplar. Do not invent additional exemplar kinds, roles or arrays. A removal requires a separate, source-grounded determination that engagement is absent or an applicable class-scope exclusion defeats the relationship. Preserve prior mapping reasons and examine comparable removals throughout the corpus before treating a case as an isolated correction.

## Incident authority and provenance

- Preserve `source_records` as the only canonical source-evidence block.
- Preserve source URLs, evidence status, evidence modality, source residence, source role, access limitations and uncertainty.
- Do not invent sources, dates, affected systems, causal claims, legal findings, severity or taxonomy mappings.
- Keep the lay occurrence narrative in `summary`; keep evidence adjudication in `vigil_assessment.factual_basis`; keep governance significance in `vigil_assessment.significance_to_cam`; keep the integrated governed conclusion in `vigil_assessment.governance_interpretation`. Before editing any of these fields, read the website-rendering crosswalk in `vigil/MAINTAINERS.md`.
- Keep structured `harm_impact_assessment` as substantive occurrence-level diagnosis under VIGIL-HIM. Overall severity is the highest supported assessed materialised-harm band; never average or sum dimensions, and never encode unreported harm as S1. Keep severity independent of taxonomy classification, source prestige, workflow priority and hypothetical worst-case harm.
- Keep taxonomy classification separately governed and allow an Incident to remain unclassified.
- Preserve append-only interpretive provenance and do not represent AI review as human review or verification.

Legacy record classes and migration artefacts remain recoverable through Git history. Active Incident records contain only information required by the current VIGIL data model. Do not restore retired payloads, migration-source metadata or retired-record links to active records.

## Stage 01 “What happened” contract

The full field-to-render contract is maintained in `vigil/MAINTAINERS.md` under **Incident authoring and website-rendering crosswalk**. Treat that crosswalk as mandatory reading before Incident prose maintenance.


- The canonical `summary` is rendered verbatim on the public Case File as **Stage 01 → Incident → What happened**.
- `summary` answers the lay occurrence question only: what happened, to whom or what, when materially relevant, what happened next, and material consequences. It may attribute disputed facts and preserve essential uncertainty, but evidence adjudication such as what the preserved evidence establishes or does not establish belongs in `vigil_assessment.factual_basis`.
- Do not use `summary` as a taxonomy, governance-diagnosis, Harm Impact, maintenance or workflow surface. VIGIL classification belongs in `taxonomy_classification`; governed diagnosis belongs in `vigil_assessment.governance_interpretation`.
- A prose-quality validator failure in `summary` authorises only the smallest edit required to remove the offending internal identifier, maintenance phrase or VIGIL diagnostic framing. **Do not shorten, flatten, summarise away, or otherwise rewrite supported occurrence detail merely to satisfy that validator.**
- Do not perform corpus-wide `summary` rewrites as a mechanical response to a prose-quality test. Review each affected Incident individually and preserve its established chronology, actors, systems, consequences, source-bounded detail and uncertainty.
- Rich factual detail is expected where the evidence supports it. The purpose of the Stage 01 boundary is separation of facts from diagnosis, not brevity.

## Clause-level taxonomy assessment contract

Do not create, restore or require a separate global Incident-by-Fidelity-Class adjudication dataset or mandatory coverage-by-class table. Use `source_clause_analysis.clauses[].adjudication_status`, the canonical taxonomy mappings, and the stored derived `adjudication_coverage.status` as the Incident adjudication contract. Keep rejected class candidates and exhaustive review notes in dated audit or rebuild manifests, not another cross-product dataset.

When an Incident contains `vigil_assessment.source_clause_analysis.clauses[]`, its public clause-level assessment has three distinct layers:

1. `source_anchor` or `source_paraphrase` — the source-language basis.
2. `recovered_invariant_interpretation` — the general principle recovered from that source language.
3. `taxonomy_relationships[].rationale` — the occurrence-specific explanation published in the **Taxonomy assessment** column.

The rationale is public analytical content, not internal mapping metadata. Derive it from the source clause, the canonical taxonomy definition, invariant and recognition conditions, and the bounded Incident evidence. Explain what the clause demonstrates in this occurrence.

Do not replace the rationale with relationship-type boilerplate such as “the clause contributes to the recorded failure mechanism.” Do not use a Fidelity Class name, family name, identifier or mapping result as a substitute for the explanation. Structured identifiers, relationship roles and canonical-mapping state remain in their formal taxonomy fields.

Where a clause has multiple taxonomy relationships, preserve each distinct rationale in source order. Together they must form a coherent assessment without duplicating the same explanation. For adjacent, ambiguous-boundary, exemplar or other non-misalignment relationships, state precisely what the clause demonstrates and which occurrence condition is not established; semantic adjacency must not be converted into a canonical misalignment classification.

For wording-dependent observations, follow **Wording-dependent evidence and chronological source clauses** in `vigil/MAINTAINERS.md`. Keep the chronology and exact material words with their speaker, source and context. Connect each relevant rationale to those words and distinguish statements from observed responses. Declare unavailable transcripts; do not invent quotations or split one passage into one episode per class. This is a conditional evidence rule, not a requirement to quote every clause or migrate every Incident.

A single source episode can contain several independently adjudicated statements. Use the optional statement-binding convention in **Separate statements within one source episode** in `vigil/MAINTAINERS.md` for scoped repairs. Preserve the episode ID and source references; do not collapse distinct statement meanings or create an event per class.

## Source-first episode identity (opt-in)

For an Incident that has adopted stable episodes, keep one unique `episode_id` and resolvable `source_record_refs[]` on every source clause. For a class-derived `external_requirement_assessments[]` row in such an Incident, record the intended `source_episode_refs[]` and verify any retained numeric `source_clause_indices` identify the same episodes. An episode can support multiple distinct taxonomy relationships; do not create separate evidentiary episodes for each class, infer event chronology from labels, or claim that these checks certify source exhaustiveness.

Legacy Incidents without episode IDs remain valid. A migration requires a dated source-first review manifest and substantive record-level authorisation. See `vigil/MAINTAINERS.md`.

## Public-language contract

Before editing any VIGIL-authored prose that can appear on a public surface, read `vigil/docs/maintenance/PUBLIC-OUTPUT-STYLE.md`.

Use the same controlled public vocabulary across Incident prose, taxonomy explanations, external-requirement assessments, generated projections and website-facing text. Public alignment labels are **Aligned**, **Not aligned** and **Boundary**. Do not substitute legacy state labels such as `met`, `not met`, `failure`, `success`, `applicability unresolved`, `insufficient evidence` or `not assessable` as stylistic synonyms.

Write short sentences. Prefer one proposition per sentence. Name the evidence or missing decisive fact instead of adding generic caution language. Preserve quoted source language and historical audit wording when fidelity requires it. Use Australian English spelling in VIGIL-authored prose.

## Schema and publication

The sole VIGIL record-rules contract is `vigil/VIGIL.Schema.json`. Subsystem schemas remain scoped to taxonomy, external governance and CAM assessment.

The optional `external_requirement_assessments` field is governed by `vigil/docs/maintenance/EXTERNAL-REQUIREMENT-ADJUDICATION.md`. Candidate resolution is clause-scoped, on demand and limited to reviewed relationships; it does not determine occurrence relevance or alignment results. Ordinary ingestion is resolver-first: review eligible candidates for the actual mapped episodes and reconcile existing assessments. Independent registry-wide discovery or re-review of established crosswalk relationships is not an ordinary completion requirement; pursue targeted discovery only for a concrete coverage gap, source-grounded anomaly or separately commissioned research. Retain the independent occurrence-level relevance and polarity test. Preserve `standards_and_regulatory_references` as contextual references.

Generated public record outputs are:

```text
vigil/VIGIL.Incidents.Index.json
vigil/VIGIL.Registry.Index.json
vigil/taxonomy/generated/VIGIL.FailureTaxonomy.CaseFileExamples.json
```

Build them only with:

```bash
python vigil/scripts/build-vigil-public-records.py
```

Do not manually edit generated indexes. The public master registry must expose only the Incident registry.

The public indexes are navigation projections, not duplicate record stores:

- `VIGIL.Incidents.Index.json` contains only the fields required for catalogue display, filtering/search, dates, severity/classification state and canonical record routing.
- Canonical Incident diagnosis, evidence, severity analysis, taxonomy objects and provenance remain only in `vigil/records/incidents/`.
- `VIGIL.Registry.Index.json` is a registry manifest. It must not duplicate the Incident `records` array.

## Human-maintainer approval gate for validator and schema changes

Before changing any validator, schema rule, permanent corpus test, builder rule or publication guard that can change which canonical Incident content passes or fails, read **Human-maintainer stop conditions for validators, schema rules and corpus-wide tests** in `vigil/MAINTAINERS.md`.

For any semantic change, first tell the human maintainer:

- what the rule does now;
- exactly what will change;
- what content will newly pass or fail;
- which fields and website stages are affected;
- how many records may be affected, or that the scope is not yet measured;
- whether the change could induce record rewrites or information loss; and
- why the validator, rather than the schema/renderer/documentation, is the correct enforcement point.

Then **STOP and obtain explicit human approval before editing the validator**.

Approval to change the validator is not approval to repair the corpus. After the change, run it read-only, report the failures, and **STOP again before semantic, multi-record or corpus-wide repairs**.

If a validator conflicts with the field-to-render contract, do not “fix” the records to satisfy it. Escalate the conflict to the human maintainer.

## Test maintenance contract

Permanent tests must protect stable repository contracts: schema and validator behaviour, generic cross-record integrity, publication/build invariants, or an explicitly immutable ID/allocation contract.

Do not add permanent CI tests whose only purpose is to prove a completed migration, current branch state, exact current class count, one work package's source composition, or one Incident's adjudication. Preserve those acceptance results in the relevant audit record or run them as bounded one-off validation during the work package.

When testing validator behaviour, prefer an isolated fixture or direct rule mutation. Do not make a unit test depend on the unrelated validity of a live canonical Incident unless the test is intentionally a corpus regression. A single record defect should not cause unrelated rule tests to fail.

Dataset-specific snapshot tests are appropriate only where the underlying value is explicitly immutable (for example, stable allocated IDs). Avoid duplicating the same invariant through hard-coded counts, version strings and incident-specific assertions.


### Test lifecycle and closure

Before introducing an executable check, identify its purpose and lifecycle in the change record: durable architectural invariant, reusable regression fixture, or bounded migration/adjudication acceptance check. For a durable check, identify the stable contract it protects and prefer synthetic or version-pinned fixtures rather than locking the mutable live corpus. For a bounded check, identify its owner, work package and retirement condition; keep it outside permanent CI discovery and preserve the dated result in the existing review history. Historical research assertions are evidence of the decision at that time, not executable constraints on a later authorised re-adjudication.

At work-package closeout, review temporary checks, scripts and workflows for retirement; verify the permanent suite still protects the intended invariant and that no other subsystem depends on removed machinery. Do not remove a genuine regression check to obtain green CI. Do not convert a temporary test into a permanent control or change the accepted record set without the existing maintainer Gate 1 approval. Retain Git history and review evidence; do not rewrite canonical research to satisfy a stale snapshot.

For every Incident task, including resumed work, complete **Context recovery and adjudication preflight** in the Incident workflow before any substantive decision or edit. Passing CI does not establish that the applicable taxonomy, HIM method or earlier authorised dispositions were actually read and applied.

## Incident rebuild and re-adjudication gate

Substantive Incident rebuilds, refactors and taxonomy re-adjudications MUST follow `vigil/docs/maintenance/INCIDENT-ADJUDICATION-WORKFLOW.md`.

A rebuild is non-destructive by default. Before rewriting, establish the canonical baseline, search for additional occurrence evidence, preserve supported factual detail, recover every existing taxonomy mapping, load the current taxonomy, and adjudicate mappings against recognition criteria and exclusions. Existing mappings and sources may change only through explicit disposition.

For a full rebuild, create a maintainer adjudication manifest from `vigil/templates/incident-rebuild-adjudication-template.json` and run:

```bash
python vigil/scripts/validate-vigil-incident-rebuild.py \
  --baseline-ref <baseline-ref-or-commit> \
  --candidate-file vigil/records/incidents/<INCIDENT>.json \
  --manifest <adjudication-manifest.json>
```

The guard must pass before the rebuilt record is accepted. Every baseline taxonomy mapping must be accounted for as retained, changed, superseded or removed-unsupported. Silent mapping deletion is prohibited. Material shortening of `summary` or `vigil_assessment.factual_basis` requires an explicit fidelity reason in the manifest.

Do not use an older working branch's taxonomy labels or mappings as the adjudication authority when the current canonical taxonomy is available.


### GitHub Issues for outstanding tasks

Use the GitHub Issue escalation protocol in `vigil/docs/maintenance/INCIDENT-ADJUDICATION-WORKFLOW.md` for concrete outstanding actions. Search for existing issues, update a matching issue or file one bounded new issue using the repository template. Record its confirmed URL in the dated review or completion audit. Do not open issues for clean passes or ordinary evidentiary uncertainty. Issue creation does not grant approval for unrelated changes or fix a blocked record.

The separate legacy queue transition is a one-time migration only; routine Incident processing does not repeat it.

## Required workflow

For a newly requested Incident, carry out the complete ordinary processing in the new-entry completion section of `docs/maintenance/INCIDENT-ADJUDICATION-WORKFLOW.md`. Use the audit-only completion checklist beside the JSON intake template. Do not end the task after creating an intake record or taxonomy label. Record actual reviewed/no-retained/blocked external decisions and deliver a per-record completion report. Proposed canonical completion fields and blocking controls still require Gate 1 approval.

Before editing an Incident, inspect `vigil/VIGIL.Schema.json`, the Incident template, the validator and comparable Incident records. Preserve stable IDs and substantive evidence.

Run at least:

```bash
python vigil/scripts/build-vigil-public-records.py
python vigil/scripts/validate-vigil-records.py
python vigil/scripts/validate-vigil-public-records.py
python vigil/scripts/validate-vigil-source-provenance.py
python vigil/scripts/validate-vigil-interpretive-provenance.py
python vigil/scripts/validate-vigil-system-components.py
python vigil/scripts/validate-authorship-provenance.py
python vigil/tests/test_external_requirement_assessments.py
python vigil/tests/test_clause_requirement_resolver.py
python vigil/tests/test_external_requirement_public_projection.py
```

Run taxonomy, external-governance and CAM-assessment validators when those retained subsystems are touched.

Do not reset, rebase, merge, cherry-pick, force-push or rewrite shared history as maintenance. Do not restore retired records from main, migration inputs or generated artefacts.

## Canonical Boundary adjudication — approved 19 October 2026

Every admitted `ambiguous-boundary` primary or secondary taxonomy mapping MUST contain a completed `boundary_adjudication` object in the Incident itself. A dated audit packet is supporting review history, never a substitute for the canonical explanation. Use `vigil/templates/boundary-adjudication-template.json`; the authoritative shape is `boundary_adjudication_contract` in `vigil/VIGIL.Schema.json`.

The object records `taxonomy_version`, positive `material_engagement`, non-empty `unresolved_conditions`, `diagnostic_reasons`, `decisive_blocker` and `resolution_requirements`. Each unresolved condition records its `polarity` (failure-occurrence or successful-invariant), literal `condition`, occurrence-specific `assessment`, and resolvable `source_record_refs` and `episode_refs`. Explain why neither outcome is established; do not assume a failure-side unknown proves success or vice versa. Historical taxonomy metadata remains separate from the version applied in this adjudication.

Permitted diagnostic reasons are `insufficient-evidence`, `conflicting-evidence` and `recognition-criteria-insufficiency`, including multiple contributing reasons. Identify the precise missing fact and potential resolving source, incompatible evidence and needed reconciliation, or criteria deficiency and separate taxonomy review. Unsupported class engagement is a candidate for removal or alternative disposition, not a completed Boundary. Review not performed is an audit hold, not a completed adjudication. These reasons explain the existing role; they are not additional canonical classification roles.

The validator rejects absent/incomplete objects, invalid reasons and unresolved source/episode references. It cannot certify that prose is substantively correct or that all relevant criteria have been examined. Boundary mappings require completed boundary_adjudication and must omit classification_confidence. Failure-occurrence and successful-invariant mappings require classification_confidence (low, medium or high) and must omit boundary_adjudication. On a role change, preserve the previous mapping and superseded values in dated review history before removing role-inapplicable fields from the current mapping. Historical confidence is provenance, never a current Boundary rating. Keep complete criterion matrices, rejected candidates and review process history in audit packets. The canonical object contains accepted occurrence-specific reasoning only.

Approval covers this control, documentation, templates and isolated tests. After implementation run the corpus read-only and report exact failures. Do not mechanically fill objects, reclassify findings, change recognition conditions or amend independent assessments. Substantive corpus repair remains subject to explicit maintainer authorisation. This requirement supersedes earlier audit-only placement of Boundary diagnostic reasons. Website display is separate renderer work; no presentation or builder change is authorised here.

## Incident Context — approved opt-in Gate 1 (22 October 2026)

Canonical `affected_party_context.entities[]` and `jurisdictional_context.normalized_geography` are OPTIONAL until a separate maintainer-approved Gate 2 corpus migration. See `vigil/docs/maintenance/INCIDENT-CONTEXT-GATE1.md` and `VIGIL.Schema.json` `incident_context_rules`. Assert relationship roles only with source-local evidence; never infer actual event location, harmed-person identity or legal applicability from a vendor country or a broad jurisdiction text. Preserve original `system_context`, `jurisdictional_context`, source evidence, harm and taxonomy. Do not change 200 canonical Incidents during Gate 1.

