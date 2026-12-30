"""Compare "Used by" in every file of docs/research/ with the links to that file.

The rule is in AGENTS.md, under Documents. What this cannot find is in COMMANDS.md.

People write the entries, because most of them also say what the research is used for, which no
command can know. So this only reports, and changes no file.

python scripts/check_used_by.py
"""

import posixpath
import re
import subprocess
import sys
from pathlib import Path
from typing import NamedTuple
from urllib.parse import unquote

RESEARCH = "docs/research/"
TEMPORARY = "docs/active-work/"  # Deleted before the merge, so nothing has to list these files
ROADMAP = "ROADMAP.md"

FENCE = re.compile(r"[\s>]*(?:(?:[-*+]|\d+[.)])\s+)?(`{3,}|~{3,})")
CODE = re.compile(r"(?<!`)(`+)(?!`)(.+?)(?<!`)\1(?!`)")
COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)
DEFINITION = re.compile(r" {0,3}\[([^\[\]]+)\]:\s*<?([^\s>]+)")
# `[text](path)`, `[text][name]`, `[name][]` and `[name]`
INLINE = re.compile(r"(?<!\\)\]\(\s*(?:<([^>]*)>|([^)\s]+))")
REFERENCE = re.compile(r"(?<!\\)\[([^\[\]]*)\](?:\[([^\[\]]*)\]|(?![\[(:]))")
ITEM = re.compile(r"(\s*)(?:[-*+]|\d+[.)])\s+")
STEP = re.compile(r"(?<![\w.])\d+\.\d+(?!\.?\w)")
# Only after the word, because an entry can hold other numbers, such as "Claude Opus 5.6"
STEPS = re.compile(r"\bsteps?\s+((?:(?:\s*,\s*|\s+)?(?:and\s+)?\d+\.\d+(?!\.?\w))+)", re.IGNORECASE)
PHASES = re.compile(r"\bphases?\s+((?:(?:\s*,\s*|\s+)?(?:and\s+)?\d+\b(?!\.\d))+)", re.IGNORECASE)


class Link(NamedTuple):
    line: int  # Starts at 0
    path: str  # From the root of the repository


def without_code(text: str) -> list[str]:
    """Return the lines, with code and comments blanked out so that no link in them counts."""
    lines = []
    fence = ""
    in_list, after_blank = False, True
    for line in text.split("\n"):
        # Four spaces make a block of code, but not in a list or in the middle of a paragraph
        if not fence and after_blank and not in_list and re.match(r" {0,3}\t| {4}", line):
            lines.append("")
            continue
        if line.strip() and not fence:
            in_list = bool(ITEM.match(line)) or (in_list and line[0].isspace())
        after_blank = not line.strip()
        match = FENCE.match(line)
        if fence:
            if match and match[1].startswith(fence) and not line[match.end() :].strip():
                fence = ""
            line = ""
        elif match and "`" not in line[match.end() :]:
            fence = match[1]
            line = ""
        # The words stay, because the name of a reference can hold code
        lines.append(CODE.sub(lambda code: re.sub(r"[\[\]()<>]", " ", code[0]), line))
    text = COMMENT.sub(lambda comment: "\n" * comment[0].count("\n"), "\n".join(lines))
    return text.split("\n")


def find_links(file: str, lines: list[str]) -> list[Link]:
    """Return every link to another file or folder of the repository."""

    def key(name: str) -> str:
        return " ".join(name.casefold().split())

    definitions = {key(m[1]): m[2] for line in lines if (m := DEFINITION.match(line))}
    links = []
    for number, line in enumerate(lines):
        targets = [m[1] or m[2] for m in INLINE.finditer(line)]
        if not DEFINITION.match(line):
            names = [key(m[2] or m[1]) for m in REFERENCE.finditer(line)]
            targets += [definitions[name] for name in names if name in definitions]
        for target in targets:
            path = unquote(re.split(r"[?#]", target)[0])
            if not path or re.match(r"[a-z][a-z0-9+.-]*:|//", target, re.IGNORECASE):
                continue
            folder = "" if path.startswith("/") else posixpath.dirname(file)
            path = posixpath.normpath(posixpath.join(folder, path.lstrip("/")))
            if path != file:
                links.append(Link(number, path))
    return links


def find_section(lines: list[str]) -> tuple[int, set[int]]:
    """Return how many sections "Used by" there are, and the numbers of the lines in them."""
    count, inside, numbers = 0, False, set()
    for number, line in enumerate(lines):
        if re.match(r"##?\s", line):
            inside = bool(re.fullmatch(r"## Used by\s*#*\s*", line))
            count += inside
        elif inside:
            numbers.add(number)
    return count, numbers


def find_steps(text: str) -> set[str]:
    """Return the steps and phases that a text names, such as "Step 4.5" and "Phase 8"."""
    text = re.sub(r"\]\([^)]*\)", "]", text)  # A path can hold numbers too
    steps = {
        f"Step {number}" for numbers in STEPS.findall(text) for number in STEP.findall(numbers)
    }
    for numbers in PHASES.findall(text):
        steps |= {f"Phase {number}" for number in re.findall(r"\d+", numbers)}
    if re.search(r"\ball steps\b", text, re.IGNORECASE):
        steps.add("all steps")
    return steps


def steps_of_lines(lines: list[str]) -> list[set[str] | None]:
    """Return the steps that each line of the roadmap belongs to.

    The set is empty outside notes and tables of steps. None means that a list item does not
    say its step in a way that this script can read.
    """
    result: list[set[str] | None] = []
    current: set[str] | None = set()
    for line in lines:
        item = ITEM.match(line)
        if item and not item[1]:
            label = re.match(r"\*\*([^*]+)\*\*", line[item.end() :])
            bare = {f"Step {number}" for number in STEP.findall(label[1])} if label else set()
            current = (bare | find_steps(label[1]) if label else set()) or None
        elif row := re.match(r"\|\s*(\d+(?:\.\d+)?)\s*\|", line):
            current = {f"{'Step' if '.' in row[1] else 'Phase'} {row[1]}"}
        elif line and not line[0].isspace():
            current = set()
        result.append(current)
    return result


