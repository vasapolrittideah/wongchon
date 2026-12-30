"""Tests for check_trial_promises.py. Run them with `mise run test`."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from check_trial_promises import find_problems, find_promises

SCRIPT = Path(__file__).with_name("check_trial_promises.py")
RULE = "conventions/tests.md"
PROMISE = "The limit is a guess that the trial project will test."
NOTE = f"- **6.2:** test the rules for [tests]({RULE}#names). Count the questions."


class ProblemsTest(unittest.TestCase):
    """Small made-up repositories, as the text of each Markdown file."""

    def assert_ok(self, files):
        self.assertEqual(find_problems(files), [])

    def assert_problem(self, files, *texts):
        """Expect one problem, which holds every text."""
        problems = find_problems(files)
        self.assertEqual(len(problems), 1, problems)
        for text in texts:
            self.assertIn(text, problems[0])

    def test_promise_with_a_note(self):
        self.assert_ok({RULE: PROMISE, "ROADMAP.md": NOTE})

    def test_promise_without_a_note(self):
        self.assert_problem(
            {RULE: f"# Tests\n\n{PROMISE}", "ROADMAP.md": "# Roadmap"},
            f"{RULE}:3:",
            "no note for Step 6.2 in ROADMAP.md",
            f"- **6.2:** test [the rule]({RULE})",
        )

    def test_links_that_are_no_note_for_the_step(self):
        for roadmap in (
            NOTE.replace("6.2", "6.1"),
            NOTE.replace("6.2", "Phase 6"),
            NOTE.replace(RULE, "conventions/commits.md"),
            f"See [tests]({RULE}).",
            f"| 6.2 | [Tests]({RULE}) | What to measure | Not started |",
            f"- **6.2:** test the rules in `[tests]({RULE})`.",
            f"- **6.2:** test the rules in {RULE}.",
        ):
            with self.subTest(roadmap):
                self.assert_problem({RULE: PROMISE, "ROADMAP.md": roadmap}, RULE)

    def test_note_on_several_lines(self):
        self.assert_ok({RULE: PROMISE, "ROADMAP.md": f"- **6.2:** test\n  [tests]({RULE})."})

    def test_files_that_are_checked(self):
        for file in (
            "AGENTS.md",
            "REVIEW.md",
            "docs/principles.md",
            "docs/decisions/0002-title.md",
            ".github/pull_request_template.md",
        ):
            with self.subTest(file):
                self.assert_problem({file: PROMISE, "ROADMAP.md": NOTE}, f"{file}:1:")

    def test_files_that_are_not_checked(self):
        self.assert_ok(
            {
                "docs/research/agents/memory.md": PROMISE,
                "docs/active-work/42-a/spec.md": PROMISE,
                "ROADMAP.md": PROMISE,
            }
        )

    def test_every_line_is_reported(self):
        text = f"{PROMISE} {PROMISE}\n\n{PROMISE}"
        problems = find_problems({RULE: text, "ROADMAP.md": ""})
        self.assertEqual(
            [problem.split(" ")[0] for problem in problems], [f"{RULE}:1:", f"{RULE}:3:"]
        )


class PromisesTest(unittest.TestCase):
    def test_promises(self):
        for text in (
            "The trial project will test them.",
            "So the trial project will test the rule.",
            "a guess that the trial\nproject will test",
        ):
            with self.subTest(text):
                self.assertEqual(find_promises(text), [1])

    def test_not_promises(self):
        for text in (
            "Wongchon will be tested on a trial project before any real project depends on it.",
            "If the trial project shows that agents need more order, try the loop.",
            "The trial project will be chosen in Step 6.1.",
            "The trial project will testify.",
            "In a trial with people, the errors stayed the same.",
            "Write `the trial project will test` in the rule.",
            "```text\nthe trial project will test it\n```",
            "<!-- the trial project will test it -->",
            "the `other` trial project will test it",
        ):
            with self.subTest(text):
                self.assertEqual(find_promises(text), [])


class CommandTest(unittest.TestCase):
    """The script as `mise run lint` runs it."""

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        # A Git hook sets variables such as GIT_DIR, which would lead Git to this repository
        self.env = {name: v for name, v in os.environ.items() if not name.startswith("GIT_")}

    def write(self, file, text):
        path = self.folder / file
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def assert_result(self, code, text, *arguments):
        result = subprocess.run(
            [sys.executable, SCRIPT, *arguments],
            check=False,
            cwd=self.folder,
            env=self.env,
            capture_output=True,
            encoding="utf-8",
        )
        self.assertEqual(result.returncode, code, result.stderr)
        self.assertEqual(result.stdout, "")
        if text:
            self.assertIn(text, result.stderr)
        else:
            self.assertEqual(result.stderr, "")

    def test_with_and_without_a_note(self):
        subprocess.run(["git", "init", "--quiet"], cwd=self.folder, env=self.env, check=True)
        self.write(RULE, PROMISE)
        self.write("ROADMAP.md", "# Roadmap\n")
        self.assert_result(1, f"- {RULE}:1:")
        self.write("ROADMAP.md", NOTE)
        self.assert_result(0, "")

    def test_cannot_check(self):
        self.write(RULE, PROMISE)
        self.assert_result(2, "were not checked")  # Not a Git repository
        subprocess.run(["git", "init", "--quiet"], cwd=self.folder, env=self.env, check=True)
        self.assert_result(2, "there is no ROADMAP.md")
        self.assert_result(2, "python scripts/check_trial_promises.py", "extra")


if __name__ == "__main__":
    unittest.main()
