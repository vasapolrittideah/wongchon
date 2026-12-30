"""Tests for check_plan.py. Run them with `mise run test`."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from check_plan import find_plans

SCRIPT = Path(__file__).with_name("check_plan.py")
PLAN = "docs/active-work/42-reset-password-link/plan.md"


class NamesTest(unittest.TestCase):
    def test_plans(self):
        for file in [
            PLAN,
            "docs/active-work/plan.md",
            "docs/active-work/42-a/parts/plan.md",
            "docs/active-work/42-a/PLAN.md",
        ]:
            with self.subTest(file):
                self.assertEqual(find_plans(["README.md", file]), [file])

    def test_other_files(self):
        for file in [
            "docs/research/documents/what-helps-in-a-plan.md",
            "docs/research/documents/plan-formats.md",
            "docs/active-work/42-a/spec.md",
            "docs/active-work/42-a/intent.md",
            "docs/active-work/42-a/old-plan.md",
            "docs/active-work/42-a/plan.md.txt",
            "docs/plan.md",
            "plan.md",
        ]:
            with self.subTest(file):
                self.assertEqual(find_plans([file]), [])


class CommandTest(unittest.TestCase):
    """The script as the workflow runs it."""

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        # A Git hook sets variables such as GIT_DIR, which would lead Git to this repository
        self.env = {name: v for name, v in os.environ.items() if not name.startswith("GIT_")}

    def git(self, *arguments):
        subprocess.run(["git", *arguments], cwd=self.folder, env=self.env, check=True)

    def commit(self):
        self.git("add", "--all")
        # Without the settings of this computer, such as a hook or a signature for each commit
        self.git(
            *("-c", "user.name=Test", "-c", "user.email=test@example.com"),
            *("-c", "commit.gpgsign=false", "-c", "core.hooksPath=no-hooks"),
            *("commit", "--quiet", "--allow-empty", "--message", "test"),
        )

    def write(self, file):
        path = self.folder / file
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("# Test\n", encoding="utf-8")

    def assert_result(self, code, *texts, arguments=(), cwd="."):
        result = subprocess.run(
            [sys.executable, SCRIPT, *arguments],
            check=False,
            cwd=self.folder / cwd,
            env=self.env,
            capture_output=True,
            encoding="utf-8",
        )
        self.assertEqual(result.returncode, code, result.stderr)
        self.assertEqual(result.stdout, "")
        for text in texts:
            self.assertIn(text, result.stderr)
        if not texts:
            self.assertEqual(result.stderr, "")

    def test_clean_and_broken(self):
        self.git("init", "--quiet")
        self.write("docs/research/documents/what-helps-in-a-plan.md")
        self.commit()
        self.assert_result(0)
        self.write(PLAN)
        self.assert_result(0)  # Only a commit can reach `main`
        self.commit()
        self.assert_result(1, f"- {PLAN}\n", "delete it on the work branch")
        self.assert_result(1, f"- {PLAN}\n", cwd="docs/research")
        (self.folder / PLAN).unlink()
        self.commit()
        self.assert_result(0)

    def test_name_with_other_letters(self):
        self.git("init", "--quiet")
        self.write("docs/active-work/42-ทดสอบ/plan.md")
        self.commit()
        self.assert_result(1, "- docs/active-work/42-ทดสอบ/plan.md\n")

    def test_cannot_check(self):
        self.assert_result(2, "was not looked for")  # Not a Git repository
        self.git("init", "--quiet")
        self.assert_result(2, "was not looked for")  # No commit
        self.commit()
        self.assert_result(2, "the last commit has no files")
        self.assert_result(2, "python scripts/check_plan.py", arguments=["extra"])


if __name__ == "__main__":
    unittest.main()
