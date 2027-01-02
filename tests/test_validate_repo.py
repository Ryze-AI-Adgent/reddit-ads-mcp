#!/usr/bin/env python3
"""Regression test: a renamed repository keeps its documented utm_campaign.

Run from the repository root: python3 -B tests/test_validate_repo.py
"""
import importlib.util
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "validate_repo", ROOT / ".github" / "scripts" / "validate_repo.py")
validate_repo = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validate_repo)


class UtmCampaignTest(unittest.TestCase):
    def check(self, campaign):
        rep = validate_repo.Report(public=False, template=False)
        ctx = {"repo": "reddit-ads-mcp", "contents": {}}
        url = ("https://www.get-ryze.ai/?utm_source=github&utm_medium=readme"
               f"&utm_campaign={campaign}&utm_content=readme_logo")
        validate_repo.check_ryze_link(url, "README.md:1", rep, ctx)
        return rep.errors

    def test_current_repo_name_accepted(self):
        self.assertEqual(self.check("reddit-ads-mcp"), [])

    def test_documented_prefixed_campaign_accepted(self):
        self.assertEqual(self.check("ryze-ai-agent-reddit-ads-mcp"), [])

    def test_other_campaign_still_rejected(self):
        self.assertEqual(len(self.check("some-other-repo")), 1)


if __name__ == "__main__":
    unittest.main()
