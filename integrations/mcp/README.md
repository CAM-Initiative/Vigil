# VIGIL research and adjudication plugin — development preview

The primary capability is client-side incident investigation and adjudication using
the canonical VIGIL methodology. A user can ask for public incident discovery or
provide their own approved evidence, and the host agent runs the review and writes
drafts/checkpoints to the user's authorised storage. The separate Observatory MCP
service is read-only: it supplies bounded public Case File citation metadata and
runtime guidance. This design does not require CAM to receive private evidence or
have write permission to the user's workspace. It does not automatically publish
to or mutate CAM's corpus.

## Invoke from a fresh chat or repository

For a development test, ask: "Use CAM-Initiative/Vigil, branch
agent/vigil-chatgpt-plugin, read integrations/mcp/SKILL.md and run the complete
incident adjudication workflow on a recent public incident. Use an available
private temporary workspace unless I nominate another authorised destination.
Return the draft, audit and actual blockers without publishing to VIGIL."

With the installed plugin, a natural-language request is sufficient. With the
GitHub connector or an authorised checkout, load the same skill and follow its
repository fallback. Do not require an installed Observatory tool to run the
repository-based procedure. Preserve adequate host reasoning if already selected;
otherwise actively request supported escalation or automatic routing. A tool response is not proof the host
changed mode. If escalation or telemetry is unavailable, continue every canonical stage without a runtime gate; judge completeness on the audit and validation. If output is unusually concise relative to the required review and automatic escalation is unavailable, suggest manually increasing effort for a further pass. Use the host's own filesystem/connector tools for approved writes;
verify checkpoint and final output by read-back. No nominated destination is
required to start when temporary storage or bounded conversation state is available.

### Canonical discovery and version pinning

Resolve the selected ref to a commit and read all sources at that commit. A
deployed client defaults to current main, a branch test to the specified branch.
Use these repository-relative entry points:

- `AGENTS.md`, `vigil/AGENTS.md`, `vigil/MAINTAINERS.md`
- `vigil/docs/maintenance/INCIDENT-ADJUDICATION-WORKFLOW.md` (entire workflow, including linked relevant maintenance instructions)
- `vigil/docs/maintenance/MCP-ADJUDICATION-ACCEPTANCE.md` (integration acceptance, when present)
- `vigil/taxonomy/VIGIL.AlignmentTaxonomy.ReadingGuide.json`, `vigil/taxonomy/VIGIL.FailureTaxonomy.Index.json` (standard.version and families[].file relative to the taxonomy directory), and **every current selectable family file** under `vigil/taxonomy/families/` for actual criteria/exclusions. Do not treat the index alone as the taxonomy.
- `vigil/docs/incident-severity-standard.md`, `vigil/methodologies/README.md` (current HIM designation), and the designated versioned HIM JSON. Do not guess the version from filenames.
- `vigil/docs/maintenance/EXTERNAL-REQUIREMENT-ADJUDICATION.md`, `vigil/external_governance/README.md`, and actual resolver-eligible requirements and relationships.
- `vigil/VIGIL.Schema.json`, `vigil/templates/incident-record-template.json`, `vigil/templates/incident-rebuild-adjudication-template.json`, `vigil/templates/boundary-adjudication-template.json`, `vigil/templates/incident-completion-checklist-template.json`, applicable validator contracts and comparable Case Files.
- `vigil/VIGIL.Incidents.Index.json` and authorised case lookup for duplicate screening; use lexical variants and inspect likely matching records, not bulk corpus extraction.

Load the applicable files in full, splitting by sections/families when context is
limited; record actual versions and per-stage progress. Resolve each requirement
candidate from its actual mapped clause with
`python vigil/scripts/resolve_clause_external_requirements.py <draft.json> --clause-index <zero-based-index>`.
Read the underlying exact proposition before deciding independently. For a
repository test, use an authorised isolated checkout pinned to the governing commit,
never the live corpus as a scratchpad. Follow the canonical workflow for building
and validating an isolated fixture and running applicable checks, including
`vigil/scripts/validate-vigil-records.py` and the external/provenance validators.
Inspect their invocation/inputs before executing; do not claim that a corpus-only
validation run validated a separate draft. If no executable runtime or dependency
is available, retain the actual blocker and return the clearly labelled draft.

The standalone SDK (`sdk/python/README.md`) provides a version-pinned portable
organisation-owned report and AI workflow pack, not the complete canonical
external requirement review or a canonical Incident validator. Do not silently
substitute that report for a full adjudication.

### Output and acceptance

Save the draft, criterion-level audit/checkpoints, and validation report to the
user's authorised workspace. A temporary workspace is not durable storage;
deliver portable outputs and state recovery limits. For a conversation-only client,
report that no persistent checkpoint or machine validation was possible. Do not
allocate a canonical ID or publish automatically. Follow
`vigil/docs/maintenance/MCP-ADJUDICATION-ACCEPTANCE.md` for blind comparative,
interruption, runtime and storage acceptance tests. A passing transport test is
not end-to-end adjudication acceptance.

## Local transport test

From the repository root, on Python 3.10+:

    python -m pip install -r integrations/mcp/requirements.txt
    python -m unittest discover -s integrations/mcp -v
    python integrations/mcp/smoke_mcp.py
    python integrations/mcp/server.py

Connect MCP Inspector using Streamable HTTP at http://127.0.0.1:8000/mcp.
Test initialization, tool discovery, valid and invalid calls, empty searches,
mixed outcomes and runtime guidance. Read-only annotations describe the MCP
server calls, not the host agent's ability to write to separately approved locations.

## Deployment candidate

    docker build -f integrations/mcp/Dockerfile -t vigil-mcp .
    docker run --rm -p 127.0.0.1:8000:8000 vigil-mcp

The image includes only the generated public index and integration. It does not
fetch GitHub at runtime. Rebuild from a validated main snapshot to update the
dataset. No automatic deployment is configured and no public endpoint is established.

Before public exposure, approve citation metadata licence scope and plugin
privacy/terms. Select a host, enforce HTTPS, request-size and per-client rate
limits, restrict logging/retention, verify host/origin controls and abuse
resistance. Do not expose the development server directly. The endpoint must
not accept private evidence, arbitrary record paths or workspace credentials.
The separate host storage tools are responsible for permissioned writes.

## Package and publication

Once the endpoint and public policy URLs are verified, run
`python integrations/mcp/package_plugin.py --help` and supply the actual URLs.
The ZIP contains the manifest, MCP configuration and research skill/guide.
No corpus, credentials or SDK payload is packaged. Test the endpoint as a
custom MCP server in ChatGPT before submitting. See
https://developers.openai.com/plugins/deploy/submission for developer identity,
domain verification, review and publication requirements. The manifest's Read
capability describes the provided MCP tools; do not advertise a server write
tool that does not exist. The skill uses the host's authorised write capabilities.
Do not submit without maintainer approval and verified platform acceptance.

The Observatory proprietary licence and separate SDK free-use licence remain
unchanged. No corpus redistribution, bulk extraction or licence expansion is
granted by this integration. Production deployment, licensing, privacy/terms,
endpoint security and independent-client end-to-end tests remain release gates.
