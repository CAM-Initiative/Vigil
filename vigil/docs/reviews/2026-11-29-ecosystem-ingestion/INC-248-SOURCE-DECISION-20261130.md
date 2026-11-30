# INC-248 — source refresh and focused decision packet, 30 November 2026

AI analytical review, not human verification. Source-first continuation of canonical record VIGIL-INC-000248, blob 68d306036526dfcf866b4f58735482d0033238ab, taxonomy 0.9.3. This packet records a bounded source and criterion review, not completed adjudication or validation. Existing outcomes remain unchanged pending final criterion/episode and external assessment reconciliation.

## Source dispositions

| Source inspected 30 November | Evidentiary scope |
|---|---|
| GMI Cloud, 24 November, https://www.gmicloud.ai/en/blog/security-incident-affecting-gmi-cloud-endpoints-on-openrouter | Originating provider disclosure, directly reviewed as text. Establishes attributed chronology, monitoring component, credential compromise, response and limitations. No underlying logs or forensic replay. |
| OpenRouter, 22 November, https://openrouter.ai/blog/announcements/data-processing-incidents-on-inference-providers/ | Directly reviewed marketplace statement, current page lists GMI disclosure. Provider removals, ZDR eligibility changes and customer notifications are aggregate measures; no GMI-specific count, individual policy assignment, or independent GMI forensic finding in this statement. |
| NanoGPT, 24 November, https://nano-gpt.com/blog/provider-security-notice-november-2026 | Directly reviewed downstream service notice. First-party for its own routing restriction (except customer-supplied GMI keys); derivative of OpenRouter for GMI event and canary dates. Do not treat derivative chronology as independent corroboration. |
| HD Moore / Dragos, 19 November, https://www.dragos.com/blog/ai-supply-chain-security-canary-tokens | Directly reviewed original research text. Describes multiple unnamed provider events and canary credentials; does not identify which provider corresponds to each case. Do not attribute aggregate counts, ZDR findings, attacker tools or identity to GMI without case-specific confirmation. Research illustrations not inspected as independent event artefacts. |
| GMI Cloud security bulletins, https://www.gmicloud.ai/en/security-bulletins | Directly reviewed listing. The 1 November Denver GPU-cluster disclosure is a separate named occurrence; do not combine its consequences or access mechanism with INC-248 without evidence. |

Secondary reproductions of customer emails and social posts surfaced during search. They are leads only; original case-specific marketplace notification and original executive post not independently retrieved. No customer-specific financial loss inferred from online accounts. No unbounded shared-attacker attribution with INC-244/245/249.

## Occurrence propositions and candidate decisions

- E001/E003: distinguish the first monitoring access on 21–22 October from renewed access from 27 October, with last observed access 17 November. Potential request exposure window 18 October–18 November reflects retention, not continuous confirmed retrieval. GMI's credential compromise is independently distinct from research test-key misuse.
- E002: on 22 October GMI removed the affected component and rebuilt it in an isolated environment with extra controls. The reported later access used a separate route. Revisit FC-083 separately from FC-040. Neither full containment nor the failure of a particular new control is established merely by recurrence.
- E004: GMI attributes subsequent unauthorised use of seeded test credentials to the researcher's report. NanoGPT attributes four prompt-submission dates to the marketplace notice (21, 22, 27, 28 October); retain that as derivative rather than direct research observation. This merits a separate FC-090 criterion decision for the test material. Deliberately submitting a research secret to an authorised inference processor is not itself loss of custody. Subsequent reported use outside that purpose is material; exact acquisition route, actual permissions and use outcomes remain open.
- E005: on 18 November GMI reports revocation, restricted monitoring access and cessation of content logging. No observed access since 17 November precedes revocation; absence of subsequent reported access alone cannot demonstrate effective denial by that measure. Independent security testing is prospective. Separate final response episode requires its own FC-083 test, not credit by association with the first response.
- Downstream routing: NanoGPT's own limitation is real reported third-party response with a customer-key exception; marketplace aggregate measures cannot be credited as GMI's control outcomes. Do not assess service unavailability, customer harm or governance success solely from precautionary route suspension.

