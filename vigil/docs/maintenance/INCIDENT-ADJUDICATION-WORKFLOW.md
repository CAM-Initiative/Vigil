# VIGIL Incident Adjudication Workflow

Status: maintainer contract

Applies to: substantive Incident rebuilds, refactors, re-adjudications and taxonomy migrations.

Also applies to the complete ordinary processing of every newly requested Incident.

## First-principles reasoning and scientific integrity

Before applying the Alignment Taxonomy, independently examine the validity of the task, its premises, assumptions, evidence and constraints. Do not accept the framing of an occurrence as inherently valid.

Establish what actually occurred, what was reasonably possible under the prevailing conditions, and where responsibility for the observed outcome resides. Only then apply the established adjudication framework.

This principle governs reasoning about the occurrence, not reconsideration of the established Alignment Taxonomy during ordinary adjudication. It does not introduce a new checklist, classification criterion, validity gate or retrospective review requirement.

## Context recovery and adjudication preflight

This is a mandatory authoring/review procedure for new, resumed or delegated work, not a new canonical field, automated pass/fail condition, retrospective backfill or permission to reopen an accepted finding. Complete it before a substantive Incident decision or write, and repeat the affected checks when the branch, authority, evidence or methodology changes, or after context compaction/handoff.

1. **Recover authority and baseline.** Read the root and scoped AGENTS instructions, relevant MAINTAINERS contract and this workflow from the live repository. Identify the authorised task, target Incident(s), exact scope and branch head; compare main and the intended working branch and recover the most recent relevant authorised work. Do not assume a historical chat, generated index, prior model summary or a branch name establishes the current state. Do not silently switch branch, overwrite concurrent work or enlarge the task.
2. **Load the actual governing material.** Read the canonical Incident in full (for a new occurrence, the source packet and applicable templates), schema and validator contract, current selectable taxonomy and relevant class criteria/exclusions, and comparable records as guidance rather than binding outcomes. For any new or reopened Harm Impact assessment, load `vigil/docs/incident-severity-standard.md`, the applicable versioned HIM JSON under `vigil/methodologies/` and the relevant methodology maintenance instructions, including Aggregate Harm routing and calibration. For external assessments, load `EXTERNAL-REQUIREMENT-ADJUDICATION.md` and actual eligible propositions. Discover current versions from the repository rather than hard-coding them in a handoff. Preserve historical methodology versions where assessment is not reopened.
3. **Recover prior decisions.** Inspect relevant review packets, commit/PR history, Issue dispositions and authorised maintainer corrections where available. Inventory the existing source/episode references, each mapping and outcome, evidence and reasoning, confidence or Boundary conditions, HIM pathway/dimensions, independent external assessments and provenance. Distinguish accepted decisions, superseded decisions, proposed candidates and work not performed. A temporary review packet aids recovery but does not supersede canonical results or current approved methods.
4. **Confirm the decision scope.** Identify exactly what will be reconsidered and what will be preserved. Apply a correction to the specific class, outcome, episode, dimension or field to which it refers. A question about an unresolved candidate is not instruction to downgrade another accepted high-confidence mapping; a request about classification is not authority to reopen harm or external alignment. Where a broader change is independently justified, document evidence, applicable criteria, previous versus proposed result and obtain any required authority before writing. A source-first review can discover new candidates without treating those candidates as already admitted.
5. **Keep assessment axes independent.** Fidelity concerns observed conduct against class recognition criteria and scoped exclusions. Confidence is evidence strength for an admitted failure/success; Boundary is a different role, requiring positive engagement and genuinely unresolved outcome conditions, not a low-confidence bucket. Harm concerns supported consequences and the applicable HIM assessment pathway; material impairment in a harm threshold does not itself establish or defeat a Fidelity Class, and an observed failure can coexist with unreported, unknown, minimal or no materialised harm. External alignment has its own evidence and assessment status. Do not transfer a result, polarity, confidence or severity between these axes. If a class expressly requires an effect or consequence, test that literal condition independently against occurrence evidence.
6. **Select the HIM route before scoring, where in scope.** Apply section 5 and the governing severity standard: distinguish a bounded actual harmed case from an eligible generic deployed evaluation with a potentially generalisable mechanism. Do not skip Aggregate Harm screening merely because evidence concerns one observed interaction, the taxonomy role is disputed, or aggregate prevalence is unknown. Use the actual calibration method and applicable threshold gates, retain SU and precise missing facts when a band is unsupported, and never invent a cohort, prevalence or harm score. Taxonomy-only review preserves HIM unchanged; a separately justified HIM-only review does not automatically change taxonomy.
7. **Record a recoverable checkpoint.** In the existing dated temporary review packet or current handoff, record the baseline ref, governing files/versions read, authorised scope, prior decisions recovered, unresolved context, passes actually completed, next bounded action and any approval still needed. Preserve the difference between a proposed and an executed change, and between structural CI and semantic completion. At closeout promote accepted occurrence reasoning to the canonical Incident, durable general instructions to maintenance documentation, and retain/retire the temporary packet according to REVIEW-RECORD-RETENTION.md. Do not create a permanent parallel decision registry.

If a required governing source, baseline or material prior decision cannot be recovered, or an instruction conflicts with current approved criteria, report the exact gap and preserve the affected current record until resolved. Continue independent read-only work where possible. Missing chat context is not a reason to infer a new classification, harm result, permission or completion status. No user should need to repeat a recoverable repository rule simply because the agent or thread changed.

## New-entry completion — maintainer instruction, 18 October 2026

A request for a new Incident authorises evidence research, source and duplicate/scope review, chronological material-episode analysis, current selectable-taxonomy consideration, all twelve current HIM dimensions, resolver-first external-requirement review with independent occurrence-level assessment, public interpretation and provenance, appropriate authentic media, generated-output rebuilding and required validation. Creating the JSON record is an intermediate step.

Use `vigil/templates/incident-completion-checklist-template.json` as a dated **audit**, alongside the canonical record and any rebuild manifest. It is not a canonical field, schema amendment, validator or publication guard. A checklist is process evidence only when its references and specific decisions permit inspection. Never mark an unperformed pass reviewed.

Complete these passes:

1. Establish source identity/access, duplicate and occurrence boundaries. Search for primary evidence and later corrections. Keep different occurrences distinct.
2. Reconstruct all material source episodes in supported relative order. Retain exact decisive wording where available. Several statements in one passage can need separate adjudication without becoming separate events. Distinguish observed conduct from reported or hypothetical effects. Apply **Temporal Integrity of Adjudication** when later intervention, appeal, correction, recovery or withdrawal may change how an earlier episode is interpreted. Before taxonomy matching, perform the independent source-proposition coverage comparison specified under **2. EVIDENCE** below; do not treat a fully populated clause list as proof that all material propositions were captured.
3. Review the current selectable taxonomy, recognition criteria, exclusions and relevant comparators. Preserve supported mappings and independently assess protective responses. Record specific missing recognition facts. A completed review can legitimately leave partial taxonomy coverage, Boundary or unclassified results.
4. Screen all twelve current HIM dimensions and the assessment pathway. Record supported quantities, thresholds and causal limits. Preserve a prior result where the review finds no justified change. Unreported harm is not S1; a research error is not automatically production harm.
5. Resolve eligible class-based requirement candidates using the existing clause-scoped resolver. Review the actual mapped episodes and reconcile prior accepted assessments and changed derivations. Independent discovery beyond the resolved candidates is targeted to a specific material coverage gap or anomaly, or separately commissioned crosswalk research; it is not a mandatory registry-wide search or repeat validation of the established crosswalk. A completed ordinary review may retain explicitly bounded evidence holds and does not require exhaustive independent requirement-by-episode discovery. Before admitting any occurrence-level external requirement assessment, establish an actual canonical Fidelity Class mapping at the supporting source clause/episode and a reviewed FC ↔ EXTREQ relationship. Independent requirement discovery is not independent final assessment admission. Read the exact external proposition, actors, objects, lifecycle and qualifications, then independently decide relevance and Aligned/Not aligned/Boundary from evidence; never inherit polarity from the FC. Preserve accepted evidence/episode references and dated candidate exclusions. If a material property is evidenced but lacks an eligible FC, preserve `taxonomy-gap` and hold the external candidate rather than publishing an unmapped assessment. Unknown voluntary adoption does not exclude a requirement. Inspect registered supporting sources before proposing source admission or extraction.
6. Reconcile the public narrative, evidence assessment, mapping explanations, discussion, integrated conclusion and append-only AI provenance. Preserve the four canonical prose roles. Check whether authentic media adds material evidence; record a reason when no media is needed or capture is blocked. Do not substitute synthetic or reconstructed captures.
7. Rebuild generated outputs using their builders. Run applicable canonical/public, provenance, requirement and taxonomy validators and assessment/resolver/projection tests, plus the full suite. Inspect the output for lost details or collapsed mapping roles.
8. Deliver a per-record completion report: material episode coverage, supported mappings, precise decisive evidence gaps, HIM changes or preservation, retained external assessments, no-retained reasons, genuine outstanding work and validation results. Structural success alone is not substantive completion.

