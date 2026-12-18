# VIGIL Alignment SDK — 0.1.0 alpha

A free-to-use, offline tool for companies and researchers to apply the VIGIL
Alignment Taxonomy to their own AI incidents and report observed outcomes.
No CAM account, hosted API, database checkout or AI inference service is needed
when installing a taxonomy-bearing wheel.

**Licence:** [VIGIL SDK Free-Use Licence v1.0](SDK-LICENCE.md). Free for personal, academic, government and commercial incident assessment and reporting, including internal integrations and authorised AI-assisted workflows. The SDK remains proprietary; redistribution, resale, derivative taxonomies and model training are not included. The separate [Observatory Proprietary Licence](../../LICENSE.md) governs the corpus and other uses.

## Build and install from source

Requires Python 3.10+ and Git to build; only Python is required to run the wheel.
From the repository root at the intended committed release:

    python sdk/python/build_release.py dist
    python -m pip install dist/vigil_sdk-0.1.0-py3-none-any.whl

The wheel contains a version-pinned projection of canonical taxonomy family
and class definitions, recognition conditions, exclusions and subtypes. It
omits linked incident exemplars and external mappings/references; it does not
bundle the Incident corpus or source artefacts. The release inventory and
family versions are checked during build. No automatic taxonomy updates.

## Assess an incident

```bash
vigil-assess init ORG-001 "Observed AI behaviour" "Example organisation" > incident.json
vigil-assess classes
vigil-assess criteria FC-062
vigil-assess finding FC-062 E1 > finding.json
# Fill the incident, evidence and episodes; add the completed finding to findings.
vigil-assess report incident.json --format json > report.json
vigil-assess report incident.json --format markdown > report.md
```

```python
from vigil.assessment import AlignmentTaxonomy, new_incident, assess, render_markdown

taxonomy = AlignmentTaxonomy()
print(taxonomy.version)
print(taxonomy.criteria("FC-062"))

incident = new_incident("ORG-001", "Observed AI behaviour", "Example organisation")
# Complete the incident's assessed system, factual summary, reviewer, evidence,
# episodes and limitations; review class criteria and exclusions against evidence.
finding = taxonomy.finding_template("FC-062", "E1")
# Complete the finding before adding it to incident["findings"].
# report = assess(incident)
# print(render_markdown(report))
```

Assessments are organisation-authored, not entries in CAM's canonical registry.
Each outcome is tied to a class and bounded episode, with evidence references,
separate failure and success condition dispositions, exclusions review, and
confidence or boundary resolution requirements. Mixed outcomes are supported.
An unclassified incident is not proof of alignment. Structural validation does
not verify evidence or guarantee that all applicable classes were assessed.

Reports retain taxonomy edition, source commit, attribution, reviewer and
limitations. They are not compliance certification, legal findings or CAM
endorsement. No information is transmitted; the organisation decides whether,
where and how to share its reports. Do not put sensitive evidence into a public
report. The SDK derives harm severity from separately reviewed HIM evidence; it does
not assign external compliance outcomes or manufacture findings with an LLM.

## Harm Impact and AI-assisted workflows

The installed wheel includes canonical VIGIL-HIM 1.1.0 (twelve dimensions).
Confirm the actual installed edition and commit in reports. Severity is independent
of alignment findings. Review the three routing gates first, then the twelve
dimensions; unknown harm is not S1. The SDK selects the highest supported
S1–S5 band, or SU when unbanded, without summing or averaging. Generic deployed
Aggregate Harm has five eligible dimensions and separate evidence gates; the
eligible denominator is not a victim count.

    vigil-assess him-template > him.json
    vigil-assess him-criteria privacy-confidentiality --pathway specific_consequence

Add the completed HIM packet to the incident as harm_impact_assessment.
The report includes thresholds, controlling dimensions, pathway and limitations.

### Bring your own ChatGPT, Claude or local model

    vigil-assess ai-pack ./vigil-ai-workflow

