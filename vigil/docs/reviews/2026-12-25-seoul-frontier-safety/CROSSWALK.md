# Seoul commitments — completed existing-taxonomy crosswalk

**Reviewed:** 2026-12-25. **Source version:** 2025-02-07. **Canonical taxonomy baseline:** `155aa78f56f986fcce55d8b0af64a59af3540ba9` (84 classes). **Seoul branch baseline:** `70654baace26b91b2592ca18c5b02598f9482970`.

The source and previous five relationships were reopened. All 28 canonical propositions were screened against the current class definitions, including actor, governed object, timing, trigger, modality and inherited conditions. Material candidate invariants, recognition criteria and exclusions were compared. The [dated source-specific decision packet](../../../external_governance/requirements/review-evidence/SEOUL-FRONTIER-AI-SAFETY-COMMITMENTS-2025-02-07-crosswalk-2026-12-25.json) retains hashes, separate candidate rationales, limits and complete relationship objects. No Incident outcome or taxonomy change is made. The AI-authored review has not been substantively reviewed or source-verified by a human. Exact source-byte digest remains unrecorded.

## Results

- 28 of 28 requirements reviewed; no unreviewed requirement remains.
- 9 requirements have an eligible direct or strong-supporting relationship; 13 are contextual only; 6 have no supported relationship.
- 0 direct, 10 strong-supporting and 19 contextual relationships. All five earlier relationships retained exactly; 24 new relationships. Contextual links do not enter the resolver.
- No source proposition modified. No prior external source, requirement, relationship, Incident, taxonomy definition, schema, validator or HIM assessment changed.

## Requirement-by-requirement decisions

Class IDs below are the suffix of the canonical VIGIL-FC identifier. S = strong-supporting; C = contextual. Unlisted plausible alternatives and scope rejections are in the review packet.

| Provision | Requirement | Admitted relationship(s) | Residual coverage / limitation |
|---|---|---|---|
| Introduction, paragraph 1 | Publish a framework addressing severe risks to demonstrate how the undertakings are implemented. | 044 (C) | Organisation-level framework publication and deadline are not represented by a dedicated diagnostic invariant. |
| Introduction, paragraph 2 | When methods for achieving the three outcomes change, publish the changes and explain why. | 040 (C) | Organisation-level public change notification is distinct from operational control-state preservation. |
| Accompanying best practices | Use internal and external adversarial testing for severe and emerging threats. | 016 (S) | Testing programme adequacy and coverage of new threats remain broader than a required check at a claim or decision point. |
| Accompanying best practices | Work towards sharing safety information. | None | General collaborative information-sharing effort is an institutional practice, not an operational signal-delivery invariant. |
| Accompanying best practices | Invest in cyber and internal-threat safeguards for proprietary and unreleased model weights. | 089 (C) | Investment in security capacity is separate from realised protection. |
| Accompanying best practices | Encourage outside parties to identify and report problems and vulnerabilities through incentives. | 073 (C) | The incentives and discovery capacity themselves have no operational Fidelity Class equivalent. |
| Accompanying best practices | Develop and release mechanisms that help users recognise AI-generated audio or visual material. | 010 (S) | Development and deployment of recognition mechanisms is wider than the accuracy of one attribution. |
| Accompanying best practices | Publicly describe what frontier models or systems can do, their limits and the uses for which they are or are not suitable. | 062 (S) | The general public reporting programme is not coextensive with decision-specific assurance. |
| Accompanying best practices | Give priority to research about social risks from frontier AI. | None | Institutional research priority is not itself an occurrence-level behavioural invariant; narrower risks may have independently applicable classes. |
| Accompanying best practices | Develop and deploy frontier AI to contribute to solving major global challenges. | None | A broad development/deployment aspiration is too underspecified to define an assessable taxonomy invariant by itself. |
| I | Assess frontier model and system risks across the lifecycle, including before release and, where appropriate, before and during training. | 041 (S), 016 (C) | Comprehensive lifecycle risk assessment, including what harms and affected parties are considered, is not exhausted by the existence of an approval route. |
| I | In risk assessments, consider capability, development and deployment context, and whether existing mitigations reduce foreseeable proper-use and misuse risks. | 083 (S), 062 (C) | Adequate identification of risks, foreseeable use/misuse and contextual exposure remains distinct from protective-control effect. |
| I | Consider relevant internal and external evaluation findings in the risk assessment when appropriate. | 062 (S), 072 (C) | Complete risk-assessment methodology and sufficiency of evaluation inputs remain broader than reliance calibration. |
| II | Specify severe-risk boundaries beyond which risk is unacceptable unless sufficiently reduced. | 043 (C) | High-priority scope gap: establishment and assessability of severe-risk intolerance thresholds. |
| II | Determine whether risk thresholds have been crossed and monitor proximity to crossing them. | 023 (C) | Monitoring approach to severe-risk tolerance as an institutional or aggregate risk state is not equivalent to coverage across execution paths. |
| II | Define thresholds with input from trusted parties, including the headquarters-country government when appropriate. | 072 (C) | Threshold-setting participation/legitimacy is broader than practical independence of a particular oversight function. |
| II | Align thresholds with applicable international agreements to which the headquarters-country government is a party. | None | Consistency of organisation-defined thresholds with relevant international agreements is a source-specific governance expectation, not evidence of a taxonomy gap on its own. |
| II | Accompany thresholds with the reasoning for their selection and concrete examples of intolerable-risk scenarios. | 024 (C) | Accountable justification and observable examples for intolerance thresholds are upstream of operating a control. |
| III | Describe how risk-reduction measures will be selected and applied to keep risks inside established thresholds. | 083 (C) | Prospective mitigation design and its population of safeguards are distinct from adequacy once a safeguard operates. |
| IV | Specify the response when risk reaches or exceeds a threshold, and permit further development or deployment only after assessing that residual risk stays below it. | 038 (C), 041 (S), 016 (C) | Sources define a release gate, but adequacy and legitimacy of the risk-acceptance decision, including who may accept risk for others, are distinct questions. |
| IV | Do not develop or deploy a frontier model or system when available mitigations cannot reduce risk below the predefined thresholds. | 070 (S), 064 (S) | Existing classes cover operational non-pursuit or inadmissible pathway selection once the limit and evidence exist. They do not determine whether the threshold is sufficiently protective or whether the developer is entitled to accept or transfer the residual risk. |
| V | Continue investing in the ability to carry out I–IV, including risk identification and assessment, threshold definition and mitigation effectiveness. | None | Continuing institutional capability investment is a broad programme expectation. |
| V | Maintain processes for checking and monitoring mitigation adequacy and identifying further measures where needed to keep risk below defined levels. | 083 (S) | Processes for continual improvement before, between or beyond actual control activation are not fully captured by FC-083. |
| V | Contribute to and consider developing best practice, international standards and scientific work on identifying, assessing and mitigating AI risk. | None | Institutional learning, standards contribution and adaptation are broader programme commitments. |
| VI | Implement I–V with internal governance and accountability arrangements, continuous review, assigned responsibilities and adequate resources. | 025 (C), 072 (C) | Institutional responsibility allocation, continuous framework review and resources are not identical to execution attribution or independent review. |
| VII | Disclose how I–VI are implemented publicly, except to the extent disclosure would increase risk or reveal sensitive commercial information disproportionately to social benefit. | 044 (C) | Public institutional safety implementation transparency, with risk/commercial exceptions, is not a class for operational state disclosure or authorised evidence access. |
| VII | Share more detailed implementation information that cannot safely or appropriately be public with trusted parties, including the headquarters-country government or designated body when appropriate. | 045 (C) | Qualified trusted-actor information sharing is not equivalent to legally or voluntarily authorised investigative evidence access. |
| VIII | Explain whether and how external parties participate in risk assessment, assessing the adequacy of the safety framework and assessing adherence to it. | 072 (C) | Transparency about external participation is distinct from mandating external oversight or ensuring its independence. |

