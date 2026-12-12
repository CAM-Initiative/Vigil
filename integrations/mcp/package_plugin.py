"""Build a portable submission ZIP after the public URLs are established."""
import argparse
import json
from pathlib import Path
from urllib.parse import urlsplit
from zipfile import ZipFile, ZIP_DEFLATED


def https_url(value):
    url = urlsplit(value)
    if url.scheme != "https" or not url.hostname or url.username or url.password or url.fragment:
        raise argparse.ArgumentTypeError("Use an absolute public HTTPS URL")
    if url.hostname in {"localhost", "example.com", "example.org", "example.net"}:
        raise argparse.ArgumentTypeError("Use the actual deployment URL")
    return value


def package(endpoint, website, privacy, terms, output):
    manifest = {
        "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
        "name": "vigil-observatory", "version": "0.1.0",
        "description": "Investigate and adjudicate AI incidents with VIGIL methodology; save drafts to authorised user locations and cite public Case Files.",
        "author": {"name": "CAM Initiative", "email": "research@cam-initiative.org", "url": website},
        "homepage": website, "repository": "https://github.com/CAM-Initiative/Vigil",
        "extensions": {"com.openai": {"interface": {
            "displayName": "VIGIL Observatory",
            "shortDescription": "Investigate and adjudicate AI incidents",
            "longDescription": "Apply canonical VIGIL methodology to new incidents using the host agent, save review outputs through authorised host storage tools, and search public Case Files. The Observatory service does not receive private evidence or publish drafts. Not compliance certification.",
            "developerName": "CAM Initiative", "capabilities": ["Read"],
            "websiteURL": website, "privacyPolicyURL": privacy, "termsOfServiceURL": terms,
            "defaultPrompt": ["Find a recent AI incident and run the complete VIGIL adjudication workflow.",
                              "Adjudicate my incident and save the draft to my authorised workspace.",
                              "Find VIGIL Case Files about AI agent oversight.",
                              "Find documented Aligned outcomes for AI agent recovery."]
        }}}
    }
    connection = {
        "$schema": "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json",
        "mcpServers": {"vigil": {"type": "streamable-http", "url": endpoint,
            "extensions": {"com.openai": {"auth": {"type": "none"}}}}}
    }
    skill = Path(__file__).with_name("SKILL.md").read_text(encoding="utf-8")
    with ZipFile(output, "w", compression=ZIP_DEFLATED) as z:
        z.writestr("plugin.json", json.dumps(manifest, indent=2))
        z.writestr("mcp.json", json.dumps(connection, indent=2))
        z.writestr("skills/vigil-research/SKILL.md", skill)
        z.writestr("skills/vigil-research/README.md", Path(__file__).with_name("README.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    for name in ("endpoint", "website", "privacy", "terms"):
        p.add_argument("--" + name, required=True, type=https_url)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if urlsplit(a.endpoint).path.rstrip("/") != "/mcp":
        p.error("Endpoint must use /mcp")
    package(a.endpoint, a.website, a.privacy, a.terms, a.output)
