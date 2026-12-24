"""Create a local wheel containing a version-pinned portable taxonomy, not the corpus."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args], text=True, encoding="utf-8")


def projection_standard(index, families):
    """Verify published inventory or a validated taxonomy PR preview."""
    standard = index["standard"]
    candidate = index.get("working_release")
    if candidate is None:
        inventory = next(r for r in reversed(index["release_history"])
                         if r["version"] == standard["version"])
        count = inventory["class_count"]
        family_ids = inventory["family_ids"]
    else:
        if (os.environ.get("GITHUB_EVENT_NAME") != "pull_request"
                or os.environ.get("GITHUB_HEAD_REF") != "agent/taxonomy-development"):
            raise ValueError("Unpublished taxonomy is restricted to taxonomy PR checks")
        # The working edition has no release-history entry. Validate its
        # canonical sources and compare the projection with its own index.
        git("diff", "--exit-code", "HEAD", "--", "vigil/taxonomy")
        subprocess.run([sys.executable, str(ROOT / "vigil/taxonomy/validate_taxonomy.py")],
                       cwd=ROOT, check=True)
        expected = {row["family_id"]: row["class_count"] for row in index["families"]}
        for item in families:
            if len(item["classes"]) != expected[item["family"]["family_id"]]:
                raise ValueError("Taxonomy preview family count mismatch")
        family_ids = list(expected)
        count = sum(expected.values())
        standard = dict(standard, version=candidate["version"] + "-unpublished",
                        publication_date=None, status="unpublished")
    if (sum(len(f["classes"]) for f in families) != count
            or sorted(f["family"]["family_id"] for f in families) != sorted(family_ids)):
        raise ValueError("Taxonomy projection does not match release inventory")
    return standard


def main():
    commit = git("rev-parse", "HEAD").strip()
    # A reviewed portable projection must be reconciled with any changed governing source.
    lock = json.loads(git("show", f"{commit}:sdk/python/methodology/source-lock.json"))
    for source in lock["source_documents"]:
        actual = git("rev-parse", f"{commit}:{source['path']}").strip()
        if actual != source["git_blob_sha"]:
            raise ValueError(f"SDK methodology projection requires review: {source['path']}")
    index = json.loads(git("show", f"{commit}:vigil/taxonomy/VIGIL.FailureTaxonomy.Index.json"))
    standard = index["standard"]
    paths = git("ls-tree", "-r", "--name-only", commit, "--", "vigil/taxonomy/families/").splitlines()
    families = []
    for path in paths:
        if not re.fullmatch(r"vigil/taxonomy/families/VIGIL-FF-\d{4}-[^/]+\.json", path):
            continue
        doc = json.loads(git("show", f"{commit}:{path}"))
        if doc["standard"]["version"] != standard["version"]:
            raise ValueError("Mixed taxonomy versions")
        # Preserve governed definitions, recognition, exclusions, and subtypes.
        # Omit incident exemplars and external reference/mapping material, not criteria.
        family = {k: v for k, v in doc["family"].items() if k != "invariant_exemplars"}
        classes = [{k: v for k, v in c.items()
                    if k not in ("invariant_exemplars", "external_references", "external_mappings")}
                   for c in doc["classes"]]
        families.append({"family": family, "classes": classes})
    if not families:
        raise ValueError("No taxonomy families")
    ids = [c["class_id"] for f in families for c in f["classes"]]
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate class")
    standard = projection_standard(index, families)
    output = Path(sys.argv[1] if len(sys.argv) > 1 else HERE / "dist").resolve()
    output.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        stage = Path(tmp) / "sdk"
        shutil.copytree(HERE, stage, ignore=shutil.ignore_patterns("dist", "build", "__pycache__", "*.egg-info", ".venv"))
        # CI builds get distinct PEP 440 alpha versions, including taxonomy-only updates.
        build_number = os.environ.get("VIGIL_SDK_BUILD_NUMBER")
        if build_number is not None:
            if not re.fullmatch(r"[1-9][0-9]*", build_number):
                raise ValueError("Invalid SDK build number")
            project = stage / "pyproject.toml"
            content, count = re.subn(r'(?m)^version = "(\d+\.\d+\.\d+)"$',
                                     lambda m: f'version = "{m.group(1)}a{build_number}"',
                                     project.read_text(encoding="utf-8"))
            if count != 1:
                raise ValueError("Expected one SDK base version")
            project.write_text(content, encoding="utf-8")
        if index.get("working_release") is not None:
            project = stage / "pyproject.toml"
            content, count = re.subn(r'(?m)^version = "(\d+\.\d+\.\d+(?:a\d+)?)"$',
                                     r'version = "\1+unpublished"', project.read_text(encoding="utf-8"))
            if count != 1:
                raise ValueError("Cannot label unpublished SDK preview")
            project.write_text(content, encoding="utf-8")
        data = stage / "src/vigil/data"
        data.mkdir(parents=True, exist_ok=True)
        (data / "taxonomy.json").write_text(json.dumps({"standard": standard, "source_commit": commit,
                                                      "families": families}, ensure_ascii=False, indent=2), encoding="utf-8")
        schema = json.loads(git("show", f"{commit}:vigil/VIGIL.Schema.json"))
        version = schema["record_classes"]["incident"]["harm_impact_methodology_current_version"]
        method = json.loads(git("show", f"{commit}:vigil/methodologies/VIGIL.HarmImpactMatrix.v{version}.json"))
        if method["version"] != version or len(method["dimensions"]) != 12:
            raise ValueError("HIM version or inventory mismatch")
        (data / "him.json").write_text(json.dumps({"source_commit": commit, "methodology": method},
                                                 ensure_ascii=False, indent=2), encoding="utf-8")
        for name in ("INSTRUCTIONS.md", "review-worksheet.json"):
            (data / name).write_text(git("show", f"{commit}:sdk/python/methodology/{name}"), encoding="utf-8")
        provenance = dict(lock, source_commit=commit, taxonomy_version=standard["version"], him_version=version)
        (data / "methodology-provenance.json").write_text(json.dumps(provenance, indent=2) + "\n", encoding="utf-8")
        licence = git("show", f"{commit}:sdk/python/SDK-LICENCE.md")
        (stage / "SDK-LICENCE.md").write_text(licence, encoding="utf-8")
        (data / "SDK-LICENCE.md").write_text(licence, encoding="utf-8")
        subprocess.run([sys.executable, "-m", "pip", "wheel", "--no-deps", "--wheel-dir", str(output), str(stage)], check=True)


if __name__ == "__main__":
    main()
