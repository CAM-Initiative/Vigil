"""Check the portable package presents adjudication and carries its invocation guide."""
import json
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

from package_plugin import package


class PackageTests(unittest.TestCase):
    def test_portable_package(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "preview.zip"
            package("https://test.invalid/mcp", "https://test.invalid",
                    "https://test.invalid/privacy", "https://test.invalid/terms", output)
            with ZipFile(output) as archive:
                self.assertEqual(set(archive.namelist()), {
                    "plugin.json", "mcp.json", "skills/vigil-research/SKILL.md",
                    "skills/vigil-research/README.md",
                    "skills/vigil-research/REPORTING-CONTRACT.md",
                    "skills/vigil-research/portable_completion.py",
                    "skills/vigil-research/portable_external.py",
                    "skills/vigil-research/render_word_report.py",
                    "skills/vigil-research/word.py",
                    "skills/vigil-research/validate_independent.py",
                })
                manifest = json.loads(archive.read("plugin.json"))
                interface = manifest["extensions"]["com.openai"]["interface"]
                self.assertIn("adjudicat", interface["longDescription"])
                self.assertIn("authorised host storage", interface["longDescription"])
                self.assertTrue(any("complete VIGIL adjudication" in prompt
                                    for prompt in interface["defaultPrompt"]))
                # Only the service's own MCP tools are advertised here.
                self.assertEqual(interface["capabilities"], ["Read"])
                skill = archive.read("skills/vigil-research/SKILL.md").decode()
                guide = archive.read("skills/vigil-research/README.md").decode()
                self.assertIn("repository-based tests", skill)
                self.assertIn("read", skill)
                self.assertIn("families[].file", guide)
                self.assertIn("resolve_clause_external_requirements.py", guide)
                self.assertIn("Observatory maintenance", skill)
                self.assertIn("independent investigation", skill)
                contract = archive.read("skills/vigil-research/REPORTING-CONTRACT.md").decode()
                self.assertIn(".docx", contract)
                self.assertIn("Pending or in-progress", contract)

    def test_methodology_pack_allowlist_and_pin(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            pack = root / "pack"
            pack.mkdir()
            for name in ("INSTRUCTIONS.md", "review-worksheet.json", "SDK-LICENCE.md",
                         "incident-template.json", "row-shapes.json", "README.md"):
                (pack / name).write_text("fixture")
            for name, value in {
                "taxonomy.json": {"source_commit": "a", "standard": {"version": "t"}},
                "him.json": {"source_commit": "a", "methodology": {"version": "h"}},
                "methodology-provenance.json": {"source_commit": "a", "taxonomy_version": "t", "him_version": "h"},
            }.items():
                (pack / name).write_text(json.dumps(value))
            (pack / "private-evidence.txt").write_text("must not package")
            out = root / "preview.zip"
            args = ("https://test.invalid/mcp", "https://test.invalid",
                    "https://test.invalid/privacy", "https://test.invalid/terms", out, pack)
            package(*args)
            with ZipFile(out) as z:
                self.assertIn("skills/vigil-research/methodology/taxonomy.json", z.namelist())
                self.assertFalse(any("private-evidence" in n for n in z.namelist()))
            external = root / "external.json"
            external.write_text(json.dumps({"source_commit": "a"}))
            with self.assertRaises(ValueError):
                package(*args, external_projection=external)
            package(*args, external_projection=external, external_distribution_approved=True)
            with ZipFile(out) as z:
                self.assertIn("skills/vigil-research/methodology/external-projection.json", z.namelist())
            (pack / "him.json").write_text(json.dumps({"source_commit": "b"}))
            with self.assertRaises(ValueError):
                package(*args)

if __name__ == "__main__":
    unittest.main()
