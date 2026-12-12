# VIGIL Observatory plugin — development preview

This integration exposes citation metadata from the generated public Incident index
via MCP. It does not change the corpus, SDK, taxonomy, website or schema.

## Local test

From the repository root, on Python 3.10+:

    python -m pip install -r integrations/mcp/requirements.txt
    python -m unittest discover -s integrations/mcp -v
    python integrations/mcp/server.py

Connect MCP Inspector (npx @modelcontextprotocol/inspector) using Streamable HTTP
at http://127.0.0.1:8000/mcp. Test initialization, tool discovery, valid and invalid
calls, empty searches, mixed outcomes and the read-only annotations.

## Deployment candidate

    docker build -f integrations/mcp/Dockerfile -t vigil-mcp .
    docker run --rm -p 127.0.0.1:8000:8000 vigil-mcp

The image includes only the generated public index and the integration.
It does not fetch GitHub at runtime. Rebuild from a validated main snapshot
to update the dataset. No automatic deployment is configured.

Before public exposure, approve the citation metadata licence scope and plugin
privacy/terms. Select a host, enforce HTTPS, request-size and per-client rate
limits at the reverse proxy, restrict logging and retention, verify host/origin
controls and test abuse resistance. No public endpoint is established.
Do not expose the development server directly. No write tools, authentication
secrets, user file uploads or outbound requests are required for this preview.

The current proprietary Observatory licence remains unchanged. The plugin is
not a grant of corpus redistribution or bulk extraction rights. The SDK's
separate free-use licence does not grant those rights either. Obtain explicit
publisher approval for public plugin terms, including the permitted processing
of returned metadata by AI platforms. The endpoint must not accept sensitive
evidence or arbitrary record paths.

## Package and publication

Once the endpoint and public policy URLs are verified, run
`python integrations/mcp/package_plugin.py --help` and supply the actual URLs.
The resulting ZIP contains the portable plugin manifest, MCP configuration
and research skill. No corpus, credentials or SDK payload is packaged.
Test the endpoint as a custom MCP server in ChatGPT before submitting.
See https://developers.openai.com/plugins/deploy/submission for developer
identity, domain verification, review and publication requirements.
Do not submit until the maintainer approves the package and licence scope.

## Scope and limitations

Search covers words in the published index, not semantic equivalence. Results
are bounded to 10 references per call. The fetch tool returns an allowlisted
metadata projection and a canonical GitHub Case File link. The full assessment,
source records, taxonomy criteria and external requirement results remain at
their cited sources. The plugin does not certify review or assign outcomes.
It does not provide automatic assessment of new incidents. The official SDK
remains the separate version-pinned workflow for that use.

The integration does not alter any existing public data contract or downstream
website renderer. Production deployment, licensing, policy URLs, endpoint
security and end-to-end ChatGPT tests remain open release gates.
