"""Tests for scan_secrets.py. Run them with `mise run test`.

Every secret here is made up while the tests run, so that none is saved in this repository.
"""

import hashlib
import os
import secrets
import string
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("scan_secrets.py")


def make_token() -> str:
    """Return a made-up value that looks like a GitHub token."""
    return "ghp_" + "".join(secrets.choice(string.ascii_letters + string.digits) for _ in range(36))


class ScanTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        # Git sets GIT_* in a hook, which would point these tests at the real repository
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        self.env |= {"GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_SYSTEM": os.devnull}
        # Nothing can leave the computer, even if a change to the script turns on validation
        self.env |= {"HTTPS_PROXY": "http://127.0.0.1:9", "HTTP_PROXY": "http://127.0.0.1:9"}
        self.token = make_token()
        self.git("init", "--quiet", "--initial-branch=main")
        self.git("config", "user.name", "Test")
        self.git("config", "user.email", "test@example.com")
        self.commit("docs: start")

    def git(self, *args):
        subprocess.run(["git", *args], cwd=self.folder, env=self.env, check=True)

    def write(self, name, text):
        (self.folder / name).write_text(text, encoding="utf-8")

    def commit(self, message):
        self.git("add", "--all")
        self.git("commit", "--quiet", "--allow-empty", "--message", message)

    def scan(self, *args, **env):
        return subprocess.run(
            [sys.executable, SCRIPT, *args],
            cwd=self.folder,
            env=self.env | env,
            capture_output=True,
            encoding="utf-8",
            check=False,
        )

    def scan_commit(self, message="docs: add a file\n", **env):
        path = self.folder / ".git" / "COMMIT_EDITMSG"
        path.write_text(message, encoding="utf-8")
        return self.scan("commit", str(path), **env)

    def assert_clean(self, result):
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def assert_found(self, result):
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 1, output)
        self.assertIn("github-pat", output)
        self.assertIn("conventions/secrets.md", output)
        self.assertNotIn(self.token, output)


class CommitTest(ScanTest):
    def test_clean(self):
        self.assert_clean(self.scan_commit())
        self.write("a.txt", "nothing to see\n")
        self.git("add", "a.txt")
        self.assert_clean(self.scan_commit())

    def test_staged_secret(self):
        self.write("a.txt", f"token = {self.token}\n")
        self.git("add", "a.txt")
        result = self.scan_commit()
        self.assert_found(result)
        self.assertIn("a.txt", result.stdout + result.stderr)

    def test_only_staged_changes_count(self):
        self.write("a.txt", "staged\n")
        self.git("add", "a.txt")
        self.write("a.txt", f"staged\ntoken = {self.token}\n")
        self.assert_clean(self.scan_commit())

    def test_file_that_git_treats_as_binary(self):
        self.write("a.dat", f"\0\ntoken = {self.token}\n")
        self.git("add", "a.dat")
        self.assert_found(self.scan_commit())

    def test_personal_git_settings(self):
        self.git("config", "diff.noprefix", "true")
        self.git("config", "color.ui", "always")
        (self.folder / "folder").mkdir()
        self.write("folder/a.txt", f"token = {self.token}\n")
        self.git("add", "folder/a.txt")
        result = self.scan_commit()
        self.assert_found(result)
        self.assertIn("folder/a.txt", result.stdout + result.stderr)

    def test_personal_programs_for_diffs(self):
        # Both settings replace the changes that `git diff` shows with the output of a program
        self.write("a.txt", f"token = {self.token}\n")
        self.git("add", "a.txt")
        self.git("config", "diff.external", "true")
        self.assert_found(self.scan_commit())
        self.git("config", "--unset", "diff.external")
        self.git("config", "diff.hidden.textconv", "true")
        (self.folder / ".git" / "info").mkdir(exist_ok=True)
        self.write(".git/info/attributes", "*.txt diff=hidden\n")
        self.assert_found(self.scan_commit())

    def test_secret_in_message(self):
        self.assert_found(self.scan_commit(f"docs: add a file\n\ntoken = {self.token}\n"))

    def test_removing_a_secret(self):
        self.write("a.txt", f"token = {self.token}\n")
        self.commit("docs: add a file")
        self.git("rm", "--quiet", "a.txt")
        # `git commit -v` shows the removed line below the scissors line
        scissors = "# ------------------------ >8 ------------------------"
        message = f"docs: remove a file\n{scissors}\n-token = {self.token}\n"
        self.assert_clean(self.scan_commit(message))

    def test_personal_betterleaks_settings(self):
        self.write("a.txt", f"token = {self.token}\n")
        self.git("add", "a.txt")
        fingerprint = hashlib.sha256(self.token.encode()).hexdigest()
        (self.folder / ".git" / "ignore").write_text(fingerprint + "\n")
        for name, value in {
            "BETTERLEAKS_VALIDATE": "true",
            "BETTERLEAKS_ANALYZE": "true",
            "BETTERLEAKS_IGNORE_FILE": ".git/ignore",
        }.items():
            with self.subTest(name=name):
                result = self.scan_commit(**{name: value})
                self.assert_found(result)
                # betterleaks prints a status only for a secret that it tried to test
                self.assertNotIn("status", result.stdout + result.stderr)

    def test_git_fails(self):
        with tempfile.TemporaryDirectory() as folder:
            message = Path(folder, "message")
            message.write_text("docs: add a file\n")
            result = self.scan("commit", str(message), GIT_DIR=folder)
        self.assertNotEqual(result.returncode, 0)


