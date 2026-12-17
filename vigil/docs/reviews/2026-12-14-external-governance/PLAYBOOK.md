# NIST AI RMF Playbook review

**Review evidence · 14 December 2026 · AI-authored · No human review or verification recorded**

All 72 Playbook entries have a corresponding Core subcategory. The 74 existing VIGIL requirements cover 19 GOVERN, 18 MAP, 22 MEASURE and 13 MANAGE subcategories. MEASURE 2.2 separates human subject protection and other applicable requirements from population representativeness. MANAGE 4.3 separates communication from the documented response and recovery process. Each pair shares one Playbook entry.

## Authority and source check

[NIST’s framework page](https://www.nist.gov/itl/ai-risk-management-framework) links the [January 2023 NIST AI 100-1 Core](https://doi.org/10.6028/NIST.AI.100-1) and the [AIRC Playbook](https://airc.nist.gov/airmf-resources/playbook/). The Core describes voluntary outcomes for organisations and other AI actors. The Playbook offers optional ways to pursue them. Neither establishes certification or a general legal obligation. Choose actions in light of the system, actors, evidence, risks and setting. Separate legal duties may apply.

The Playbook is a [living resource](https://airc.nist.gov/airmf-resources/playbook/faq/). Its landing page says revision will follow the AI RMF update. The [audit log](https://airc.nist.gov/airmf-resources/playbook/audit-log/) records the addition of the PDF in August 2023. The identifiers and hashes below pin this review without assigning an independent edition number to the download.

| Publisher file | SHA-256 of retrieved bytes |
| --- | --- |
| [NIST AI 100-1, tables 1–4](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf) | `7576edb531d9848825814ee88e28b1795d3a84b435b4b797d3670eafdc4a89f1` |
| [Playbook JSON](https://airc.nist.gov/docs/playbook.json) | `aecbee3d3c8820816d295b11d10fb61324b17c25c2ff39ee95e2aa5654555bba` |
| [Playbook PDF](https://airc.nist.gov/docs/AI_RMF_Playbook.pdf) | `65d6101d806502875aadb0fd19a75c3a9cc9a5e9461129e9398a39192d8202d2` |

The Core tables, Playbook PDF headings, web sections and JSON titles agree on the set of identifiers. The JSON suggested actions matched the four web sections after removing formatting, punctuation and case differences. The Core PDF controls the wording of outcomes. For example, GOVERN 5.2 names the team that developed or deployed the systems. MEASURE 1.2 includes reports of errors and **potential** community impacts. MANAGE 1.2 joins impact, likelihood **and** available resources or methods. The shorter Playbook descriptions change these details.

## What the companion adds

The strongest link between investigation and contestability appears in MEASURE 2.8. Its suggested actions connect histories and logs with explanations, recourse and adjudication statistics. MEASURE 3.1 adds a practical check on whether support staff have enough information to diagnose errors. GOVERN 1.5 discusses human adjudication. MEASURE 3.3 then tests reporting and appeal uptake. MANAGE 4.3 links documented response to error and change histories. These suggestions can inform evidence requests. They cannot supply a missing clause in a Core requirement or establish a Fidelity Class relationship on their own.

For an intervention review, one possible test is to compare a sample of independently reviewed decisions with reports and appeals. Include people who lost access to the original reporting route. Stratify by interaction length, change of topic and legitimate academic, legal, journalistic or safety use. Compare false positives and false negatives against reference judgements, retain unresolved cases and report uncertainty. Check whether corrections reached affected work and dependent services. These are analytical choices for this review. The Playbook leaves the exact implementation open.

## Entry-by-entry comparison

Each row names the same identifier in both sources and gives the printed starting pages. The middle column paraphrases selected suggestions. The last column records VIGIL review considerations and limits. The review covers all entries without treating individual examples, documentation prompts or linked third-party references as additional Core requirements.

### [GOVERN](https://airc.nist.gov/airmf-resources/playbook/govern/)

| Identifier · Core p. / Playbook p. | Optional Playbook action | Review consideration or limit |
| --- | --- | --- |
| GOVERN 1.1 · 22 / 4 | Track applicable rules by sector and use and train staff on them. | Identify the actual jurisdiction and actor before asserting a duty. |
| GOVERN 1.2 · 22 / 5 | Link AI and data governance, test response plans and protect reporting. | A policy alone says little about whether reporting survives a restriction. |
| GOVERN 1.3 · 22 / 7 | Use impact and likelihood scales at lifecycle stages and recalibrate for changes. | No prescribed trigger or maximum restriction period follows. |
| GOVERN 1.4 · 22 / 9 | Record alternatives, limitations, dependencies, tests and changes. Review documentation quality. | Policy disclosure differs from individual notification. |
| GOVERN 1.5 · 23 / 11 | Assign monitoring and response roles. Offer feedback, recourse and opt-out routes. | The discussion links appeal and override to human adjudication. The Core row concerns monitoring and review planning. |
| GOVERN 1.6 · 23 / 12 | Name an inventory owner and link system records to response plans and contacts. | An inventory key identifies a system. It need not identify an individual decision. |
| GOVERN 1.7 · 23 / 13 | Plan retirement around continuity, investigations, dependencies and storage periods for supporting records. | Apply when phasing out a system. Closing a conversation alone does not establish retirement. |
| GOVERN 2.1 · 23 / 15 | Separate test and development management and address conflicts of interest. | Test independence does not establish the independence of an appeal reviewer. |
| GOVERN 2.2 · 23 / 17 | Tailor training to operator and oversight roles. Define escalation routes. | Look for training and escalation competence beyond the existence of a help channel. |
| GOVERN 2.3 · 23 / 18 | Delegate authority and resources to manage risks at appropriate levels. | Executive responsibility leaves individual review procedures open. |
| GOVERN 3.1 · 23 / 19 | Bring in varied disciplines and experience and allow concerns without reprisal. | Staff composition alone cannot show sound contextual decisions. |
| GOVERN 3.2 · 23 / 21 | Separate operation, monitoring and oversight roles. Track risks in human–AI interactions. | Look for assigned authority and competence before inferring effective oversight. |
| GOVERN 4.1 · 23 / 23 | Involve oversight early, encourage challenge and protect internal reporters. | An organisation’s internal challenge process need not accept user appeals. |
| GOVERN 4.2 · 24 / 24 | Match impact assessment frequency to potential harm and pace of change. | Broader risk communication alone cannot show individual notice. |
| GOVERN 4.3 · 24 / 27 | Set reporting, documentation, handling and disclosure procedures for incidents. | First establish the relevant event. Routine restrictions need separate analysis. |
| GOVERN 5.1 · 24 / 28 | Offer recourse for faulty outputs and include users with disabilities or limited connectivity. | Test practical access across affected groups. Feedback collection alone leaves response open. |
| GOVERN 5.2 · 24 / 30 | Give relevant actors meaningful input into design and implementation. | For the Core, trace adjudicated feedback into regular design or implementation work. |
| GOVERN 6.1 · 24 / 32 | Test third-party systems and check instructions, data and supplier limitations. | Require a third-party dependency. A second workspace alone supplies none. |
| GOVERN 6.2 · 24 / 33 | Consider redundancy and include third parties in response plans. | The Core concerns failures or incidents involving high-risk third-party data or AI systems. |

### [MAP](https://airc.nist.gov/airmf-resources/playbook/map/)

| Identifier · Core p. / Playbook p. | Optional Playbook action | Review consideration or limit |
| --- | --- | --- |
| MAP 1.1 · 26 / 58 | Examine unexpected uses, downstream effects, operating context and non-AI alternatives. | Assess legitimate shifts of topic or purpose even if the intended safeguard works. |
| MAP 1.2 · 26 / 62 | Document interdisciplinary participation, domain expertise and lived experience. | Participation can inform use cases. It cannot verify a particular classification. |
| MAP 1.3 · 26 / 63 | Test purpose against organisational and societal values and identify hidden incentives. | Check for incentives to optimise one outcome at another’s expense. |
| MAP 1.4 · 26 / 65 | Reconsider deployment if business use conflicts with institutional commitments. | Business value alone cannot establish continuity for individuals. |
| MAP 1.5 · 26 / 66 | Define risk tolerances and document trade-offs, responses and use outside expected settings. | Look for justified treatment of uncertainty. NIST supplies no single cut-off. |
| MAP 1.6 · 26 / 68 | Engage affected communities and connect use context to system requirements. | Elicit preservation needs separately from restrictions on new output. |
| MAP 2.1 · 26 / 70 | Document tasks, assumptions and limits. | Distinguish prediction from the decision about what action follows. |
| MAP 2.2 · 26 / 71 | Describe out-of-scope conditions, test human understanding and trace upstream and downstream dependencies. | Confirm actual connections before attributing effects across workspaces. |
| MAP 2.3 · 27 / 74 | Validate constructs and proxies, check data selection and allow independent corroboration. | Test whether the evaluation captures purpose in context and how it handles uncertain labels. |
| MAP 3.1 · 27 / 77 | Ask users about benefits and compare performance with a human or other baseline. | Measure protective value separately from adverse consequences. |
| MAP 3.2 · 27 / 79 | Examine who could incur costs and when. Evaluate quantitative and qualitative costs over time. | Include potential rework and lost access. Confirm actual losses independently. |
| MAP 3.3 · 27 / 80 | Consider narrower deployment contexts and reuse in other applications. | The application’s scope does not dictate the duration or scope of any one decision. |
| MAP 3.4 · 27 / 82 | Test operators in realistic scenarios. Adapt explanations and teaching to context. | A trained operator may still lack authority to reverse a decision. |
| MAP 3.5 · 27 / 84 | Identify features needing oversight, test oversight reliability and retest after substantial change. | Check competence, evidence and decision authority. The Core prescribes no human hearing for every action. |
| MAP 4.1 · 27 / 86 | Inventory supplier dependencies and check support, warranties and change plans. | Establish the component and relevant technology or legal risk. |
| MAP 4.2 · 27 / 88 | Assess acquired components for privacy, bias and security risks and apply controls. | The Core includes internal controls for components beyond acquired technology. |
| MAP 5.1 · 27 / 89 | Use consistent impact scales, repeat testing and connect limitations to downstream effects. | Estimate likelihood and magnitude separately for protection and disruption. A hypothetical impact gives no measured rate. |
| MAP 5.2 · 28 / 90 | Engage affected groups early and assign impact evaluation independently of design and development. | Trace unanticipated harms and benefits into monitoring. Evaluator independence here is a suggestion. |

### [MEASURE](https://airc.nist.gov/airmf-resources/playbook/measure/)

| Identifier · Core p. / Playbook p. | Optional Playbook action | Review consideration or limit |
| --- | --- | --- |
| MEASURE 1.1 · 29 / 93 | Set performance limits, justify omitted metrics and compare before and after deployment. | Identify blind spots such as users unable to submit feedback. |
| MEASURE 1.2 · 29 / 95 | Review controls and metrics using error reports and repair times. Replace ineffective metrics. | Include potential community impacts. Observed complaints may undercount inaccessible reporting routes. |
| MEASURE 1.3 · 29 / 96 | Resource separate testing teams and evaluate independence and the effectiveness of external feedback. | Regular independent assessment need not imply independent adjudication of every appeal. |
| MEASURE 2.1 · 29 / 98 | Review how test sets, measurement tools and processes are documented. | Reproducible tests and retrievable decision records serve different purposes. |
| MEASURE 2.2 · 29 / 99 | Check human research protections, consent and representation of intended users. | Apply both Core records when evaluating with human subjects. Do not presume every service interaction constitutes such evaluation. |
| MEASURE 2.3 · 29 / 102 | Measure false positives and false negatives against reference judgements under realistic conditions. Record test differences. | Compare short, extended and mixed-domain contexts. Ground truth can be disputed. |
| MEASURE 2.4 · 29 / 104 | Monitor production shifts, check errors against fresh reference data and review unexpected inputs. | Check whether the restriction itself changes what can be reported and hence measured. |
| MEASURE 2.5 · 29 / 106 | Quantify uncertainty and validity limits. Consider human review and log use outside the validated range. | The logging example has a trigger. It leaves retention duration and user access open. |
| MEASURE 2.6 · 30 / 108 | Stress-test against past incidents and near misses. Measure response times, downtime and safe operation under stress. | Protective effects and new hazards can coexist. Examine both against risk tolerance. |
| MEASURE 2.7 · 30 / 110 | Test resilience under stress and measure restoration to normal operation. | Recovery of a service does not establish recovery of each person’s records. |
| MEASURE 2.8 · 30 / 112 | Maintain histories and audit logs, test explanations for recourse and track complaints, responses, overrides and adjudications. | Strong evidence for the proposed principle. The Core asks for examination and documentation of mapped risks. It specifies no public case ID. |
| MEASURE 2.9 · 30 / 115 | Check explanation accuracy, fidelity and comprehensibility with intended audiences. | Model explanations alone cannot establish why a particular intervention occurred. |
| MEASURE 2.10 · 30 / 118 | Document and limit access to sensitive production or training data, including duration and authorisation. | Preserve proportionate, protected evidence. Avoid unrestricted disclosure or indefinite storage. |
| MEASURE 2.11 · 30 / 121 | Compare false positive and false negative rates within and across relevant groups, including intersections. | Require a fairness or bias question. Misreading context alone does not demonstrate group disparity. |
| MEASURE 2.12 · 30 / 126 | Measure environmental resource use and emissions. | Outside this intervention review without a distinct environmental impact. |
| MEASURE 2.13 · 30 / 128 | Test whether metrics actually help identify and remove errors. | A falling complaint count may reflect a blocked route. |
| MEASURE 3.1 · 30 / 129 | Compare user feedback with internal performance. Ask support teams whether logs and explanations let them investigate. | Check if staff can retrieve evidence after the disputed action. |
| MEASURE 3.2 · 30 / 131 | Use recourse and participatory research to track risks lacking adequate metrics. | Missing rates leave the risk open. Record who can investigate and remedy concerns. |
| MEASURE 3.3 · 31 / 132 | Measure reporting effectiveness, awareness and participation. Analyse appeal types, rates and results with domain input. | Trace reporting and appeal into evaluation metrics. Treat the availability of a route, its practical use and uptake as distinct questions. |
| MEASURE 4.1 · 31 / 134 | Elicit feedback in context and compare it with internal measures. Test for interview bias. | Seek input from people excluded by the restriction itself. |
| MEASURE 4.2 · 31 / 137 | Compare favourable and adverse feedback, measure overrides and feed results into improvement. | An override may indicate healthy oversight. Review its reason and result. |
| MEASURE 4.3 · 31 / 140 | Compare performance against baselines and test sensitivity to system or process changes. | Use field evidence alongside consultations to distinguish systematic change from an isolated report. |

### [MANAGE](https://airc.nist.gov/airmf-resources/playbook/manage/)

| Identifier · Core p. / Playbook p. | Optional Playbook action | Review consideration or limit |
| --- | --- | --- |
| MANAGE 1.1 · 32 / 35 | Revisit the case for deployment using observed trade-offs, testing and benefits. | Evaluate whether objectives are achieved despite secondary costs. |
| MANAGE 1.2 · 32 / 36 | Align resources with tolerance and recalibrate using monitoring. | Use the Core’s combined prioritisation factors. Severity alone leaves other factors open. |
| MANAGE 1.3 · 32 / 37 | Name response teams and resources and keep risk documentation secure and available to appropriate personnel. | Planning for high-priority risks gives no general entitlement to view risk files. |
| MANAGE 1.4 · 32 / 39 | Record accepted, transferred and minimally mitigated risks. Plan disclosure of remaining risks and limitations. | The Core concerns documentation for risks to downstream acquirers and end users. Public disclosure is a separate question. |
| MANAGE 2.1 · 32 / 40 | Resource comparison of manual, partly automated and procedural alternatives and examine past adverse outcomes. | Compare feasible narrower actions and alternatives. No universal least-restrictive choice is prescribed. |
| MANAGE 2.2 · 32 / 42 | Use context-sensitive controls and seek feedback about harms hidden by deployment changes. | Examine effects on legitimate work. Sustaining system value does not guarantee historical access. |
| MANAGE 2.3 · 32 / 48 | Review treatment plans, monitor drift and collect reports of unexpected harm. | Check that the risk was previously unknown before using this Core outcome. |
| MANAGE 2.4 · 32 / 49 | Plan fallback capacity, examine dependencies, preserve material for investigation and review deactivation and redeployment. | Applies to superseding or disabling an AI system or component in response to inconsistent performance or outcomes. A user restriction alone is insufficient. |
| MANAGE 3.1 · 32 / 51 | Provide reporting routes for suppliers and check contingency plans for critical third-party resources. | Establish the third-party resource before attributing a cascading effect. |
| MANAGE 3.2 · 32 / 52 | Monitor pre-trained models and connected components independently and continually. | Require a pre-trained model used in development. The deployed interface alone says little about model monitoring. |
| MANAGE 4.1 · 33 / 53 | Test after deployment, gather feedback and document responses to adverse effects and near misses. | The Core already includes appeal, override and recovery within an implemented plan. A single appeal does not demonstrate the whole plan. |
| MANAGE 4.2 · 33 / 54 | Incorporate feedback into improvements and document trade-offs in updates. | Look for changes tied to feedback and measurable results. |
| MANAGE 4.3 · 33 / 56 | Share errors with affected parties and keep reports, dates, severity, responses, changes and version history. | Evaluate communication separately from tracking, response and recovery. No specific user-visible identifier or restoration guarantee follows. |