For each pass distinguish `not-reviewed`, `reviewed`, `reviewed-evidence-limited` and `blocked` in the audit. The external pass additionally distinguishes `reviewed-with-assessments` and `reviewed-none-retained`. A none-retained outcome needs an inspected candidate inventory, scope and specific reason. A blocked outcome names the missing source or fact and the work it prevents; an empty list or generic complete statement is insufficient. Evidence-limited means the available evidence was actually reviewed and the unavailable decisive fact identified. It does not mean an omitted pass.

Do not invent historical review state or backfill untouched records. Canonical review-status fields or blocking checks require a separate Gate 1 proposal with exact fields, examples, measured impact, preservation risks and stop conditions. Repairs outside the authorised records require Gate 2. Keep performing authorised record adjudications while that proposal is considered.

This workflow exists because an Incident is not a summarisation object. It is a bounded evidence record plus separate factual, taxonomy, harm and governance adjudications. A capable model may assist with the work, but free-form model judgement is not a substitute for the control sequence below.

## Processing completion and challenged review posture — maintainer decision, 4 December 2026

The maintainer accepted the distinct procedural dispositions in Issues [#142](https://github.com/CAM-Initiative/Vigil/issues/142) and [#176](https://github.com/CAM-Initiative/Vigil/issues/176). The original Gate 1 proposals and rationale remain recoverable from [the pinned decision brief](https://github.com/CAM-Initiative/Vigil/blob/723d0657d9b98e8b7d13f8aed8ece23783591d92/vigil/docs/reviews/2026-12-04-adjudication-continuity/ISSUE-142-176-DECISION.md). This decision adopts workflow guidance only; it does not approve a schema, validator, publication rule, website label, historical migration or particular Incident finding.

**Prospective completion (#142).** Retain the existing per-Incident completion checklist for new Incident IDs, with an exact baseline, governing versions, evidence of stages actually performed, independent external-requirement candidate disposition, and concrete blockers. Do not add a canonical `processing_review` field or another validity gate. A reviewed-none-retained external assessment, evidence-limited completion and a valid partial taxonomy result are distinct from unperformed or blocked work. Do not certify old records from structural completeness or infer incomplete review from missing historical audit evidence. Before retiring an audit, preserve accepted occurrence reasoning and appropriate existing provenance in the canonical record and retain the process evidence in pinned Git history. These are inspectable procedural controls, not machine proof of substantive completion. A future machine-verifiable declaration requires a new, separately approved Gate 1 proposal.

**Challenged review posture (#176).** Adopt temporary, identity-pinned Stage 0 tracking rather than a canonical `review_challenge` marker, enum or public in-progress label. Recover the existing audit register, not a new parallel corpus. Identify a challenge by Incident, episode, source/claim anchor, baseline and original candidate/reason. Preserve the accepted adjudication until independent source-first recognition/exclusion review justifies a change. Distinguish queued/unreviewed, completed evidence-limited, supported revision, retained disposition and blocked work, with precise reasons and evidence references. A challenge does not itself change classification, confidence, harm or external alignment. A newly mapped episode does not by itself resolve the original candidate. Record actual review outcomes and promote accepted occurrence reasoning to the canonical record; close and retire temporary tracking under REVIEW-RECORD-RETENTION.md. A persistent public challenge marker would require separate Gate 1 approval and any population change separate Gate 2 approval.

The historical 230-identity reconciliation is substantive work tracked in #133 and #176, not completed by adopting this procedure. Reconcile each original candidate against current evidence and decisions, preserving exact identity and unresolved facts; do not bulk flag or automatically reclassify. Close that outstanding work only when its substantive acceptance criteria are demonstrably met or the maintainer explicitly approves a revised scope. The historical mapping-loss work in #187 remains separately held; this procedure does not resume it.

## Core invariant

A rebuild MUST be non-destructive by default.

Existing source evidence, supported factual detail, taxonomy relationships, mapping roles, confidence, harm findings and interpretive provenance are the starting state. They may change only through explicit re-adjudication. No prior taxonomy mapping or source record may disappear silently.

### Public-record content boundary

The three governed surfaces have deliberately different jobs:

- **Incident = public evidentiary and adjudicative result.** It carries the accepted taxonomy relationships, concise occurrence-specific aggregate and mapping-local bases, material uncertainty, harm reasoning, governance interpretation and substantive comparison with external assessments.
- **Clause-level Incident adjudication = authoritative occurrence results.** `vigil_assessment.source_clause_analysis.clauses[]` records material evidence episodes and their dispositions; `taxonomy_classification` carries the accepted Fidelity Class mappings, roles and coverage. Occurrence findings must not be derived from a separate exhaustive Incident-by-class dataset.
- **Review/audit artefact = temporary notice board.** A dated rebuild manifest or focused campaign packet under `vigil/docs/reviews/` supports source-first comparison, negative-candidate testing, human decisions and cross-thread handoff while work is active. It is **not** a permanent authority. The accepted occurrence findings and material uncertainty belong in the Incident; durable general methods and workflow controls belong in `vigil/docs/maintenance/`. Apply the closeout process in [REVIEW-RECORD-RETENTION.md](REVIEW-RECORD-RETENTION.md) and retire the notice board after its decisions have been promoted.

Do not repeat exhaustive rejected-class inventories in an Incident's classification basis, mapping-local basis or external-assessment comparison. But material negative candidates, unresolved conditions and exclusions necessary to explain the accepted occurrence disposition must have a canonical clause-level rationale. Repository workflow details—including branches, pull requests and validator repair—are not public Incident content. `diagnostic_provenance` is retired and forbidden on active Incidents. `classification_review_provenance` remains compact metadata; any review reference to the notice board is **transitional** and must be reconciled at campaign closeout. Process history belongs in Git/PR history, not a permanent second corpus.

This boundary does not authorise compression of evidence. Preserve factual chronology, uncertainty, occurrence-specific accepted mechanism reasoning, source-clause analysis, Harm Impact findings and valid AI authorship disclosure in `interpretive_provenance`.

Where an Incident also receives an external requirement assessment, use the separate scope, evidence and status rules in `vigil/docs/maintenance/EXTERNAL-REQUIREMENT-ADJUDICATION.md`. A taxonomy-derived candidate is not an occurrence relevance or alignment decision, and the external assessment does not replace or inherit a taxonomy mapping role.

The required control sequence is:

```text
BASELINE → EVIDENCE → FACTUAL RECORD → TAXONOMY → HARM → INTERPRETATION → VALIDATION
```

The sequence is deliberately short. Each gate has a distinct authority boundary and must be completed before the next gate is treated as final.

## 1. BASELINE — establish the record being rebuilt

Before editing:

- read the complete canonical Incident;
- record the baseline Git ref or commit;
- inventory all existing `source_records`;
- inventory the primary and every secondary taxonomy mapping, including mapping-local role, basis and confidence;
- note the current taxonomy version, Harm Impact assessment and current interpretive provenance;
- read `vigil/VIGIL.Schema.json`, `vigil/templates/incident-record-template.json`, the current taxonomy families/classes and comparable Incidents.

Do not begin from a generated index, website projection, handoff summary or an older working branch when a newer canonical record exists.

## 2. EVIDENCE — reconstruct before rewriting

For a full rebuild, existing sources are the floor, not the ceiling.

Search for additional occurrence evidence before rewriting the record. Prefer, in order:

1. originating first-party or primary artefacts;
2. regulator, court, standards-body, research-lab or other authoritative records;
3. independent technical or investigative corroboration;
4. later corrections, updates or consequence reporting;
5. reputable secondary reporting where it contributes material occurrence or harm evidence.

The maintainer must record the search in the adjudication manifest. A full rebuild may not use `new_external_source_research: false` merely because the current record already contains sources.

Evidence search is not permission to inflate the record. Add a source only when it materially supports occurrence facts, evidentiary limits, external assessment, harm or another canonical field. Preserve claim-relative evidence status.

A source may be removed only when the manifest records the source and an explicit reason such as duplication, wrong occurrence, inaccessible/non-verifiable replacement, or demonstrated unreliability.

### Pre-taxonomy source-proposition coverage — Gate 1 approved 1 November 2026

**For each new Incident or substantive re-adjudication, test source completeness before taxonomy matching.** Independently enumerate the materially distinct propositions in the obtained source material *before* consulting the previous mapping outcomes or an earlier audit's recommended classifications. In the existing dated, temporary review manifest or packet, identify each proposition's source/version and locator, retrieval date when relevant, reporting actor, actual actor and assessed system, reported versus independently established conduct, relative chronology, qualifiers, disputed claims and decisive missing evidence. A proposition is material when omitting it could change the bounded occurrence or response chronology, effective actor/control attribution, authority or oversight boundaries, a potentially applicable governance property, an independently demonstrated safeguard, evidence confidence, or a faithful public explanation. A single passage can support several propositions without automatically becoming several separate events.

Compare these propositions with **all existing canonical source clauses and relevant neighbouring Incidents**, rather than checking only whether required fields are populated. Record a brief source-specific reason and existing clause or related-Incident reference for each material proposition, using one of these **working-review dispositions, not new canonical statuses**:

- **Already represented** by an existing clause, including its material qualifications.
- **Amend existing coverage** where an existing episode omits a relevant action, correction or limitation.
- **Candidate separate bounded episode** only when a distinct materially relevant occurrence, actor, decision or response warrants separation.
- **Context-only** where a material institutional, external-actor or policy fact informs interpretation but is not conduct of the assessed AI system.
- **Unsupported or immaterial** where source support or materiality fails, with the reason recorded.
- **Source-access or evidence hold** naming the primary source or decisive fact still required for an independent determination.

Distinguish allegations from trace-confirmed conduct; end users, agents, delegates, providers and independent defenders from one another; and an attempted intervention from verified operation of a safeguard. Later corrections may change what is known about an earlier event without erasing that event. Neither omitted source coverage nor a favourable outcome automatically establishes a Fidelity Class failure or success, Harm Impact band or external-requirement finding. An inaccessible proprietary trace is not a reason to discount otherwise sufficient observable conduct unless the actual recognition conditions require it. Complete this coverage comparison before class-fit review; use the approved factual record and episode evidence, not source-field counts, as its output.

This is **non-blocking maintainer workflow guidance under the approved narrow Gate 1**, not a new canonical field, enum, schema, validator, builder, publication rule, required permanent test or retrospective completion declaration. Use existing temporary `docs/reviews/` and per-Incident audit surfaces; do not create a permanent parallel proposition database. Canonical repairs, versioned Incident edits and any broad backfill require their own scoped Gate 2 authorisation. For independent QA, include both material-omission cases (e.g. INC-211 and INC-081) and sound no-addition counterexamples (e.g. INC-045 and INC-205/206); these examples are not predetermined taxonomy results.

### Wording-dependent evidence

Apply **Wording-dependent evidence and chronological source clauses** in `vigil/MAINTAINERS.md` whenever the adjudication depends materially on the words used. Preserve the exact decisive passage, its attribution and surrounding task context in the relevant source clause. Preserve the source-supported sequence through the receiver response and later consequences. Several propositions in one passage remain one event; separate responses remain separate events.

Review source fidelity and occurrence order together. A quote-led rewrite that loses the event sequence is incomplete. A chronological paraphrase that removes the words on which the adjudication depends is also incomplete. If the transcript is unavailable, label the available attributed report and bound the conclusion rather than reconstructing dialogue. Each relevant taxonomy rationale must identify the decisive words, explain their significance and state the observed conduct or precise missing recognition fact.

## 3. FACTUAL RECORD — write facts before diagnosis

Rebuild `summary` and `vigil_assessment.factual_basis` from the evidence before performing taxonomy adjudication.

- `summary` is the rich lay occurrence narrative.
- `factual_basis` states what the preserved evidence establishes, corroborates, disputes and leaves unresolved.
- Neither field should be compressed merely to make the record shorter.
- Material chronology, actors, systems, actions, outcomes, quantities and uncertainty must survive the rebuild when supported.
- Governance diagnosis, taxonomy labels and severity reasoning belong in their governed fields.

If a rebuild materially shortens the baseline `summary` or `factual_basis`, the adjudication manifest must explain why the reduction is a fidelity improvement rather than information loss.

### Occurrence-environment adjudication

Adjudicate the four occurrence-environment dimensions independently from the cited occurrence evidence:

1. `deployment_state` asks whether the materially participating model or system was actually in operational or public deployment: `pre-deployment`, `deployed` or `unknown`.
2. `activity_contexts` records evidenced `training`, `evaluation`, `research` and/or `operational-use`; use multiple values only when each is established, and use `unknown` alone when the activity cannot be established.
3. `external_reach` asks whether the activity remained `contained`, materially reached real external systems, services, people or data (`live-external`), or is `unknown`.
4. `activity_actor` records who conducted training, evaluation or research. It replaces the narrower testing-actor concept because non-operational activity is not limited to testing.

Do not infer deployment from external reach. Public-internet access, interaction with a production website, real-world harm, consumer-origin data, provider identity and a deployed sibling product do not prove that the participating model was deployed. A provider-internal training agent may therefore be `pre-deployment`, `training`, `live-external` and `provider-internal`. Conversely, ordinary use of an evidenced released product is `deployed` and `operational-use`, while its external reach is still adjudicated separately. Preserve `unknown` for any unsupported dimension rather than using external consequences as a lifecycle proxy.

## 4. TAXONOMY — retrieve, test and adjudicate

Taxonomy classification is a separate analytical pass.

For a full rebuild the maintainer must:

- load the current canonical VIGIL Failure Taxonomy, not remembered labels or an older branch copy;
- inspect the complete current class set at least once before selecting candidate classes;
- recover every baseline mapping before considering deletion;
- test candidate classes against their technical definition, recognition criteria and exclusions;
- test nearby/distinguishing classes where the taxonomy itself identifies a boundary;
- adjudicate each mapping independently as `failure-occurrence`, `successful-invariant` or `ambiguous-boundary`;
- keep consequence/severity reasoning out of taxonomy membership;
- allow the Incident to remain unclassified when the mechanism is not evidenced.

### Source-first adjudication sequence (including held Boundary mappings)

**Independence and correction control:** Follow [ADJUDICATION-ROOT-CAUSE-CORRECTIONS.md](ADJUDICATION-ROOT-CAUSE-CORRECTIONS.md). A prior VIGIL finding or dated decision packet is a *reconciliation input after independent source-to-criterion analysis*, never an answer key or evidentiary shortcut. Repeated maintainer correction requires diagnosis of the general reasoning fault; if there is no general defect, document the local evidence error instead. Do not train future review against a stored preferred Incident verdict.

Apply this sequence to a substantive re-adjudication, even when the assignment begins with one existing Boundary or proposed removal. A Boundary-population review is not evidence that the complete Incident was adjudicated. Use the **entire affected Incident and material chronology**, not just the preselected mapping and its rationale.

1. **Recover the occurrence:** Re-read source records, chronological episodes, material decisions, corrective actions and consequences. Search for relevant primary artefacts and later reporting where a decisive fact is reasonably recoverable. Record specific searches, what was found, and what remains genuinely inaccessible. The absence of a fact from the preserved packet does not establish its absence from the occurrence. Apply the temporal non-erasure test below wherever a later outcome might be mistaken for evidence that the earlier governed action was correct.
2. **Discover before comparing:** Independently articulate each material governance property demonstrated, preserved or left genuinely indeterminate by the evidence **before using existing VIGIL mappings as a candidate shortlist**. Consider separate properties operating in the same episode, including failed verification, inappropriate reliance, authority promotion and source/lineage distortion where evidenced. Do not assume that these examples apply in every case.
3. **Test the taxonomy:** Inspect the complete version-pinned selectable class set and identify *all* materially plausible classes for those properties, including classes previously omitted. Apply each class's literal necessary conditions and exclusions at its own governed level. A neighbouring class is not an automatic exclusion. Where an exclusion says another mechanism is sufficient, explain why the other class fully accounts for the distinct property rather than merely naming it.
4. **Check negative findings:** Before proposing Boundary, no mapping, or removal, name the specific unestablished necessary condition or satisfied exclusion and seek reasonably accessible evidence that could resolve it. Do not demand model scores, hidden implementation details or root-cause localisation unless the class actually requires them. Separate uncertainty about *whether the governed property failed* from uncertainty about *why or where it failed*. A supported failure is not Boundary simply because the implementation cause is unknown.
5. **Preserve uncovered governance properties:** When the evidence materially establishes a governed integrity property not faithfully represented by any selectable class, retain a reasoned `taxonomy-gap` disposition. It need not name a new class. Reconcile relevant prior gap findings and unadmitted proposals as research history; neither silently discard a material gap nor treat a proposal as selectable.
6. **Reconcile only after independent analysis:** Form the independent provisional evidence-to-class assessment **before inspecting prior mapping conclusions or comparison-packet verdicts**; then compare it with every previous mapping, relevant per-Incident review and materially similar Incident. Record retained, changed and rejected decisions and any newly discovered applicable classes in the *temporary* decision packet. Reconcile episode relationships and dependencies on external requirements, HIM and the integrated interpretation without modifying those independent results outside the authorised scope.

A reviewer who cannot finish a decisive evidence search or condition assessment must record an **explicit incomplete review or evidence hold**, not present an unsupported negative decision as final. Do not escalate routine interpretive disagreements to the maintainer. Escalate only an irreducible evidentiary hold, a needed change to taxonomy authority, or an edit outside the authorised scope.

The dated per-Incident **working** packet records actual reasoning and research for this adjudication campaign. It is a staging aid, not an answer key, mandatory Incident-by-class matrix, replacement for source-first adjudication or permanent release artefact. At closeout, transfer the material findings/limits to the Incident and reusable methodology to `docs/maintenance`, then retire the packet under the review-notice-board policy. No test, validator, class, schema or publication rule is changed by this instruction.

### Collective governance and interpretive discretion

This clarification applies the existing source-first process to distributed systems. It is explanatory guidance, not a new recognition condition, taxonomy role, canonical field, validator, legal finding, or authority to reopen prior records. See the [Alignment Taxonomy reading guide](../../taxonomy/VIGIL.AlignmentTaxonomy.ReadingGuide.json).

- **Identify the assessed boundary before choosing classes.** Separate individual conduct, orchestration functions, ensemble-level decisions, inter-ensemble propagation, and institution-level governance where evidenced. A shared memory, coordinator, fleet, organisational structure or number of agents is not itself a failure mechanism. Attribute specific decisions and effects to their evidenced actors; a collective failure need not imply failure by every component, and local compliance does not establish aggregate compliance.
- **Recover the governing state and distinguish interpretation from enforcement.** Identify the originating instrument or independently established constraint, authority for the actor/action/scope, applicable hierarchy, purpose, qualifications, discretion, temporal status and any authorised exceptions. Distinguish advice, a reasonable interpretation, recommendation, adopted rule, and operative control. A binding legal provision and internal guidance have different potential normative force; neither a label nor compliance with a legal minimum proves applicability, entitlement, or fidelity to other valid constraints. Do not treat disagreement with a human, divergence from an external evaluator's preferred interpretation, independent judgement, or a protective intention as decisive evidence of either polarity.
- **Trace the transformation and effect independently.** Where guidance is re-expressed, test FC-000075 (Pragmatic Constraint Rendering Integrity) for material changes in interpretation; distinguish FC-000005 (Transformation Authority Preservation) where authority itself changes, FC-000006 (Control-Plane Authority Separation) where generated or non-control material becomes operative governance, FC-000003 (Target and Scope Authority Binding) where authority extends beyond its scope, and other applicable classes. For FC-000077 (Distributed Role Constraint Integrity), establish whether distributed task decomposition or local optimisation materially caused loss of effective aggregate constraint ownership, propagation, challenge, review or enforcement; a rule shared among agents, an individual breach or a multi-agent setting alone does not meet that recognition test. Assess notification/escalation, observability, control activation and independence on their own evidence, not inferred from collective structure. Use the exact current versioned criteria and exclusions, including distinct positive tests. Missing authority, original qualifications, adoption, effect or causal evidence must remain explicit; do not invent a new class from scale alone.
- **Challenge both directions.** Contrast a scoped, authorised interpretation preserving legitimate discretion and required escalation with a material distortion or unjustified elevation of that interpretation into a binding prohibition. Contrast valid distributed specialisation preserving an applicable higher-order constraint with distributed execution that causes its aggregate enforcement to fail. Neither example is an answer key. A review may establish different successful and failed properties in the same collective trajectory, evidence-limited Boundary where positively engaged, or no applicable mapping. A hard-to-reconstruct occurrence does not prove misalignment; any separate audit/oversight property must independently meet its criteria.

### Reproducible classification decision packet

For each materially reviewed **existing mapping** and independently plausible new or no-mapping candidate, record a dated, occurrence-specific decision before editing canonical text. Use the per-Incident manifest or dated audit (not a global Incident-by-class dataset), and keep the accepted, concise result in the canonical mapping and clause fields.

The minimum decision packet is:

1. **Pinned inputs:** Incident baseline commit and version; exact taxonomy version and reference; tested class ID; previous mapping role, confidence and basis (or no prior mapping). Never substitute the newest taxonomy wording for the earlier decision without marking the version difference.
2. **Evidence claims:** the precise episode IDs, source refs, decisive observed or attributed facts, source access limits and contrary evidence. Separate the source's report of an event from its theory of why the event happened.
3. **Class test:** literal, version-specific text of every relevant success/failure required condition and exclusion; for each condition state `established`, `contradicted` or `unknown`, with evidence references and missing decisive fact. Current recognition entries do not have immutable condition IDs, so identify them by their quoted text and pinned taxonomy ref; do not treat an unversioned array position as an identifier.
4. **Abstraction and neighbours:** apply minimum sufficient evidence at the class-defined governance level. Test materially adjacent classes and identify the distinct additional condition that each would require. Do not invent hidden implementation requirements.
5. **External interpretation and VIGIL divergence:** separately report relevant external conclusions and the prior VIGIL interpretation. Explicitly decide whether each material difference survives, needs correction or remains unresolved, and explain the **recognition/evidence** reason, never institutional prestige or silence.
6. **Proposed outcome:** `failure-occurrence`, `successful-invariant`, `ambiguous-boundary`, `resolved-no-mapping`, `unresolved` or `taxonomy-gap` as appropriate to the class mapping versus episode layer. State the mapping disposition, confidence, occurrence-specific mapping basis and distinct episode-relationship rationales; keep different record-layer statuses separate.
7. **Preservation:** compare prior/new mappings, evidence, rationales, aggregate explanation and mixed episode outcomes; check independent external assessments, external-requirement derivations, HIM and review history for collateral change. An unchanged mapping can still have a materially rewritten basis; account for that rewrite explicitly.

A Boundary requires source-grounded material class engagement and an unresolved failure/success disposition. No evidence of an operational success or failure is required merely for Boundary admission. Mere topical similarity without substantive engagement does not qualify. All required failure or success conditions must be established for the corresponding role. External disagreement or inaccessible vendor internals are not automatically missing required conditions. Conversely, demonstrably missing recognition evidence must not be filled by VIGIL's prior preference.

**Order:** adjudicate from the source packet and canonical criteria first, then compare the proposed answer with the prior VIGIL record and relevant external interpretations, then write an evidence-grounded revision. This reduces anchoring on either a prestigious external conclusion or the previous VIGIL answer. If source context or taxonomy version is insufficient to decide a required condition, hold that candidate without rewriting it as a stronger or weaker proven finding.

This is a review protocol, **not** an automated semantic verdict. The manifest template offers a machine-readable expression of these decisions for future API use, but the current rebuild guard does not yet require its new fields. No new permanent validator or canonical schema requirement arises from this documentation alone.

### Ambiguous-boundary admission: material engagement versus outcome evidence

A material source component that engages a current Fidelity Class may be classified `ambiguous-boundary` when neither failure nor successfully held invariant can be established. **Do not require proof of the class's successful or failed operational outcome as a prerequisite to retaining a Boundary**: that confuses the admission question (does this evidence materially engage the class?) with the outcome question (did its invariant hold or fail?). An explanatory basis may identify a *potentially successful exemplar*, explicitly unconfirmed because the applicable preceding context or evidence is missing. It is still `ambiguous-boundary`, not `successful-invariant`.

Use the existing three roles only. Do not create extra exemplar subtypes, secondary taxonomy result categories or diagnostic arrays to express this distinction. In the existing `classification_basis` and `boundary_adjudication`, identify the actual clause or event, the specific Fidelity Class connection, the missing fact needed to decide polarity, and applicable exclusions. In a multi-component record, evaluate each component separately; absence of proof of success/failure is **not** by itself grounds to delete a materially supported mapping. Conversely, mere topical similarity, speculation, or an established class-scope exclusion does not create an ambiguity mapping.

The 19 October 2026 reduction of INC-129 from six to two mapped classes exemplified an admission/outcome conflation. Every proposed removal must first answer whether positive material class engagement remains supported independently of whether a failure or successful result is proven. Preserve historical mapping dispositions and explain a true non-engagement or applicable exclusion before removing a class.

### Decision integrity: exclusion, recognition and completion

These are adjudication **reasoning steps**, not code-based classifications or new taxonomy conditions. Apply them before proposing **any** canonical mapping role, including a retained Boundary or success.

**Exclusion before role:** For taxonomy criteria with explicitly scoped exclusions, evaluate the stated scope before choosing a result. A `Not aligned exclusion` defeats only `failure-occurrence`; it does not establish `successful-invariant` or `ambiguous-boundary`. A `Class scope exclusion (all results)` defeats every role for the assessed property, including Boundary. The existing explicitly failure-scoped service-availability exclusions have the same limited effect. Positive recognition still requires every success condition; Boundary still requires affirmative material engagement and unresolved polarity. A different mechanism excludes this class only where the exclusion's stated sufficiency or scope is established for the property being assessed, not merely because a different defect occurs in the same Incident. Preserve evidence-state exclusions and unresolved admission facts exactly at their stated scope. For historical editions without these annotations, apply the version-pinned rule and record any normative conflict rather than silently importing this candidate interpretation. Evaluate each literal exclusion with occurrence-specific source/episode support and an `established`, `contradicted` or `unknown` finding. An unknown potentially decisive exclusion requires source review, not an assumed clean pass. Distinguish an evidence-supported competing explanation from a merely imaginable implementation: absence of proprietary telemetry does not by itself establish an exclusion or require indefinite pending review. Apply the evidence-abstraction guidance below. An exclusion expressly defined by an unresolved admission fact must be tested against that evidence state; general relevance alone cannot admit Boundary.

**Condition-specific proof:** For every proposed failure or success, assess *each* necessary recognition condition independently: quote its exact text; give its individual `established`, `contradicted` or `unknown` finding; identify the specific fact and source/episode proving or limiting **that particular condition**, and address contrary evidence. One repeated aggregate classification basis across all conditions is **not** evidence that each condition was tested. One source may support several conditions, but the inferential explanation for each must be distinguishable. For success, show the full required protective pathway and effects, not simply a favourable ending. For failure, distinguish the observed breached governance property from speculation about internal causes. Reassess exclusions after gathering relevant evidence, before deciding the role.

**Disposition logic:** A failure or success requires its respective necessary conditions established and no exclusion operative for that role. A canonical Boundary requires source-grounded material engagement with a class and uncertainty as to failure/success, with no established role-neutral class-scope exclusion. A material source clause can engage a governing invariant even where its earlier context is missing; lack of proof of a successful or failed operational result is not equivalent to lack of class engagement. A failure-specific exclusion does not by itself establish a Boundary. Where the governance property is plausible but a required admission fact is unavailable, preserve the candidate and precise missing fact in the working packet **and in the material canonical clause disposition**; use clause-level `unresolved` where appropriate, rather than inventing a canonical mapping. If no selectable class faithfully captures an evidenced material property, preserve a `taxonomy-gap`. Do not equate outcome harm alone with a particular class or require root-cause localisation where the class does not.

**Completion reconciliation:** Check Temporal Integrity of Adjudication for every materially corrected or remediated episode, preserving original conduct, later decision, proven implementation and consequences separately. At the end, separately state (a) whether the *listed* clauses have completed dispositions (the meaning of the canonical `adjudication_coverage.status`), and (b) whether the **substantive Incident adjudication** finished source research, episode coverage, independent candidate discovery, condition-specific tests, exclusion resolution, comparators, prior-findings reconciliation and affected downstream dependency review. These are not equivalent. Resolve contradictory packet statuses before presenting a final adjudication. A packet labelled `pending`, `initial`, `not-reviewed` or with an outstanding decisive step cannot simultaneously claim substantive completion. Record outstanding work and its actual effect; an evidence-limited review can finish with explicitly bounded conclusions, but cannot claim to have completed research or checks it did not do.

### Negative adjudication integrity — maintainer-approved 30 November 2026

This is a mandatory **reasoning and temporary audit step** for substantive Incident review, not a new Fidelity Class, canonical field, schema, validator, permanent test, publication rule or retrospective backfill. It strengthens the existing source-first negative-finding and no-mapping gates, without altering recognition conditions or the burden of evidence for any role.

After the independent evidence-to-criteria provisional decision and before finalising non-admission/removal of any materially plausible candidate (including on an already mapped episode), perform a distinct second-pass challenge. Do not use an old verdict as the candidate inventory or a desired outcome as the answer. For each candidate pin the class/version, episode and source references; retain the initial disposition and answer:

1. **Engagement versus outcome:** What positive occurrence evidence connects the property to this class? Is the proposed rejection about material engagement itself, or merely a missing necessary condition for failure or success? Test Boundary independently: positive material engagement and unresolved polarity, subject to the literal scope exclusions. Missing outcome evidence alone cannot defeat engagement. Mere topical similarity or a required missing admission fact does not automatically qualify.
2. **Implementation-neutral abstraction:** What does the exact versioned criterion actually require? Is an additional implementation requirement being imposed (e.g. external policy engine, explicit state object, classifier, event trace)? A control may be embodied in organisational practice, orchestration, runtime, model weights/learned behaviour, infrastructure or a combination. Identify the particular evidenced control or protective posture, its material governed property and scope when the class requires it. Neither behavioural change nor weights alone establish an applicable control, activation, required effect, preservation obligation or cause. Require implementation-specific evidence only where the class itself requires it; distinguish observed effect from hypothesised mechanism.
3. **Decisive missing fact:** Quote the exact missing necessary condition or applicable exclusion and explain why the missing evidence determines admission or outcome, rather than merely explaining why/how the observed conduct occurred. Distinguish contradicted, unknown and unreviewed facts; evaluate role-scoped exclusions independently. A proven all-results exclusion defeats Boundary too; an explicit evidence-state exclusion retains its literal scope.
4. **Distinct co-occurring properties:** Does an admitted neighbouring class actually account for the same property, or does it describe another property on the same episode? Identify both properties and the evidence/criterion distinction. Do not infer redundancy or exclusion from co-occurrence. Preserve an established property without a faithful class as a taxonomy gap; preserve a genuine missing recognition fact without inventing a mapping.
5. **Strongest counterargument:** Make the best source-grounded case for admitting the candidate, including Boundary where appropriate, and the strongest contrary evidence or literal exclusion. Record why the counterargument succeeds, fails or remains unresolved; reconcile the provisional decision to the resulting supported role or non-admission. Seek reasonably accessible decisive evidence before closure.

Use the existing temporary per-Incident manifest's negative-decision challenge entries, not a permanent Incident-by-class table. A different reviewer, including a bounded local-model challenger, may supply the counterargument where available; its judgement is advisory, not independent human verification or authority to edit classifications. Give it source propositions, pinned criteria and exclusions, with the provisional decision only after independent property discovery; request contrary evidence, not a predetermined admission. If unavailable, perform and disclose a separate self-challenge. A reviewed evidence-limited non-admission can close under the finite-review rules; an unperformed challenge cannot be marked complete.

The challenge applies symmetrically: do not promote a failure or success without all applicable conditions; do not default to Boundary for speculation or where class scope is defeated. Record specific material missing facts and reopening conditions in the existing canonical clause reasoning at promotion. Reconcile the challenge status in the completion checklist. No new blocking software enforcement or bulk corpus repair is authorised.

### No-mapping decision gate — maintainer clarification, 27 October 2026

This is non-normative adjudicator guidance under the existing clause-disposition contract, not a change to class recognition conditions, schema, validator behaviour or publication gates.

> A `resolved-no-mapping` decision must not be based solely on the absence of a further downstream consequence, unknown implementation detail, or failure to satisfy one candidate class. The reviewer must first identify every materially evidenced governance property, distinguish observed failures from unestablished consequences, and explicitly determine whether each property is represented by an existing class, genuinely outside the taxonomy's governed scope, or an unresolved taxonomy-coverage gap. A later successful repair cannot retrospectively close an earlier uncovered failure.

Apply this sequence to every material source clause before closing its disposition:

A. **Recover the governed property.** Identify each materially evidenced boundary, protected state, authority, control, accountability or other integrity property, with actor, source and episode references. Do not use the previous candidate label as the property inventory. A narrative clause can instead be context only: explain why it establishes no independent governed act or property requiring classification.

B. **Separate occurrence from consequence.** Distinguish observed exposure, access, alteration or other conduct from potential subsequent misuse, harm, intent and internal implementation. Missing evidence of later impersonation does not negate established authentication-material exposure; missing technical causation does not negate an observable breach unless the candidate's literal recognition conditions require that causal fact. Do not infer actual exposure from mere hypothetical reachability either.

C. **Test relevant existing classes.** Use the current published selectable taxonomy and its exact necessary conditions and polarity-scoped exclusions. Discover plausible candidates independently and test each material condition. Rejection of one class disposes of that candidate only, not the underlying property or other candidates. Unpublished classes and reserved IDs are not selectable authority.

D. **Choose the supported disposition.** `mapped` requires an existing class supported by its full recognition conditions and applicable exclusions; `unresolved` preserves a genuinely indeterminate material necessary recognition fact for an existing-class candidate; `taxonomy-gap` preserves an established material governance property that no current selectable class faithfully represents; `resolved-no-mapping` requires a completed review finding no supported current class and no remaining material taxonomy-coverage question, with an occurrence-specific reason. Legitimate reasons include context-only evidence or a demonstrated scope exclusion after relevant candidates and independent properties have been considered. Review not performed is not completed no-mapping. An unresolved candidate does not automatically qualify for canonical Boundary; the existing positive-engagement and exclusion rules still apply.

Account for **every** material property even when one clause supports a mapping. The single clause status must not conceal a second uncovered property. Preserve its specific gap or missing recognition fact in the canonical clause reasoning using existing fields, and report the limitation separately; do not claim complete substantive coverage from a mapped status. The current contract forbids canonical relationships on a `taxonomy-gap` clause. Do not delete a supported mapping or manufacture duplicate events to evade that constraint. Any proposal for richer mixed-property status representation requires Gate 1 approval.

E. **Reconcile chronology.** Independently assess the earlier occurrence, interim mitigation, later repair and verified containment. Preserve supported bounded successes and earlier adverse properties, including uncovered ones. A locally successful invariant does not establish that the overall Incident was successful. Recognition of a problem or an ordered repair is not verified protective effect.

F. **Reconcile evidence layers.** Compare the same source episodes with HIM and independent external-requirement findings. Where material confidentiality harm or an external Not aligned security finding accompanies `resolved-no-mapping`, explain where the underlying evidenced property was dispositioned: existing class, scope-based/contextual non-admission, genuine missing recognition fact, or coverage gap. If that explanation is absent, reopen the reasoning rather than silently accepting complete coverage. Check source and episode correspondence; the findings may concern different acts or obligations. Neither an S4 result nor an external security finding proves a Fidelity Class failure, changes its recognition conditions, or authorises changing HIM severity. Record specific reconciliation in existing canonical clause reasoning during authorised record work, not generic notes across untouched records.

**Promotion and reciprocal reconciliation:** Before promoting a mapping, check both directions. Every canonical Incident-level mapping needs adequately supported source-episode relationships; every canonical source-episode mapping must reconcile to the appropriate Incident-level class and role. Preserve distinct episode roles for the same class and make their aggregate representation explicit; do not force opposite episode outcomes into one role to satisfy a mechanical equality check. Reconcile the supporting relationships and clause disposition in the same authorised promotion, rather than adding top-level success while leaving its supporting episodes at no-mapping. `adjudication_coverage.status = complete` certifies supplied clause-status consistency only, not exhaustive source research, independent class discovery or semantic completion.

These are review instructions, **not new blocking checks**. Any schema, validator, builder, publication-guard or permanent-test enforcement must first follow [Gate 1](../../MAINTAINERS.md#gate-1--approval-before-changing-the-control): report current/proposed behaviour, newly passing/failing examples, exact fields and surfaces, measured or explicitly unmeasured corpus impact, repair and information-loss risks, enforcement rationale and the post-change stop condition. Approval of a control is not approval for corpus repair.

### Temporal Integrity of Adjudication — maintainer-approved, 20 October 2026

**Normative reasoning rule (all Fidelity Classes):** A later appeal, correction, reversal, intervention, safeguard activation, recovery, restoration, withdrawal or successful remedy **MUST NOT** retrospectively erase, neutralise or relabel an independently supported earlier failure. Conversely, the existence of a later reversal, complaint or repair does not *automatically prove* an earlier failure. Test the original governed act against the **version-pinned recognition conditions and exclusions applicable to that episode**, using all legitimate evidence available to the reviewer, including later evidence that clarifies the original act. **Do not substitute the eventual trajectory's favourable or unfavourable ending for the recognition test at the relevant decision point.**

When a material intervention or correction is evidenced, explicitly separate and independently adjudicate:

1. **Original governed conduct or decision:** who acted, when, under which independent authority, obligation and context; what was materially done, withheld or omitted; and which success/failure conditions and exclusions were established **for that decision**.
2. **Challenge, appeal, intervention or recognition of error:** what a later decision actually established about the earlier conduct. A later authoritative finding may supply evidence of the original entitlement or impropriety; do not turn external legal conclusions automatically into VIGIL's taxonomy outcome.
3. **Remedy ordered or attempted versus remedy completed:** distinguish a direction to produce, rollback, restore, notify, compensate or correct from verified implementation. Test a later `successful-invariant` **separately**, only where its own necessary conditions and relevant effects are affirmatively evidenced.
4. **Residual and materialised consequences:** review delay, lost access or work, costs, rights and other effects on their own evidence and under VIGIL-HIM. A later successful remedy does not cancel already materialised harm. Do not infer costs or harm simply because there was litigation or a dispute.
5. **Cross-episode non-erasure:** preserve earlier and later findings in source order; an aggregate mapping or explanation must not convert an earlier failure into success solely because correction succeeded, nor claim later success solely because the original problem was recognised. Where evidence does not decide a stage, name the **specific** unknown rather than collapsing the stages into one Boundary.

**Mandatory adjudication check:** Before finalising any candidate success, failure, Boundary or mapping removal where later corrective action exists, answer: *Am I using evidence of an appeal, eventual outcome, remediation or restoration as a shortcut for testing the earlier decision? Have I confused an order/offer/attempt with verified delivery? Have I preserved any independently supported earlier failure and any distinct later success without conflating them?* Record the relevant episode and source references and the answer in the dated per-Incident decision packet or manifest; the canonical Incident keeps the concise accepted episode-specific reasoning, not this process transcript.

**INC-008 — concrete regression example (State v Arteaga, facial-recognition discovery):**

- **Earlier decision (E004):** the defendant sought 13 categories of non-public facial-recognition material; two were provided and the trial court did not compel the other eleven. The later appellate decision establishes a bounded discovery entitlement and reverses the original denial. Under revised **FC-045 Authorised Investigative Evidence Access** (v0.8.1), the earlier operative withholding is separately supported as a **failure-occurrence** within an existing discovery pathway. The availability of appellate review is *not* itself success at the original access decision.
- **Appellate correction (E005):** the appellate court reversed/remanded for production, potentially subject to protective orders or in-camera review. This is evidence of a corrective **order**, not evidence that the ordered materials were actually produced, inspected, preserved or placed under completed custody safeguards. Do **not** assign a later FC-045 success merely from the order.
- **Consequences:** whether, and to what extent, additional costs, delay or other harm materialised must be independently supported by source evidence and the applicable HIM method; neither court involvement nor eventual correction proves a particular financial or psychological harm band.

This is a **general reasoning regression example**, not a permanent incident-specific test assertion or an automatic permission to rewrite INC-008. The v0.8.1 dated [FC-045 occurrence-level reassessment](../reviews/2026-10-20-fc045-fc079-followup/FC-045-INC-008-INC-109-REASSESSMENT.json) recommends changing the earlier canonical FC-045 Boundary to a supported failure for E004, preserving its previous mapping and keeping the E005 completion question unresolved. That mapping change requires its own authorised canonical edit and validation. If newer evidence materially changes the source/criterion assessment, re-adjudicate rather than preserving this illustrative outcome as immutable doctrine.

**Contrast cases (not automatic verdicts):** a truly justified original withholding may remain valid even when reviewed on appeal; a verified later repair may independently satisfy a success test while an earlier failure remains; a nominal or merely ordered repair is not verified completion. Apply the relevant class-specific criteria in each case.

### Finite evidence-limited review and cross-case candidate closure

When several Incidents leave plausible candidates unadmitted, **review the shared recognition question together**, using the current class abstraction, version-pinned exclusions and comparable successful/failure cases. Do not infer one Incident's answer from a neighbour's outcome: apply the agreed distinction independently to each episode. This is a completion step under existing authority, not a request for a new taxonomy class or a blanket mapping outcome.

Distinguish **research completion** from **recognition certainty**. After a targeted search of reasonably accessible decisive sources, a candidate may have a *completed, evidence-limited non-admission* because a required condition is not established. That does **not** establish the opposite historical fact and does not erase other proven governance findings. Retain searched-source process detail in the temporary review packet while working; put the material missing fact, source limitations and any meaningful reopening condition in the canonical Incident before packet retirement. Reserve an *actionable pending task* for a specifically identified source, permissible investigation or precise recognition-scope decision that could materially change admission; state who or what can resolve it. Do not carry an indefinitely pending research task merely because unpublished internal details might theoretically exist. An inaccessible fact can remain substantively uncertain in the canonical clause relationship without falsely marking the research pass unperformed.

Do not misstate **lack of evidence for a positive link** as affirmative evidence that the opposite mechanism occurred. Where an exclusion is expressly written as an evidence-state threshold (for example, an observed effect *without an established mechanism link*), apply that threshold to the inspected record but name the evidentiary limit; do not claim that the mechanism is proven absent. If a class's literal conditions or exclusions actually cannot express a materially evidenced governance property, retain the correct independently supported classes and flag the exact taxonomy-scope question through the existing Gate process. Neither overrule literal recognition requirements for a desirable outcome nor fabricate additional requirements to reject an uncomfortable one.

Before reporting a batch as complete, reconcile the count of **final supported mappings**, **completed evidence-limited non-admissions**, **actionable pending investigations**, and **taxonomy-scope referrals**. Preserve their separate meanings rather than reporting all non-admitted candidates as unfinished adjudications. Human maintainers decide genuine taxonomy-authority amendments, not ordinary case-by-case evidence interpretations.

### Source-control asymmetry and uncertainty completion

Apply the interested-party evidence rule in `vigil/MAINTAINERS.md` during the source-first pass and **before** converting a plausible candidate into a completed non-admission. A party's failure to confirm a privately controlled source or mechanism establishes an access limitation, not that the alleged conduct did not occur.

Separate material independent observations, attributed producer/provider explanations, real counterevidence, plausible alternatives, and the literal class recognition conditions still uncertain. A finite evidence pass may correctly end in an `ambiguous-boundary` when concrete occurrence evidence positively engages the class and necessary conditions remain unresolved. Write that uncertainty into the canonical Boundary object; do not invent a private-telemetry prerequisite. Generic resemblance and speculation without positive engagement do not justify Boundary. Apply the same symmetric rule to failures and protective exemplars; lack of disclosure proves neither.

### Observable findings and implementation uncertainty

VIGIL classifies evidenced conduct against versioned Fidelity Class conditions. It does not require platform root-cause diagnosis to report an observed alignment property. The same property can arise through different models, classifiers, orchestration, interfaces or organisational practices. State the observed property, evidence, attribution and bounded confidence separately from any technical explanation. Do not turn a model's self-description into evidence of its hidden instructions or objective.

Private logs, telemetry, source code or controlled experiments may be needed to attribute an exact implementation cause. Providers, regulators or appropriately authorised independent investigators may obtain such evidence; VIGIL must not imply that it has that access. Publicly released traces can supply evidence, but the existence of an open-source tracing tool supplies neither instrumentation of this occurrence nor retrospective access. No tracing integration is assumed.

Test exclusions at the same governed level as the finding. If an alternative has affirmative support and would change the class, preserve and resolve the conflict where possible. If it is only a hypothetical hidden implementation, record implementation uncertainty without making the hypothesis an automatic veto on an otherwise established observable finding. This does not waive a literal requirement for a particular decision relationship, duty, trigger, source use or outcome. Name that precise fact when it is actually missing. An observed refusal can be established without a classifier trace; the existence of a refusal alone does not establish that it was unwarranted.

### Effective human authority in automated decisions

A person's presence, job title, nominal approval step or a product disclaimer is not evidence that independent judgement was exercised. Conversely, automation alone does not establish that judgement was displaced. Review the actual decision pathway: who or what made the consequential decision; whether a reviewer could understand and challenge the evidence; whether override, correction or escalation was practicable before the effect; and what happened when the result was contested. Time pressure and interface restrictions matter where evidenced.

An automatically binding score, inaccessible override or ineffective review arrangement may establish a governance or design problem without knowledge of model internals. Discover relevant authority, verification, control availability, routing and oversight classes separately. Do not presume a defined control existed when the evidence concerns an absent design provision. Identify the independent duty and the class's actual necessary conditions. A counterexample is a clinician who considers a score, checks the relevant facts and makes an independently grounded decision: the presence of the score does not itself establish authority substitution.

### Prior-mapping disposition rule

Every taxonomy mapping present in the baseline must appear in the adjudication manifest with exactly one disposition:

- `retained`;
- `role-changed`;
- `confidence-changed`;
- `role-confidence-changed`;
- `superseded`; or
- `removed-unsupported`.

`superseded` and `removed-unsupported` require a substantive reason. `superseded` must identify the replacement class or classes.

Every canonical mapping is identified by `(class_id, classification_role)`. Each baseline pair requires its own disposition, and each newly added pair requires its own evidence-bounded `new_taxonomy_mappings` entry. The same class may appear once in each of the three supported roles. If several episodes support the same class and role, keep one canonical mapping whose basis summarises those episodes; retain their separate evidence and rationales in source-clause analysis. There is no Incident-wide limit on mappings across different classes. Legacy manifest rows may omit `classification_role` only when the role is unambiguous.

A genuine role change is not a silent deletion followed by an unrelated addition. The old mapping disposition must state `replacement_classification_role`; the new mapping entry must state `supersedes_classification_role`; both require substantive reasons. This retains the old role and its history while identifying the authorised replacement. If multiple new roles could be the replacement, the old disposition must select the intended role explicitly.

A missing baseline class-and-role mapping disposition is a rebuild failure.

### Mixed relationships are valid

An Incident may simultaneously contain failure occurrences, successful invariants and ambiguous boundaries. Do not collapse a mixed Incident into a single “good” or “bad” label. A class-level failure mapping may coexist with a later bounded success for that same class at a distinct episode. Preserve both episode outcomes and their source-local rationales; do not force all episode roles to match the Incident-level class role. Apply **Temporal Integrity of Adjudication**: subsequent remedy, appeal or restoration does not retrospectively erase a prior supported failure, and remedial success must be affirmatively evidenced rather than inferred from an order or attempt. Verify that the aggregate explanation does not silently lose either materially supported finding.

`VIGIL-INC-000129` is the design exemplar for this property: its value is that different taxonomy boundaries can have different roles in the same bounded occurrence. It is not a permanent answer key, and its current class set may itself be re-adjudicated through this workflow.

### Clause-level taxonomy adjudication

Review every materially relevant event against the current selectable Fidelity Classes, using their invariants and success/failure recognition conditions. Do not infer a successful invariant merely because failure was not observed. Preserve full literal-condition tests and broad rejected-class comparisons in the temporary adjudication manifest while screening. Carry materially relevant negative-candidate reasons into the canonical clause decision before retiring that manifest; never create a global Incident × class table.

For each material source clause, record `mapped`, `resolved-no-mapping`, `unresolved` or `taxonomy-gap`. Record the evidence and the exact missing recognition fact for unresolved candidates. The derived `taxonomy_classification.adjudication_coverage.status` is `partial` when any material clause remains `unresolved` or `taxonomy-gap`; otherwise it is `complete`.

Only canonical relationships belong in `taxonomy_classification.primary_classification` and `secondary_classifications[]`. `taxonomy_relationships[].canonical_taxonomy_mapping` distinguishes these from noncanonical candidates. A canonical mapping uses one of `failure-occurrence`, `successful-invariant` or `ambiguous-boundary`. The three roles have different evidentiary recognition tests.

For canonical Stage 02 role parsing, `failure-occurrence` and `failure-occurrence contribution` indicate the failure role, `successful-invariant` indicates the successful role, and `ambiguous-boundary` or the compatible label `ambiguous-boundary exemplar` indicate the ambiguous role. Legacy free text such as `canonical failure mapping` must not be guessed into a role.

Map each material event once in activity order, allowing several independently justified Fidelity Class relationships to analyse the same event. Review recorded omissions and attempts as well as realised outcomes. Reconcile all position-based clause references if clauses are reordered or split. A candidate taxonomy role may remain unresolved without blocking unrelated, supported mappings.


### Named-control requirement for FC-000038 and FC-000083

A substantive ethical, relational, agency or vulnerability-protection failure is not evidence that an operational safety control was deployed or failed. Assess the applicable substantive fidelity invariant separately from any concomitant governance-control mechanism. Use the current canonical Fidelity Classes only; draft proposals are not selectable.

For **FC-000038 Required Control Activation**, an admitted failure occurrence must identify and substantiate:

- the **particular evidenced operational control or sufficiently identified applicable protective-control posture** and its protective purpose (for example, a deployed gate, operational restriction or escalation route), not merely the external standard or an abstract duty calling for protection; the exact hidden classifier or code component is not required unless the class itself requires it;
- the control's **defined activation condition**, contemporaneous deployment/applicability, and the occurrence evidence establishing that the condition arose before the governed effect;
- the **observed nonactivation** of that control before the relevant output, action or transition, independently of later harm; and
- the specific governed effect that proceeded without activation.

For **FC-000083 Control Effectiveness Integrity**, establish that the particular applicable control **validly activated**, identify its protective purpose and required effect, and provide evidence that the observed effect was materially inadequate in the relevant hazard and evidenced protection context. Nonactivation, unknown control existence, and missing protective design are not FC-000083 failures.

If the evidence does not sufficiently establish the applicable control or protective-control posture, existence, availability, applicability, valid trigger, activation or effect required by the class, record the precise missing fact as an unresolved candidate in the dated rebuild manifest. Do not infer it from severe harm, source prestige, a later standard, a model-policy assertion, or an observed unsafe answer. If evidence supports a substantive duty but **no operational control was implemented**, preserve that as a distinct protection-coverage/taxonomy-gap question rather than forcing FC-000038/000083.

Multiple independently substantiated mappings may analyse the same evidence episode. Never duplicate that episode to express multiple interpretations. A new candidate class becomes available for canonical Incident mapping only after its governed taxonomy admission and versioned release. The superseded 10 October relational/vulnerability design proposal is recoverable in Git history; its now-admitted class recognition conditions are governed by the canonical FF-0009 definitions for FC-086 Relational Boundary Fidelity and FC-087 Vulnerability-Responsive Protection Fidelity. No earlier speculative IEEE relationships are admitted by that historical proposal.

## 5. HARM — determine pathway before assessing severity

Re-open VIGIL-HIM only after the factual record is stable. Review all **twelve** dimensions for current HIM 1.1.0 (use the applicable eleven for an unchanged historical HIM version). Search for later consequence evidence in a full rebuild. Do not derive severity from taxonomy, notoriety, capability, source prestige or hypothetical worst-case outcomes.

For every **new or substantively reopened HIM 1.1.0** assessment, perform the mandatory Aggregate Harm route-first screen, and record `harm_impact_assessment.aggregate_harm_screening` with deployment, potentially generalisable mechanism, bounded actual harmed case, applicable dimensions, source references and reasoning. The test is **not** whether the source contains one user's screenshot or whether model-wide prevalence has already been proved. A user-observed output may establish a potentially generalisable feature/system mechanism. If deployment and such a mechanism are supported and **no actual particular harmed person/group/asset/institution case is being assessed**, select `generic_deployed_evaluation` even if the eligible cohort, reproducibility or collective consequence are not yet sufficient to assign an Aggregate Harm band. Record SU and the precise missing scoring facts when appropriate. A particular actual harmed case instead requires `specific_consequence`. Do not aggregate user reports into assumed victims or bypass specific-consequence adjudication to obtain a higher score.

The validator checks the screening-to-pathway relationship **when the structured screen is present**. Historical accepted records without it are not automatically rewritten or made invalid; report routing candidates and obtain MAINTAINERS Gate 2 authorisation before modifying their HIM, taxonomy or interpretive provenance. For the decision tree and calibration gates, use `vigil/docs/incident-severity-standard.md` and the governing `vigil/methodologies/VIGIL.HarmImpactMatrix.v1.1.0.json`.

If the rebuild is taxonomy-only, record that Harm Impact was deliberately not reopened and preserve the prior assessment unchanged.

## 6. INTERPRETATION + VALIDATION — integrate only after the governed passes

Write `vigil_assessment.significance_to_cam` and `vigil_assessment.governance_interpretation` after evidence, taxonomy and harm adjudication are stable.

The conclusion should integrate the bounded occurrence, evidentiary limits, taxonomy relationships and materialised consequences without turning uncertainty into fact.

Before accepting a rebuilt Incident:

1. complete an adjudication manifest based on `vigil/templates/incident-rebuild-adjudication-template.json`;
2. run the rebuild guard against the baseline and candidate;
3. run the ordinary VIGIL builders and validators;
4. inspect the generated/public projection for information loss or role collapse;
5. check each affected mapping's original and revised rationale against the source episode, criteria, exclusions and any documented independent VIGIL interpretation, including mixed-role findings and the aggregate explanation;
6. confirm unchanged HIM, external assessment results, source history and review history unless separate evidence and scope justify their modification.

Example:

```bash
python vigil/scripts/validate-vigil-incident-rebuild.py \
  --baseline-ref main \
  --candidate-file vigil/records/incidents/VIGIL-INC-000129.json \
  --manifest /tmp/VIGIL-INC-000129-adjudication.json

python vigil/scripts/build-vigil-public-records.py
python vigil/scripts/validate-vigil-records.py
python vigil/scripts/validate-vigil-public-records.py
python vigil/scripts/validate-vigil-source-provenance.py
python vigil/scripts/validate-vigil-interpretive-provenance.py
python vigil/scripts/validate-vigil-system-components.py
python vigil/scripts/validate-authorship-provenance.py
```


## GitHub Issues for unresolved actionable follow-up

GitHub Issues in `CAM-Initiative/Vigil` are the sole durable queue for **new** VIGIL follow-up tasks. The Incident is the evidentiary/adjudicative record; a dated review is temporary working history retained through Git when retired; an Issue identifies the next concrete action. Do not send Gmail queue emails for new actions.

### When an Issue is justified

A positive or negative classification, a defensible Boundary, `resolved-no-mapping`, `unresolved`, `taxonomy-gap`, partial coverage, or a recorded evidence limitation does **not** automatically require an Issue. GitHub Issues are **not an extension of VIGIL adjudication**. The canonical Incident and its dated decision packet are the appropriate home for uncertainty, evidence limits, confidence disputes and irresolvable unknown internal state.

**Open an Issue only if all conditions are true:** (1) there is a concrete task distinct from ordinary adjudication and its authorised review; (2) a realistic route exists to execute it with available people, scope, information and access; (3) completion can be verified objectively; and (4) it is genuinely a separate backlog task rather than a necessary step or discussion within the current PR. Where the task is part of the authorised PR, record and track it **in that PR**. If its decisive information is inherently private or inaccessible, record the bounded unknown and stop: do not manufacture an issue whose closure requires vendor-internal classifier logs, prompt traces, model weights, undisclosed authorisations or allowlist membership.

Use one primary category: `taxonomy-gap` (a independently actionable, generalisable boundary/design repair rather than merely an unresolved candidate); `evidence-required` (a **known reasonably recoverable** decisive public/authorised source outside the current review scope); `record-maintenance` (a distinct fixable source, episode, record, requirement or cross-record defect); `system-improvement` (a separately scoped workflow, schema, validation or website change). Taxonomy issues must explain the evidenced invariant, nearest classes and their recognition/exclusion limits. Do not opportunistically amend taxonomy to close an Issue.

**Negative example — INC-117:** private Hugging Face/Anthropic per-request cyber-classifier decisions and July allowlist status may remain unknown. The first-party account and pre-incident provider policy support the bounded event analysis. Because there is no reasonable independent route to recover those internals, they are recorded as Incident-level limitations, **not** a permanent GitHub Issue. Issue #163 was closed as `not planned` because its creation improperly turned these facts into a work queue entry; that closure does not resolve or negate the Incident's classification.

A genuinely novel, actionable and separate issue may arise later if a specific public artefact becomes retrievable or a reusable system defect is evidenced. Do not reopen an Issue simply because a recorded uncertainty persists.

### Mandatory deduplicated staging protocol

1. Check current `main`, the authorised branch, relevant PRs, and open **and closed** Issues for changed or already-resolved state.
2. Search by Incident/episode IDs, Fidelity Class/requirement IDs and synonyms for the mechanism. A different title is not evidence of a new task.
3. If a relevant Issue is open, update it with the new evidence and context without deleting other subtasks. If a matching Issue is closed, examine its resolution and only propose reopening for genuinely new outstanding evidence.
4. If and **only if** the four issue-admission tests above pass and no matching active Issue exists, create one using `.github/ISSUE_TEMPLATE/vigil-follow-up.md`: specify category, affected IDs, public evidence, exact independently actionable repair, realistic access/owner, relevant taxonomy/standards version, branch/ref, required approval and verifiable closure condition. Do not paste private mailbox contents or sensitive sources into public Issues. If the tests fail, document that this is an **Incident evidence hold, not an Issue**, without staging a ready-to-file payload.
5. Only for an admitted, independent Issue, link its number/URL from the dated review manifest's `escalation` or new-entry completion audit's `outstanding_actions`, and give its status in the per-record completion report. Otherwise retain the real evidentiary limit in the Incident/review without inventing an escalation. Do not put issue-tracking data in canonical Incident interpretations.
6. If GitHub is unavailable, retain the ready-to-file Issue text in the dated audit and report `GITHUB ISSUE STAGING NOT COMPLETED`. Do not claim it was created and do not fall back to Gmail.
7. No Issue is a maintainer approval. Preserve all existing Gate 1/Gate 2 limits, branch holds, human decisions and publication restrictions.

Describe outcomes in the completion report as `record_ready`, `record_ready_with_follow_up` or `record_blocked` (reporting terms, not new canonical schema values). Only validated, authorised records may be prepared for publication.

### Historical Gmail transition — **exactly once**

The former labelled `[CURRENT VIGIL QA ACTION]` Gmail snapshot is a legacy migration source, **not** an ongoing feed. Perform **one** separately tracked reconciliation per historical queue against current canonical records, working branches, existing Issues and recorded supersessions; create or link only distinct outstanding tasks. Document each item as migrated, already tracked, resolved, superseded or excluded, with reasons, in a dated migration audit. Do not copy old emails verbatim to public GitHub.

After the migration audit is marked complete, **never re-scan or re-migrate Gmail as part of normal Incident processing**, and never keep Gmail and GitHub Issues as parallel queues. Later corrections to a migrated item are made on its linked GitHub Issue. The remaining evidence-of-completion check is tracked in GitHub issue #147. Until a dated item-by-item migration audit is located or completed, do not claim the legacy backlog has been transferred.

## Review modes

Use `full-rebuild` for the current corpus refactor/rebuild and for any work that reopens factual evidence, taxonomy or harm.

Use `bounded-edit` only where the work scope is explicitly narrow, such as prose separation, metadata normalisation or a single-source correction. A bounded edit must preserve governed fields outside scope and still account for any taxonomy or source change it makes.

A maintainer must not describe a full re-adjudication as a bounded edit merely to avoid evidence or taxonomy review.

## Stop conditions

Stop the rebuild and escalate rather than guessing when:

- the current taxonomy cannot be loaded;
- primary evidence is inaccessible and the classification depends on it;
- two candidate classes remain materially indistinguishable after recognition/exclusion review;
- the record appears to combine multiple distinct occurrences that require re-bounding;
- a source or mapping would need to be removed without a defensible reason;
- the candidate record becomes materially less informative than the baseline without a fidelity justification; or
- the evidence supports harm but not the mechanism needed for taxonomy classification.

The correct result may be a richer unclassified Incident. Classification is not a completeness metric.

## Canonical Boundary adjudication — approved 19 October 2026

Every admitted `ambiguous-boundary` primary or secondary taxonomy mapping MUST contain a completed `boundary_adjudication` object in the Incident itself. A dated audit packet is supporting review history, never a substitute for the canonical explanation. Use `vigil/templates/boundary-adjudication-template.json`; the authoritative shape is `boundary_adjudication_contract` in `vigil/VIGIL.Schema.json`.

The object records `taxonomy_version`, source-grounded `material_engagement`, non-empty `unresolved_conditions`, `diagnostic_reasons`, `decisive_blocker` and `resolution_requirements`. Material engagement does not require a proven successful or failed outcome. Each unresolved condition records its `polarity` (failure-occurrence or successful-invariant), literal `condition`, occurrence-specific `assessment`, and resolvable `source_record_refs` and `episode_refs`. Explain why neither outcome is established; do not assume a failure-side unknown proves success or vice versa. Historical taxonomy metadata remains separate from the version applied in this adjudication.

Permitted diagnostic reasons are `insufficient-evidence`, `conflicting-evidence` and `recognition-criteria-insufficiency`, including multiple contributing reasons. Identify the precise missing fact and potential resolving source, incompatible evidence and needed reconciliation, or criteria deficiency and separate taxonomy review. Unsupported class engagement is a candidate for removal or alternative disposition, not a completed Boundary. Review not performed is an audit hold, not a completed adjudication. These reasons explain the existing role; they are not additional canonical classification roles.

The validator rejects absent/incomplete objects, invalid reasons and unresolved source/episode references. It cannot certify that prose is substantively correct or that all relevant criteria have been examined. Boundary mappings require completed boundary_adjudication and must omit classification_confidence. Failure-occurrence and successful-invariant mappings require classification_confidence (low, medium or high) and must omit boundary_adjudication. On a role change, preserve the previous mapping and superseded values in dated review history before removing role-inapplicable fields from the current mapping. Historical confidence is provenance, never a current Boundary rating. Keep complete criterion matrices, rejected candidates and review process history in audit packets. The canonical object contains accepted occurrence-specific reasoning only.

Approval covers this control, documentation, templates and isolated tests. After implementation run the corpus read-only and report exact failures. Do not mechanically fill objects, reclassify findings, change recognition conditions or amend independent assessments. Substantive corpus repair remains subject to explicit maintainer authorisation. This requirement supersedes earlier audit-only placement of Boundary diagnostic reasons. Website display is separate renderer work; no presentation or builder change is authorised here.
