"""Tests for check_subject.py. Run them with `mise run test`."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from check_subject import find_problems

SCRIPT = Path(__file__).with_name("check_subject.py")
THAI = "docs: เพิ่มคำอธิบายวงจรการทำงานของเอเจนต์ในไฟล์แนะนำโครงการนี้"


class SubjectTest(unittest.TestCase):
    """The rules for one line, which a commit and a title share."""

    def assert_ok(self, *subjects, kinds=("commit", "title")):
        for subject in subjects:
            for kind in kinds:
                with self.subTest(kind=kind, subject=subject):
                    self.assertEqual(find_problems(kind, subject), [])

    def assert_problem(self, text, *subjects, kinds=("commit", "title")):
        for subject in subjects:
            for kind in kinds:
                with self.subTest(kind=kind, subject=subject):
                    self.assertIn(text, "\n".join(find_problems(kind, subject)))

    def test_correct(self):
        self.assert_ok(
            "docs(conventions): add branch name rules",
            "chore: update the tools",
            "feat!: remove the old login page",
            "refactor(agents)!: split the instructions",
            "docs: add README notes: part two",
            "docs: `AGENTS.md` links to every rule",
            THAI,
        )

    def test_length(self):
        # 72 characters pass and 73 do not. Backticks do not count
        self.assert_ok("docs: " + "a" * 66, "docs: `" + "a" * 66 + "`")
        self.assert_problem("This has 73", "docs: " + "a" * 67, "docs: `" + "a" * 67 + "`")

    def test_shape(self):
        self.assert_problem(
            "type(scope): description",
            "",
            "update the readme",
            "docs (agents): add a rule",
            'Revert "docs: add a rule"',
        )

    def test_type(self):
        for type_ in ("feat", "fix", "docs", "refactor", "test", "revert", "chore"):
            self.assert_ok(f"{type_}: add a rule")
        self.assert_problem("is not a type", "ci: add a workflow", "Docs: add a rule")

    def test_scope(self):
        for scope in ("conventions", "agents", "roadmap"):
            self.assert_ok(f"docs({scope}): add a rule")
        self.assert_problem(
            "is not a scope",
            "chore(tools): update a tool",
            "docs(agents,roadmap): add a rule",
            "docs(agents roadmap): add a rule",
            "docs(): add a rule",
        )

    def test_description(self):
        self.assert_problem("after the colon", "docs:add a rule", "docs:  add a rule", "docs: ")
        self.assert_problem("lowercase", "docs: Add a rule", "docs: Édit a rule")
        self.assert_problem("full stop", "docs: add a rule.")

    def test_issue_number(self):
        self.assert_problem(
            "issue number", "docs: add a rule (#19)", "docs: add `a` rule for #19 and `b`"
        )
        self.assert_ok("fix: use `#1a1a1a` for the text", "docs: explain #๑๒")

    def test_every_problem_is_reported(self):
        for text in ("is not a type", "lowercase", "full stop"):
            self.assert_problem(text, "ci: Add a rule.")

    def test_unfinished_work(self):
        self.assert_ok("wip: add the password reset page", kinds=["commit"])
        self.assert_problem("without a scope", "wip(agents): add a rule", kinds=["commit"])
        self.assert_problem("lowercase", "wip: Add a rule", kinds=["commit"])
        self.assert_problem("only for a commit", "wip: add a rule", kinds=["title"])


class CommandTest(unittest.TestCase):
    """The script as the Git hook and GitHub run it."""

    def run_script(self, *arguments, **environment):
        # A person's own comment character must not change the result
        comment = {
            "GIT_CONFIG_COUNT": "1",
            "GIT_CONFIG_KEY_0": "core.commentChar",
            "GIT_CONFIG_VALUE_0": "#",
        }
        return subprocess.run(
            [sys.executable, SCRIPT, *arguments],
            env=os.environ | comment | environment,
            capture_output=True,
            check=False,
            encoding="utf-8",
        )

    def run_commit(self, message, **environment):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder, "message")
            path.write_text(message, encoding="utf-8")
            return self.run_script("commit", path, **environment)

    def assert_passes(self, result):
        self.assertEqual((result.returncode, result.stdout, result.stderr), (0, "", ""))

    def assert_fails(self, result, text):
        self.assertEqual(result.returncode, 1)
        self.assertIn(text, result.stderr)

    def test_title(self):
        self.assert_passes(self.run_script("title", "docs: add a rule"))
        self.assert_fails(self.run_script("title", "docs: Add a rule"), "lowercase")

    def test_subjects_that_git_writes(self):
        for subject in (
            "Merge branch 'main' into chore/19-x",
            "Merge remote-tracking branch 'origin/main' into chore/19-x",
            "Merge tag 'v1.0.0' into chore/19-x",
            "fixup! docs: add a rule",
            "squash! docs: add a rule",
            "amend! docs: add a rule",
        ):
            with self.subTest(subject=subject):
                self.assert_passes(self.run_commit(subject))
                self.assert_fails(self.run_script("title", subject), "type(scope): description")
        self.assert_fails(
            self.run_commit("Merge the two lists of rules"), "type(scope): description"
        )

    def test_body(self):
        self.assert_passes(
            self.run_commit(
                "docs: add a rule\n\nThe reason. With a full stop.\n\n"
                "Co-Authored-By: Claude <noreply@anthropic.com>\n"
            )
        )
        self.assert_fails(self.run_commit("docs: add a rule\nThe reason.\n"), "empty line")

    def test_comments_and_diff(self):
        self.assert_passes(self.run_commit("\n# From Git\ndocs: add a rule\n# From Git\n"))
        diff = "# ------------------------ >8 ------------------------\ndiff --git\n"
        self.assert_fails(self.run_commit(f"docs: add a rule\nThe reason.\n{diff}"), "empty line")
        for character in "#;":
            with self.subTest(character=character):
                self.assert_passes(
                    self.run_commit(
                        f"docs: add a rule\n# From Git\n{diff}".replace("#", character),
                        GIT_CONFIG_VALUE_0=character,
                    )
                )

    def test_locale(self):
        for locale in ("C", "en_US.UTF-8"):
            with self.subTest(locale=locale):
                self.assert_passes(self.run_script("title", THAI, LC_ALL=locale))
                self.assert_passes(self.run_commit(THAI, LC_ALL=locale))
                self.assert_fails(self.run_script("title", THAI + ".", LC_ALL=locale), THAI)

    def test_usage(self):
        for arguments in ((), ("title",), ("other", "docs: add a rule")):
            with self.subTest(arguments=arguments):
                self.assertEqual(self.run_script(*arguments).returncode, 2)


if __name__ == "__main__":
    unittest.main()