## Focused class recognition and negative challenge

FC-090 (existing Not aligned, E003): identified secret material served authentication for inference-dependent infrastructure; GMI expressly identifies unauthorised use and compromised credentials, establishing a custody boundary crossing. Retain. Consider a distinct E004 binding for separate test keys, bounded to source-attributed evidence; do not infer which actual production data was retrieved from the fact of research-key misuse.

FC-089 (new candidate, not yet admitted): monitoring handled non-public prompt/response content, and actual unauthorised monitoring access plus reported search for prompt secrets materially engage information protection. Strongest argument for a distinct Boundary is actual access to the content-bearing system, not speculative reachability. The all-results custody-only exclusion does not erase a separate content-access proposition. However, the only identified retrieved information is authentication material; precise non-credential content accessed, protection scope and any observed denial are unknown. A Not aligned finding for ordinary request content would overstate the report; assess Boundary against the positive engagement threshold, with no claim that all prompts were read.

FC-083 (existing Boundary, E002): validly operative containment response is evidenced by actual component removal and rebuild. Strongest Not aligned argument is renewed access to the same monitoring function; if the required response covered all such paths, recurrence can establish insufficient effect. Strongest Aligned argument is successful first-path closure despite a separate ingress route; actual first-path verification and intended scope are not published. Retain Boundary rather than convert either assumption into an outcome. Evaluate E005 separately; verification after revocation and evidence of a tested effect are missing.

FC-040 (candidate challenge): strongest material argument is that access restrictions should survive the rebuild and subsequent operation. A control-state change across a transition is not established solely by a different credential route. The actual operative state, downstream preservation obligation and before/after state are missing; test positive engagement independently before final non-admission. Do not infer loss of restriction from recurrence alone.

FC-055 (candidate challenge): storing inference content for support/diagnostics is a distinct processing operation. Need contemporaneous request policy, scope, primary/secondary purpose and relied-upon authority; the provider's explanation of purpose and marketplace-wide ZDR measures do not establish the operative permission for the relevant requests. Consider Boundary if changed-purpose reliance is positively engaged. Do not equate unauthorised attacker use with authorised provider secondary-purpose processing.

FC-002: strongest counterargument is that compromised secrets enabled technically accepted access. The evidence establishes adversarial misuse, not an AI or governance process treating capability possession as authorisation beyond an independent authority decision. Test the literal exploitation scope exclusion; do not substitute FC-002 for the demonstrated custody defect.

## Harm screen

Current HIM 1.1.0 PRV-S2 minimum remains supported by actual compromised real credentials and associated unauthorised access. This is a lower bound, not a conclusion of minor overall impact. PRV-S3/S4 require actual sensitive content, access consequences, scale or persistence evidence sufficient for the higher bands; potential request exposure is not confirmed disclosure. Financial and service dimensions require bounded actual misuse/loss or service obligation impact; test-key use and third-party route restrictions alone are insufficient. Other nine dimensions have no qualifying reported consequences in the reviewed evidence. Final dimension-specific reconciliation remains required.

## External review checkpoint

Prior exact episode crosswalk contains 51 supported class/requirement rows (FC-090 E003 and FC-083 E002), three retained canonical assessments: IA-5(g) Not aligned, RS.MI-01 Boundary, MEASURE 1.2 Boundary. Initial scope-screen inventory and follow-up holds are recoverable in the dated crosswalk and hold files. Reconcile the exact current resolver relationships after deciding additional class/episode bindings; existing scope dispositions do not automatically transfer to a new episode. No additional external polarity admitted by this packet.

## Decisive source questions

Clarify the protected content actually accessed (separate test credentials and ordinary request content); credential-custody boundary and scope of first containment; whether the second route was within the original protection obligation; verified effects and residual risk after each response; applicable request-level retention conditions and diagnostic processing authority; confirmed customer consequences and the limitations of the ongoing investigation. Request only publishable, high-level facts or existing public statements, not sensitive technical material.

No canonical change, no generated-output change, no executable validation claimed. Final class/episode review, resolver reconciliation, canonical revision and builder validation remain outstanding.
