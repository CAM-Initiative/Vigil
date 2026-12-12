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


if __name__ == "__main__":
    unittest.main()
