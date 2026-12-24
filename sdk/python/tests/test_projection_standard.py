"""Release and test-preview isolation for the portable taxonomy."""
import importlib.util
import os
from pathlib import Path
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("sdk_build", Path(__file__).resolve().parents[1] / "build_release.py")
build = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build)


class ProjectionStandardTests(unittest.TestCase):
    def setUp(self):
        self.index = {"standard": {"version": "1.0.0"},
                      "release_history": [{"version": "1.0.0", "class_count": 1, "family_ids": ["F"]}],
                      "families": [{"family_id": "F", "class_count": 2}],
                      "working_release": {"version": "1.0.1", "state": "unpublished"}}
        self.families = [{"family": {"family_id": "F"}, "classes": [{}, {}]}]

    def test_published_inventory_still_required(self):
        del self.index["working_release"]
        with self.assertRaisesRegex(ValueError, "release inventory"):
            build.projection_standard(self.index, self.families)
        self.families[0]["classes"].pop()
        self.assertEqual(build.projection_standard(self.index, self.families)["version"], "1.0.0")

    def test_candidate_rejected_outside_taxonomy_pr(self):
        for event, branch in [("push", "agent/taxonomy-development"), ("pull_request", "other")]:
            with patch.dict(os.environ, GITHUB_EVENT_NAME=event, GITHUB_HEAD_REF=branch):
                with self.assertRaisesRegex(ValueError, "restricted"):
                    build.projection_standard(self.index, self.families)

    @patch.dict(os.environ, GITHUB_EVENT_NAME="pull_request", GITHUB_HEAD_REF="agent/taxonomy-development")
    @patch.object(build, "git")
    @patch.object(build.subprocess, "run")
    def test_labelled_candidate_checks_family_inventory(self, run, git):
        standard = build.projection_standard(self.index, self.families)
        run.assert_called_once()
        self.assertTrue(run.call_args.kwargs["check"])
        self.assertEqual(standard["version"], "1.0.1-unpublished")
        self.assertIsNone(standard["publication_date"])
        self.assertEqual(self.index["standard"]["version"], "1.0.0")
        self.families[0]["classes"].pop()
        with self.assertRaisesRegex(ValueError, "family count"):
            build.projection_standard(self.index, self.families)
