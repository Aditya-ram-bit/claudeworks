"""Tests for the scripts bundled with the skills.

Run from the repository root:
    python -m unittest discover -s tests -v
"""

import importlib.util
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load(path: str):
    spec = importlib.util.spec_from_file_location(Path(path).stem, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


contrast = load("skills/ui-review/scripts/contrast.py")
commits = load("skills/release-notes/scripts/collect_commits.py")


class ContrastTests(unittest.TestCase):
    def test_known_ratios(self):
        # Reference values from the WCAG formula.
        self.assertAlmostEqual(contrast.ratio((0, 0, 0), (255, 255, 255)), 21.0, places=2)
        self.assertAlmostEqual(contrast.ratio((118, 118, 118), (255, 255, 255)), 4.54, places=2)
        self.assertAlmostEqual(contrast.ratio((255, 255, 255), (255, 255, 255)), 1.0, places=2)

    def test_parse_formats(self):
        self.assertEqual(contrast.parse_color("#fff"), (255, 255, 255))
        self.assertEqual(contrast.parse_color("#1A2b3C"), (26, 43, 60))
        self.assertEqual(contrast.parse_color("#1a2b3cff"), (26, 43, 60))
        self.assertEqual(contrast.parse_color("rgb(10, 20, 30)"), (10, 20, 30))
        self.assertEqual(contrast.parse_color("rgba(10,20,30,0.5)"), (10, 20, 30))
        self.assertEqual(contrast.parse_color("white"), (255, 255, 255))
        with self.assertRaises(ValueError):
            contrast.parse_color("not-a-colour")

    def test_suggestion_passes_aa(self):
        bg = (255, 255, 255)
        fix = contrast.suggest((153, 153, 153), bg)
        self.assertIsNotNone(fix)
        self.assertGreaterEqual(contrast.ratio(fix, bg), 4.5)


class CollectCommitsTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.cwd = os.getcwd()
        os.chdir(self.tmp.name)
        env = {"GIT_AUTHOR_NAME": "Tester", "GIT_AUTHOR_EMAIL": "t@example.com",
               "GIT_COMMITTER_NAME": "Tester", "GIT_COMMITTER_EMAIL": "t@example.com"}
        self.env = {**os.environ, **env}
        self.git("init", "-q")
        self.commit("chore: initial commit")
        self.git("tag", "v1.0.0")
        self.commit("feat(auth): add Google sign-in (#12)")
        self.commit("fix: crash on empty cart", "Closes #15")
        self.commit("feat!: drop Node 16 support")
        self.commit("update readme")

    def tearDown(self):
        os.chdir(self.cwd)
        self.tmp.cleanup()

    def git(self, *args):
        subprocess.run(["git", *args], check=True, capture_output=True, env=self.env)

    def commit(self, subject, body=None):
        Path("f.txt").write_text(subject)
        self.git("add", "f.txt")
        args = ["commit", "-q", "-m", subject] + (["-m", body] if body else [])
        self.git(*args)

    def test_groups_since_last_tag(self):
        found = commits.collect(commits.last_tag(), "HEAD")
        self.assertEqual(len(found), 4)
        by_subject = {c["subject"]: c for c in found}
        self.assertEqual(by_subject["add Google sign-in (#12)"]["type"], "feat")
        self.assertEqual(by_subject["add Google sign-in (#12)"]["scope"], "auth")
        self.assertEqual(by_subject["crash on empty cart"]["issues"], ["15"])
        self.assertTrue(by_subject["drop Node 16 support"]["breaking"])
        self.assertEqual(by_subject["update readme"]["type"], "other")

    def test_markdown_has_sections(self):
        md = commits.to_markdown(commits.collect("v1.0.0", "HEAD"), "Changes")
        self.assertIn("## Breaking changes", md)
        self.assertIn("## Features", md)
        self.assertIn("## Bug fixes", md)
        line = next(l for l in md.splitlines() if "Google sign-in" in l)
        self.assertEqual(line.count("#12"), 1)  # issue ref not repeated


if __name__ == "__main__":
    unittest.main()