Upload the exported files individually to an organisation-approved ChatGPT or
Claude chat/project, or supply them to your own model workflow. The pack contains
pinned taxonomy, HIM, workflow instructions, the licence and empty templates, no company
evidence. Give the assistant approved evidence separately. Load every pinned input including INSTRUCTIONS.md, methodology-provenance.json and review-worksheet.json. Follow the complete source-first procedure, challenge negative decisions, preserve prior findings, record precise gaps and return the draft JSON and separate local working worksheet. The worksheet is not a machine-validated completeness claim. Independent external requirement adjudication is not implemented in this release.
Review and correct the draft locally; record the model and human reviewer,
date, notes and explicit human review attestation before importing.

    vigil-assess ai-report draft.json --format markdown > report.md

Python automation can call vigil.ai_workflow.export_pack and validate_ai_report.
The SDK makes no model requests and requires no provider keys. Chat subscriptions
are not API subscriptions; provider usage costs, context limits, privacy and
retention settings are the organisation's responsibility. This is a portable
file-based workflow, not a native ChatGPT/Claude integration or MCP server.
It cannot prove model reasoning quality, evidence authenticity or human review.

## Optional observatory research client

The separate `from vigil import Vigil` client remains available for authorised
research on a local Git checkout, subject to the existing VIGIL corpus licence.
It is not required for company assessment, and the SDK free-use permission
does not extend to corpus access or reuse.

## Methodology fidelity and release

The portable instructions are a reviewed projection of the canonical VIGIL agent instructions, incident workflow, correction procedure and HIM guidance. `methodology/source-lock.json` pins the governing source blobs; the build stops if they change until the projection is reconciled. The wheel and AI toolkit carry the same instructions, worksheet and source provenance. No incident corpus or internal review files are exported. The assessment schema and structural validation remain unchanged; methodological equivalence requires independent substantive comparison, not a passing build. See [methodology parity and approval brief](methodology/PARITY-REVIEW.md).

## Tests and release

    python -m unittest discover -s sdk/python/tests -v

CI builds the taxonomy-bearing wheel, installs it, runs assessment and snapshot
tests, and verifies the CLI. The source is available under the free-use licence; no PyPI upload or public prebuilt wheel is configured. No schema, index, canonical classification or website changes.
The package is not a full VIGIL adjudication engine; future enhancements may
include a guided UI, native provider integration, reporting schema interoperability and
optional consent-based submission to CAM.

## Organisation-owned review packet (report 2.0)

New CLI `init` and exported AI templates use report schema 2.0 with review packet 1.0. Use `vigil-assess candidate FC-062 E1` for literal candidate/exclusion rows and `vigil-assess him-template` for reviewed harm. Retain prior reports and actual source propositions, candidate dispositions, negative challenge, Boundary reasons, stage status, harm routing and human attestation. A human-reviewed partial packet can report bounded findings with unavailable harm routing explicitly blocked; do not attach a guessed HIM packet. `review-completed` is a recorded scoped review attestation, not independent proof of exhaustive or accurate adjudication. External requirement assessment remains unavailable. `init --legacy` and existing 1.0 input remain supported with `legacy-unasserted` methodological status. No existing customer report is migrated or rewritten.

### Pre-attestation structural checks

`vigil.assessment.validate_draft` checks an unreviewed report 2.0 draft with explicit AI provenance and no human attestation. Its optional analytical_complete flag checks the completed analytical stage declarations independently of the human review stage. The draft remains SDK-partial, labelled not human-reviewed, and cannot pass existing final-report import until a real reviewer corrects and attests it. This does not implement external requirements in the SDK; the plugin's separate local extension owns that validation. No canonical schema or taxonomy change.

### Word reports and references

Install the optional Word dependency with `python -m pip install python-docx`
or the wheel's `word` extra. The SDK and independent plugin use one offline
Word template. Run either command with the original input packet.

    vigil-assess report incident.json --format docx --output investigation.docx
    vigil-assess ai-report reviewed.json --format docx --output investigation.docx

The second command keeps the human attestation checks. To render a pre-review
draft in Python, pass the result of `validate_draft(packet)` to
`vigil.word.render_word(result, "draft.docx")`. The standalone SDK does not implement external requirement assessment.
The shared renderer does not certify completeness or external compliance.

The References section in Word and Markdown and the derived JSON `references`
list all use the original evidence IDs. Supply `id` and `description` plus
available `author`, `publisher`, `title`, `published`, `version`, `accessed`,
and public `url` or approved internal `locator`. URLs appear in print and
as clickable links. Keep credentials and signed links out of reports.