def find_items(lines: list[str], section: set[int]) -> list[range]:
    """Return the lines of each list item in the section."""
    starts = [number for number in sorted(section) if ITEM.match(lines[number])]
    ends = [*starts, max(section, default=0) + 1][1:]
    return [range(start, end) for start, end in zip(starts, ends, strict=True)]


def join(names: set[str]) -> str:
    return ", ".join(sorted(names))


def path_from(file: str, to: str) -> str:
    return posixpath.relpath(to, posixpath.dirname(file) or ".")


def find_step_problems(research: str, expected: set[str], named: set[str]) -> list[str]:
    """Compare the steps that the entry for the roadmap names with those that hold a link."""
    problems = []
    start = f'{research}: the entry for {ROADMAP} under "Used by"'
    if missing := expected - named:
        problems.append(
            f"{start} does not name {join(missing)}, where {ROADMAP} links to this file. Add it."
        )
    if extra := named - expected:
        problems.append(
            f"{start} names {join(extra)}, where {ROADMAP} has no link to this file. If the text "
            "there relies on this research, add the link. Remove the name only if it does not."
        )
    return problems


def find_problems(files: dict[str, str]) -> list[str]:
    """Return every problem, each with how to repair it. `files` holds every Markdown file."""
    lines = {file: without_code(text) for file, text in files.items()}
    links = {file: find_links(file, lines[file]) for file in files}
    sections = {file: find_section(lines[file]) for file in files if file.startswith(RESEARCH)}
    steps = steps_of_lines(lines.get(ROADMAP, []))
    problems = []

    # For each research file, the files that link to it, with the numbers of the lines
    users: dict[str, dict[str, list[int]]] = {research: {} for research in sections}
    for file in files:
        _, section = sections.get(file, (0, set()))
        for link in links[file]:
            if link.path in users and link.line not in section:
                users[link.path].setdefault(file, []).append(link.line)

    for research, (count, section) in sections.items():
        if count != 1:
            problems.append(f'{research}: has {count} sections "## Used by". Write exactly one.')

        entries = [link for link in links[research] if link.line in section]
        listed = {entry.path for entry in entries}
        named = set()  # The steps in the entries for the roadmap
        for item in find_items(lines[research], section):
            paths = {entry.path for entry in entries if entry.line in item}
            if not paths:
                problems.append(
                    f'{research}:{item[0] + 1}: this item under "Used by" has no link to a file. '
                    "Link to the file that uses the research."
                )
            if ROADMAP in paths:
                named |= find_steps("\n".join(lines[research][number] for number in item))

        for file, numbers in users[research].items():
            expected = set()
            if file == ROADMAP:
                expected = set().union(*(steps[number] or set() for number in numbers))
            if file in listed:
                if file == ROADMAP:
                    problems += find_step_problems(research, expected, named)
            # The section is for finding the rules that rely on a fact, not other research
            elif not file.startswith((RESEARCH, TEMPORARY)):
                entry = f"[{file}]({path_from(research, file)})"
                if expected:
                    entry = f"{join(expected)} in {entry}"
                problems.append(
                    f'{research}: "Used by" does not list {file}, which links to this file in '
                    f"line {numbers[0] + 1}. Add: {entry}"
                )

        for line, file in dict.fromkeys(entries):
            # Settings and scripts often cannot hold such a link. Nor does this ask for one in
            # `.github/`, whose files are templates and workflows
            can_link_back = file.endswith(".md") and not file.startswith(".github/")
            if can_link_back and file not in users[research]:
                problems.append(
                    f'{research}:{line + 1}: "Used by" lists {file}, which has no link to this '
                    "file. If a text there relies on this research, add the link to it: "
                    f"[{research.removeprefix(RESEARCH)}]({path_from(file, research)}). "
                    "Remove the entry only if there is no such text."
                )

    for number in sorted({link.line for link in links.get(ROADMAP, []) if link.path in users}):
        if steps[number] is None:
            problems.append(
                f"{ROADMAP}:{number + 1}: this list item links to a research file, but does not "
                "start with its step or phase, such as `**4.5:**` or `**Phase 8:**`."
            )
    return problems


def read_files() -> dict[str, str]:
    """Return every Markdown file that Git does not ignore, also a new one."""
    result = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        stdout=subprocess.PIPE,
        encoding="utf-8",
        check=True,
    )
    paths = {name: Path(name) for name in result.stdout.split("\0") if name.endswith(".md")}
    return {
        name: path.read_text(encoding="utf-8")
        for name, path in sorted(paths.items())
        # A deleted file can still be in the list, and `CLAUDE.md` is only another name
        if path.exists() and not path.is_symlink()
    }


def main() -> int:
    if len(sys.argv) > 1:
        print(__doc__, file=sys.stderr)
        return 2
    try:
        files = read_files()
    except (OSError, UnicodeDecodeError, subprocess.CalledProcessError) as error:
        print(f'"Used by" was not checked: {error}', file=sys.stderr)
        return 2
    if not any(file.startswith(RESEARCH) for file in files):
        print(f'"Used by" was not checked: there is no file in {RESEARCH}', file=sys.stderr)
        return 2

    problems = find_problems(files)
    if not problems:
        return 0
    print(
        '"Used by" does not fit the links. The rule is in AGENTS.md, under Documents:\n',
        file=sys.stderr,
    )
    for problem in problems:
        print(f"- {problem}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
