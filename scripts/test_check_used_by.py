"""Tests for check_used_by.py. Run them with `mise run test`."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from check_used_by import find_problems, find_steps

SCRIPT = Path(__file__).with_name("check_used_by.py")
RESEARCH = "docs/research/agents/memory.md"
OTHER = "docs/research/tooling/linters.md"
RULE = "conventions/tests.md"
LINK = "See [memory](../docs/research/agents/memory.md)."


def research(*entries, body="# Memory"):
    return f"{body}\n\n## Used by\n\n" + "\n".join(entries) + "\n"


def entry(file, words=""):
    return f"- {words}[{file}](../../../{file})"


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

    def test_entry_and_link_fit(self):
        self.assert_ok({RESEARCH: research(entry(RULE)), RULE: LINK})
        self.assert_ok({RESEARCH: research(entry(RULE + "#names", "The rule in ")), RULE: LINK})

    def test_one_section(self):
        self.assert_problem({RESEARCH: "# Memory"}, RESEARCH, "has 0 sections")
        self.assert_problem({RESEARCH: "# Memory\n\n### Used by"}, "has 0 sections")
        self.assert_problem({RESEARCH: research() + research()}, "has 2 sections")

    def test_section_ends_at_the_next_heading(self):
        text = research(entry(RULE)) + "\n## Sources\n\n- No link\n"
        self.assert_ok({RESEARCH: text, RULE: LINK})

    def test_nothing_uses_the_file(self):
        self.assert_ok({RESEARCH: research("No file uses this yet.")})

    def test_missing_entry(self):
        self.assert_problem(
            {RESEARCH: research(), RULE: f"# Tests\n\n{LINK}"},
            RESEARCH,
            f"does not list {RULE}",
            "in line 3",
            f"[{RULE}](../../../{RULE})",
        )
        # A template cannot link back, but has to be listed if it does link
        template = ".github/pull_request_template.md"
        self.assert_problem({RESEARCH: research(), template: LINK}, f"does not list {template}")

    def test_files_that_need_no_entry(self):
        self.assert_ok(
            {
                RESEARCH: research(),
                OTHER: research(body="[memory](../agents/memory.md)"),
                "docs/active-work/42-a/spec.md": "[memory](../../research/agents/memory.md)",
            }
        )

    def test_entry_without_a_link_back(self):
        self.assert_problem(
            {RESEARCH: research(entry(RULE)), RULE: "# Tests"},
            f"{RESEARCH}:5",
            f"lists {RULE}",
            "[agents/memory.md](../docs/research/agents/memory.md)",
            "Remove the entry only if there is no such text",
        )

    def test_files_that_need_no_link_back(self):
        self.assert_ok(
            {
                RESEARCH: research(
                    entry("biome.json"),
                    entry(".github/ISSUE_TEMPLATE/"),
                    entry(".github/pull_request_template.md"),
                ),
                ".github/pull_request_template.md": "## Verification",
            }
        )

    def test_research_file_that_is_listed(self):
        files = {RESEARCH: research("- [linters](../tooling/linters.md)"), OTHER: research()}
        self.assert_problem(files, f"lists {OTHER}")
        # The link back does not count if it is itself an entry
        both = files | {OTHER: research("- [memory](../agents/memory.md)")}
        self.assertEqual(len(find_problems(both)), 2)
        files[OTHER] = research(body="[memory](../agents/memory.md)")
        self.assert_ok(files)

    def test_item_without_a_link(self):
        for item in ("- The rule in `conventions/tests.md`", "- [Studies](https://example.com)"):
            with self.subTest(item=item):
                self.assert_problem({RESEARCH: research(item)}, f"{RESEARCH}:5", "has no link")

    def test_every_problem_is_reported(self):
        files = {
            RESEARCH: research(entry("conventions/labels.md"), "- Nothing"),
            OTHER: "# Linters",
            RULE: LINK,
            "conventions/labels.md": "# Labels",
        }
        self.assertEqual(len(find_problems(files)), 4)


class RoadmapTest(unittest.TestCase):
    """The steps and phases in the entry for `ROADMAP.md`."""

    LINK = "[memory](docs/research/agents/memory.md)"

    def problems(self, roadmap, words):
        entries = [entry("ROADMAP.md", words)] if words is not None else []
        return find_problems({RESEARCH: research(*entries), "ROADMAP.md": roadmap})

    def test_steps_fit(self):
        for roadmap, words in (
            (f"- **4.5:** decide. See {self.LINK}.", "The note for Step 4.5 in "),
            (f"- **Phase 8:** see {self.LINK}.", "The note for Phase 8 in "),
            (f"- **All steps:** see {self.LINK}.", "The note for all steps in "),
            (f"- **4.5:** a {self.LINK}\n- **6.2:** b {self.LINK}", "Steps 4.5 and 6.2 in "),
            (f"- **4.7:** build these:\n  1. {self.LINK}", "The note for Step 4.7 in "),
            (f"- **4.7:** build this.\n\n  {self.LINK}", "The note for Step 4.7 in "),
            (f"| Step | Topic |\n|---|---|\n| 2.1 | {self.LINK} |", "Step 2.1 in "),
            (f"| Phase | Goal |\n|---|---|\n| 7 | {self.LINK} |", "Phase 7 in "),
            # Outside a note and a table of steps, the file is enough
            (f"- **4.5:** decide.\n\n## Other\n\n{self.LINK}", ""),
            (f"| Document | When |\n|---|---|\n| {self.LINK} | Later |", "The list in "),
        ):
            with self.subTest(roadmap=roadmap):
                self.assertEqual(self.problems(roadmap, words), [])

    def test_other_numbers_in_an_entry(self):
        roadmap = f"- **4.5:** see {self.LINK}.\n- **5.6:** decide."
        for words in (
            "The note for Step 4.5 on Claude Opus 5.6 in ",
            "On Python 3.14 and 29.2%, the note for Step 4.5 in ",
            "The note for step 4.5, which quotes 5.6 points, in ",
        ):
            with self.subTest(words=words):
                self.assertEqual(self.problems(roadmap, words), [])

    def test_step_is_missing(self):
        roadmap = f"- **4.5:** a {self.LINK}\n- **Phase 7:** b {self.LINK}"
        (problem,) = self.problems(roadmap, "The note for Step 4.5 in ")
        self.assertIn("does not name Phase 7", problem)
        (problem,) = self.problems(roadmap, None)
        self.assertIn("Add: Phase 7, Step 4.5 in [ROADMAP.md](../../../ROADMAP.md)", problem)

    def test_step_has_no_link(self):
        roadmap = f"- **4.1:** decide.\n- **4.5:** see {self.LINK}."
        (problem,) = self.problems(roadmap, "The notes for steps 4.1 and 4.5 in ")
        self.assertIn("names Step 4.1, where ROADMAP.md has no link", problem)

    def test_note_without_a_step_that_can_be_read(self):
        for note in (f"- See {self.LINK}.", f"- **Later:** {self.LINK}", f"- 4.5: {self.LINK}"):
            with self.subTest(note=note):
                (problem,) = self.problems(f"# Roadmap\n\n{note}", "")
                self.assertIn("ROADMAP.md:3: this list item links to a research file", problem)

    def test_find_steps(self):
        for text, steps in (
            (
                "steps 4.4, 4.5 and 5.3, and Phase 8.",
                {"Step 4.4", "Step 4.5", "Step 5.3", "Phase 8"},
            ),
            ("Phases 7, 8 and 9", {"Phase 7", "Phase 8", "Phase 9"}),
            ("Phase 7 and Step 4.5, on Opus 5.6", {"Phase 7", "Step 4.5"}),
            ("Phase 7 and 4.5", {"Phase 7"}),
            ("Version 1.2.3 of 2026-12-30, v4.5", set()),
            ("[the note](notes-4.5.md)", set()),
        ):
            with self.subTest(text=text):
                self.assertEqual(find_steps(text), steps)


class LinkTest(unittest.TestCase):
    """What counts as a link."""

    def assert_links(self, expected, *texts):
        for text in texts:
            with self.subTest(text=text):
                self.assertEqual(
                    find_problems({RESEARCH: research(entry(RULE)), RULE: text}) == [], expected
                )

    def test_links(self):
        path = "../docs/research/agents/memory.md"
        self.assert_links(
            True,
            f"[a]({path}#sources)",
            f"[`a`]({path}) and `b`",
            f'[a](<{path}> "Title")',
            "[a](/docs/research/agents/memory.md)",
            f"[a][Name]\n\n[name]: {path}",
            f"[name][]\n\n[name]: {path}",
            f"See [`name`].\n\n[`name`]: {path}",
            f"```text\ncode\n```\n\n[a]({path})",
            f"| a | [b]({path}) |",
            f"Text that goes on\n    [a]({path})",
            f"- Item\n\n    [a]({path})",
            f"1. Item\n   - Nested\n\n     [a]({path})",
        )

    def test_not_links(self):
        path = "../docs/research/agents/memory.md"
        self.assert_links(
            False,
            path,
            f"`[a]({path})`",
            f"``[a]({path}) ` ``",
            f"```markdown\n[a]({path})\n```",
            f"Example:\n\n    [a]({path})\n\n    [b]({path})",
            f"\t[a]({path})",
            f"- Item\n\nText\n\n    [a]({path})",
            f"- Item\n\n  ~~~~\n  ~~~\n  [a]({path})\n  ~~~~",
            f"<!-- one\n[a]({path}) -->",
            f"[a]: {path}",
            f"[a](https://example.com/{path})",
            "[a](../docs/research/agents/other.md)",
        )


class CommandTest(unittest.TestCase):
    """The script as `mise run lint` runs it."""

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        # A Git hook sets variables such as GIT_DIR, which would lead Git to this repository
        self.env = {name: v for name, v in os.environ.items() if not name.startswith("GIT_")}

    def git(self, *arguments):
        subprocess.run(["git", *arguments], cwd=self.folder, env=self.env, check=True)

    def write(self, file, text):
        path = self.folder / file
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def assert_result(self, code, text):
        result = subprocess.run(
            [sys.executable, SCRIPT],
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

    def test_clean_and_broken(self):
        self.git("init", "--quiet")
        self.write(RESEARCH, research(entry(RULE)))
        self.write(RULE, LINK)
        self.assert_result(0, "")
        self.write("conventions/ทดสอบ.md", LINK)
        self.assert_result(1, "does not list conventions/ทดสอบ.md")

    def test_files_that_do_not_count(self):
        self.git("init", "--quiet")
        self.write(RESEARCH, research(entry("AGENTS.md")))
        self.write("AGENTS.md", "[memory](docs/research/agents/memory.md)")
        (self.folder / "CLAUDE.md").symlink_to("AGENTS.md")
        self.write(".gitignore", "ignored.md\n")
        self.write("ignored.md", "[memory](docs/research/agents/memory.md)")
        self.write("deleted.md", "[memory](docs/research/agents/memory.md)")
        self.git("add", ".")
        (self.folder / "deleted.md").unlink()
        self.assert_result(0, "")

    def test_cannot_check(self):
        self.write(RESEARCH, research())
        self.assert_result(2, "was not checked")  # Not a Git repository
        self.git("init", "--quiet")
        self.assert_result(0, "")
        (self.folder / RESEARCH).write_bytes(b"\xff")
        self.assert_result(2, "was not checked")
        (self.folder / RESEARCH).unlink()
        self.assert_result(2, "there is no file in docs/research/")


if __name__ == "__main__":
    unittest.main()
