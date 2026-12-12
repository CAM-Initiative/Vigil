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


def package(endpoint, website, privacy, terms, output, methodology_pack=None, external_projection=None, external_distribution_approved=False, sdk_wheel=None):
    manifest = {
        "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
        "name": "vigil-observatory", "version": "0.2.0",
        "description": "Investigate and adjudicate AI incidents with VIGIL methodology; save drafts to authorised user locations and cite public Case Files.",
        "author": {"name": "CAM Initiative", "email": "research@cam-initiative.org", "url": website},
        "homepage": website, "repository": "https://github.com/CAM-Initiative/Vigil",
        "extensions": {"com.openai": {"interface": {
            "displayName": "VIGIL Observatory",
            "shortDescription": "Investigate and adjudicate AI incidents",
            "longDescription": "Investigate and adjudicate internal or public AI incidents using VIGIL methodology, produce organisation-owned JSON and Word drafts through authorised host storage tools, or support authorised CAM Observatory maintenance using its existing repository workflow. Search public Case Files. The Observatory service does not receive private evidence or publish drafts. Not compliance certification.",
            "developerName": "CAM Initiative", "capabilities": ["Read"],
            "websiteURL": website, "privacyPolicyURL": privacy, "termsOfServiceURL": terms,
            "defaultPrompt": ["Find a recent AI incident and run the complete VIGIL adjudication workflow.",
                              "Investigate my internal AI incident using authorised files and produce Word and JSON reports.",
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
    pack_names = ("taxonomy.json", "him.json", "INSTRUCTIONS.md", "review-worksheet.json",
                  "methodology-provenance.json", "SDK-LICENCE.md", "incident-template.json",
                  "row-shapes.json", "README.md")
    if methodology_pack is not None:
        pack = Path(methodology_pack)
        # Explicit allowlist, never copy organisation evidence or arbitrary files.
        provenance = json.loads((pack / "methodology-provenance.json").read_text(encoding="utf-8"))
        taxonomy = json.loads((pack / "taxonomy.json").read_text(encoding="utf-8"))
        him = json.loads((pack / "him.json").read_text(encoding="utf-8"))
        commit = provenance.get("source_commit")
        if not commit or taxonomy.get("source_commit") != commit or him.get("source_commit") != commit:
            raise ValueError("Methodology pack has missing or mixed source commits")
        if taxonomy["standard"]["version"] != provenance["taxonomy_version"] or him["methodology"]["version"] != provenance["him_version"]:
            raise ValueError("Methodology pack has mixed editions")
        pack_files = {name: (pack / name).read_bytes() for name in pack_names}
    else:
        pack_files = {}
    external_bytes = None
    if external_projection is not None:
        if not external_distribution_approved or methodology_pack is None:
            raise ValueError("External projection requires explicit distribution approval and methodology pack")
        external_bytes = Path(external_projection).read_bytes()
        if json.loads(external_bytes)["source_commit"] != commit:
            raise ValueError("External projection and methodology commits differ")
    wheel_bytes = None
    if sdk_wheel is not None:
        if methodology_pack is None:
            raise ValueError("SDK wheel requires pinned methodology pack")
        wheel_path = Path(sdk_wheel)
        if wheel_path.suffix != ".whl" or not wheel_path.name.startswith("vigil_sdk-"):
            raise ValueError("Expected a VIGIL SDK wheel built from the pinned commit")
        with ZipFile(wheel_path) as wheel:
            # Compare exact packaged methodology data, not filename alone.
            for name in ("taxonomy.json", "him.json", "methodology-provenance.json",
                         "INSTRUCTIONS.md", "review-worksheet.json", "SDK-LICENCE.md"):
                if wheel.read("vigil/data/" + name) != pack_files[name]:
                    raise ValueError("Wheel and pack differ: " + name)
        wheel_bytes = wheel_path.read_bytes()
    with ZipFile(output, "w", compression=ZIP_DEFLATED) as z:
        z.writestr("plugin.json", json.dumps(manifest, indent=2))
        z.writestr("mcp.json", json.dumps(connection, indent=2))
        z.writestr("skills/vigil-research/SKILL.md", skill)
        z.writestr("skills/vigil-research/README.md", Path(__file__).with_name("README.md").read_text(encoding="utf-8"))
        for name in ("REPORTING-CONTRACT.md", "portable_completion.py", "portable_external.py", "render_word_report.py", "validate_independent.py"):
            z.writestr("skills/vigil-research/" + name, Path(__file__).with_name(name).read_bytes())
        template = Path(__file__).resolve().parents[2] / "sdk/python/src/vigil/word.py"
        z.writestr("skills/vigil-research/word.py", template.read_bytes())
        for name, data in pack_files.items():
            z.writestr("skills/vigil-research/methodology/" + name, data)
        if external_bytes is not None:
            z.writestr("skills/vigil-research/methodology/external-projection.json", external_bytes)
        if wheel_bytes is not None:
            z.writestr("skills/vigil-research/methodology/" + wheel_path.name, wheel_bytes)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    for name in ("endpoint", "website", "privacy", "terms"):
        p.add_argument("--" + name, required=True, type=https_url)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--methodology-pack", type=Path, required=True, help="Approved pinned SDK ai-pack directory")
    p.add_argument("--sdk-wheel", type=Path, help="Optional pinned local SDK wheel for executable validation")
    p.add_argument("--external-projection", type=Path)
    p.add_argument("--external-distribution-approved", action="store_true")
    a = p.parse_args()
    if urlsplit(a.endpoint).path.rstrip("/") != "/mcp":
        p.error("Endpoint must use /mcp")
    package(a.endpoint, a.website, a.privacy, a.terms, a.output, a.methodology_pack, a.external_projection, a.external_distribution_approved, a.sdk_wheel)