class HistoryTest(ScanTest):
    def test_clean(self):
        self.assert_clean(self.scan("history"))

    def test_secret_that_a_later_commit_removed(self):
        self.write("a.txt", f"token = {self.token}\n")
        self.commit("docs: add a file")
        self.write("a.txt", "nothing to see\n")
        self.commit("docs: change a file")
        self.assert_found(self.scan("history", "HEAD~2..HEAD"))
        self.assert_found(self.scan("history"))
        self.assert_clean(self.scan("history", "HEAD~1..HEAD"))

    def test_secret_added_in_a_merge(self):
        self.git("switch", "--quiet", "--create", "side")
        self.commit("docs: change the side")
        self.git("switch", "--quiet", "main")
        self.git("merge", "--quiet", "--no-ff", "--no-commit", "side")
        self.write("a.txt", f"token = {self.token}\n")
        self.commit("Merge branch 'side'")
        self.assert_found(self.scan("history", "HEAD^1..HEAD"))

    def test_secret_in_message(self):
        self.commit(f"docs: change nothing\n\ntoken = {self.token}")
        self.assert_found(self.scan("history", "HEAD~1..HEAD"))

    def test_unknown_commit(self):
        self.assertEqual(self.scan("history", "missing..HEAD").returncode, 1)


class OptionsTest(ScanTest):
    def test_every_scan_hides_the_value_and_never_tests_it(self):
        # The other tests cannot see a missing `--validate=false`, because it is also the default
        program = self.folder / "bin" / "betterleaks"
        program.parent.mkdir()
        program.write_text(f"#!{sys.executable}\nimport sys\nprint(*sys.argv[1:])\n")
        program.chmod(0o755)
        path = f"{program.parent}{os.pathsep}{self.env['PATH']}"
        for result, scans in (
            (self.scan_commit(PATH=path), 2),
            (self.scan("history", PATH=path), 1),
        ):
            commands = result.stdout.splitlines()
            self.assertEqual(len(commands), scans, result.stdout + result.stderr)
            for command in commands:
                with self.subTest(command=command):
                    for option in ("--redact", "--validate=false", "--analyze=false"):
                        self.assertIn(option, command.split())


class FalseAlarmTest(ScanTest):
    def test_comment_on_the_line(self):
        self.write("a.txt", f"token = {self.token}  # betterleaks:allow\n")
        self.git("add", "a.txt")
        self.assert_clean(self.scan_commit())

    def test_ignore_file(self):
        self.write("a.txt", f"token = {self.token}\n")
        self.commit("docs: add a file")
        fingerprint = hashlib.sha256(self.token.encode()).hexdigest()
        self.write(".betterleaksignore", f"# A made-up token\n{fingerprint}\n")
        self.assert_clean(self.scan("history"))
        self.write("b.txt", f"token = {make_token()}\n")
        self.git("add", "b.txt")
        self.assert_found(self.scan_commit())


class ArgumentsTest(ScanTest):
    def test_wrong_arguments(self):
        for args in ([], ["commit"], ["history", "a", "b"], ["other"]):
            with self.subTest(args=args):
                self.assertEqual(self.scan(*args).returncode, 2)


if __name__ == "__main__":
    unittest.main()