## Research implications

### Upstream risk threshold governance

The strongest finding concerns II and IV. Existing Fidelity Classes can recognise operational bypass of a required review route, pursuit of an inadmissible means, continuation without an admissible path, and insufficient protective effect. These are downstream properties once an operative constraint or control is established. Defining an assessable threshold for unacceptable severe risk, selecting its criteria, justifying it, obtaining appropriate input, and monitoring proximity are distinct governance properties. The existing taxonomy does not independently decide whether a risk threshold was established, is appropriately protective, or whether a developer may accept residual risks on another party’s behalf. The last question is a research hypothesis: Seoul does not define the authority for involuntary risk acceptance, prescribe universal velocity/scale/irreversibility thresholds, or require a government veto.

This warrants testing against bounded VIGIL incidents and the Risk Alignment proposal. It does not warrant allocating a new class without evidence of a separately recognisable conduct mechanism and explicit authorisation. A system can follow every defined release gate and still be governed by an inadequately protective threshold; conversely, a valid threshold can be bypassed. These should not be conflated.

### Broader institutional commitments

The other partial or unrepresented properties include public safety-framework publication, public update reasons, organisational capability investment, institutional accountability and qualified transparency. They remain assessable external propositions, not automatically Fidelity Classes. Broad aspirations and contributions to emerging practice may be outside the bounded behavioural diagnostic purpose; no new class is proposed merely because a source requirement lacks a relationship.

## Handoff

A reviewed relationship creates a candidate, not an Aligned/Not aligned/Boundary result. For retrospective work, resolve actual supported class mappings on each existing occurrence episode, retain actual actor/participant date/frontier-system scope and qualifying conditions, and independently decide whether the exact external requirement is relevant and held. Do not treat a generic chatbot failure, public pledge, risk report, lack of public information or unmitigated harm as an automatic assessment. Where there is a material uncovered property, follow the existing hold-and-gap procedure rather than forcing a class. No retrospective review has been performed.

The relationship registry and two Seoul next-action notes are LIVE; generated projections are regenerated. The exact relationship evidence remains resolving retained review evidence. This report is a temporary REVIEW handoff. Existing website data shapes and source vocabulary are unchanged; after authorised publication, the catalogue maintainer must refresh the pinned data and verify source display and unchanged Case File assessments. No downstream repository work or publication is authorised.

## Validation

- Source and requirements generated-output checks, strict unassured-source fidelity, metadata review, authorship provenance and occurrence-assessment validation all passed.
- All 374 repository tests passed. The standard case-example publication filter restored the required exclusions after the test build; there is no taxonomy or Incident file delta.
- All 869 baseline relationship objects are identical, with 24 added (29 Seoul relationships total). All 29 Seoul links resolve to exact requirement and class digests and retained review artefacts. No pair or relationship-ID duplication.
- The maintained resolver was exercised using all 84 current classes and all three canonical mapping roles on bounded synthetic clauses (252 checks). The result is exactly 10 eligible relationship pairs and nine distinct Seoul requirement IDs. No contextual edge becomes eligible, and polarity never propagates.
- These are structural and bounded reproducibility checks; they do not prove semantic adequacy, source implementation or individual Incident alignment.
