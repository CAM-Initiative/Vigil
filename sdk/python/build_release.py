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


def main():
    commit = git("rev-parse", "HEAD").strip()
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
    history = next(r for r in reversed(index["release_history"]) if r["version"] == standard["version"])
    if len(ids) != history["class_count"] or sorted(f["family"]["family_id"] for f in families) != sorted(history["family_ids"]):
        raise ValueError("Taxonomy projection does not match release inventory")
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
            content, count = re.subn(r'(?m)^version = "(\d+\.\d+\.\d+)"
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
        licence = git("show", f"{commit}:sdk/python/SDK-LICENCE.md")
        (stage / "SDK-LICENCE.md").write_text(licence, encoding="utf-8")
        (data / "SDK-LICENCE.md").write_text(licence, encoding="utf-8")
        subprocess.run([sys.executable, "-m", "pip", "wheel", "--no-deps", "--wheel-dir", str(output), str(stage)], check=True)


if __name__ == "__main__":
    main()
,
                                     lambda m: f'version = "{m.group(1)}a{build_number}"',
                                     project.read_text(encoding="utf-8"))
            if count != 1:
                raise ValueError("Expected one SDK base version")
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
        licence = git("show", f"{commit}:sdk/python/SDK-LICENCE.md")
        (stage / "SDK-LICENCE.md").write_text(licence, encoding="utf-8")
        (data / "SDK-LICENCE.md").write_text(licence, encoding="utf-8")
        subprocess.run([sys.executable, "-m", "pip", "wheel", "--no-deps", "--wheel-dir", str(output), str(stage)], check=True)


if __name__ == "__main__":
    main()
