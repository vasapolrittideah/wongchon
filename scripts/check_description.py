"""Check the format of a pull request description against conventions/pull-requests.md.

What this cannot find is in COMMANDS.md, under "In GitHub Actions".

python scripts/check_description.py event                   In GitHub Actions
python scripts/check_description.py file <file> <branch>    Before the pull request exists
"""

import json
import os
import re
import sys
from pathlib import Path
from typing import NamedTuple

SECTIONS = ["Summary", "Tradeoffs", "Risks", "Verification"]
REQUIRED = ["Summary", "Verification"]
RESULTS = ["FAILED", "NOT TESTED", "PASSED"]
MAX_SENTENCES = 5
# Renovate writes its own description, and usually writes it again after someone corrects it.
# Another bot is checked until a person decides otherwise
EXEMPT = "renovate[bot]"
# release-please writes the notes of a release there, and reads them from there after the merge
RELEASE_TOOL = "release-please--branches--"

# From conventions/branches.md. A name from a tool, such as `claude/2-fixes`, holds no issue number
BRANCH = re.compile(r"(?:feat|fix|chore)/([0-9]+)(?:-.*)?")
CODE = re.compile(r"(?<!`)(`+)(?!`)(.+?)(?<!`)\1(?!`)")
COMMENT = re.compile(r"<!--.*?-->")

# The parts of Markdown that decide what is a heading, from https://spec.commonmark.org/0.31.2/
QUOTE = re.compile(r" {0,3}> ?")
ITEM = re.compile(r" {0,3}(?:[-*+]|(\d{1,9})[.)])(?: {1,4}(?=\S)| (?= )|$)")
FENCE = re.compile(r" {0,3}(`{3,}(?!.*`)|~{3,}).*")
HEADING = re.compile(r" {0,3}(#{1,6})(?:\s+(.*?))?(?:\s+#+)?\s*")
UNDERLINE = re.compile(r" {0,3}(?:=+|-+)\s*")
RULE = re.compile(r" {0,3}([-*_])(?:\s*\1){2,}\s*")
TABLE = re.compile(r"(?=.*[|:]) {0,3}\|?\s*:?-+:?\s*(?:\|\s*:?-+:?\s*)*\|?\s*")
LINK_TARGET = re.compile(r" {0,3}\[[^\]]+\]:\s*\S.*")
RAW_HTML = re.compile(r" {0,3}<(?:pre|script|style|textarea)(?:[\s>]|$)", re.IGNORECASE)
RAW_HTML_END = re.compile(r"</(?:pre|script|style|textarea)>", re.IGNORECASE)
HTML = re.compile(
    r" {0,3}</?(?:blockquote|center|dd|details|div|dl|dt|figcaption|figure|h[1-6]|hr|iframe|li|ol|p|"
    r"section|summary|table|tbody|td|tfoot|th|thead|tr|ul)(?:[\s>]|/>|$)",
    re.IGNORECASE,
)
# Such a line starts HTML only if no text stands directly above it
HTML_TAG = re.compile(r" {0,3}</?[a-z][a-z0-9-]*(?:\s[^<>]*)?/?>\s*", re.IGNORECASE)
HTML_HEADING = re.compile(r"<h[1-6]\b", re.IGNORECASE)
BULLET = re.compile(r"[-*+](?:\s+(.*))?")
SENTENCE_END = re.compile(r"(?<![.!?])[.!?]+[)\]\"'*_”’]*(?:\s+|$)")
# Also a single letter, as in "U.S." and "e.g."
ABBREVIATION = re.compile(r"\b(?:[a-z]|approx|cf|dr|etc|fig|mr|mrs|ms|no|vs)$", re.IGNORECASE)


class Heading(NamedTuple):
    name: str
    marks: str  # "##" at the left edge, "---" for a line below the text, or empty for any other


def enter(line: str, containers: list[int]) -> tuple[int, str]:
    """Return how many of the open quotes and list items hold this line, and the text inside them.

    A list item is the width of its marker, such as 2 for "- ", and a quote is 0.
    """
    for depth, width in enumerate(containers):
        if width:
            if line[:width].strip():
                return depth, line
            line = line[width:]
        else:
            mark = QUOTE.match(line)
            if not mark:
                return depth, line
            line = line[mark.end() :]
    return len(containers), line


def count_cells(row: str) -> int:
    return len(re.findall(r"(?<!\\)\|", row.strip().strip("|"))) + 1


def read_markdown(text: str) -> tuple[list[str], dict[int, Heading]]:
    """Return the lines without code and comments, and the headings by the number of their line.

    The word CODE takes the place of code. The number of lines stays the same, so that a message
    can quote the original line.
    """
    lines: list[str] = []
    headings: dict[int, Heading] = {}
    containers: list[int] = []  # The open quotes and list items, see enter()
    paragraph = None  # The number of the first line of the open paragraph
    above = ""  # The line above, if it belongs to that paragraph
    in_table = False
    end = None  # What ends the open block of code, comment or HTML
    hidden = False  # Whether the lines of that block are left out
    for number, line in enumerate(text.expandtabs(4).split("\n")):
        depth, rest = enter(line, containers)
        inside = depth == len(containers)
        if end and inside:
            if end.search(rest):
                end = None
            lines.append("" if hidden else line)
            continue
        end = None
        lines.append(COMMENT.sub("", CODE.sub("CODE", line)))
        if not rest.strip():
            containers = containers[:depth]
            paragraph, in_table = None, False
            continue

        if paragraph is not None and inside and UNDERLINE.fullmatch(rest):
            marks = "---" if "-" in rest else ""
            headings[paragraph] = Heading(lines[paragraph].strip(), marks)
            paragraph = None
            continue
        is_table = TABLE.fullmatch(rest) and count_cells(above) == count_cells(rest)
        if paragraph is not None and inside and is_table:
            paragraph, in_table = None, True
            continue

        # Open the quotes and list items that start on this line
        opened: list[int] = []
        while not RULE.fullmatch(rest):
            item = ITEM.match(rest)
            if mark := QUOTE.match(rest):
                opened.append(0)
                rest = rest[mark.end() :]
            elif (
                item
                and (
                    paragraph is None
                    or not inside
                    or opened
                    # Directly below text, only these start a list
                    or (item[1] in (None, "1") and rest[item.end() :])
                )
            ):
                opened.append(item.end() + (not item[0].endswith(" ")))
                rest = rest[item.end() :]
            else:
                break

        code, heading = FENCE.fullmatch(rest), HEADING.fullmatch(rest)
        text_above = paragraph is not None and not opened
        html = HTML.match(rest) or (not (text_above and inside) and HTML_TAG.fullmatch(rest))
        raw, comment = RAW_HTML.match(rest), re.match(r" {0,3}<!--", rest)
        if not (opened or code or heading or html or raw or comment or RULE.fullmatch(rest)):
            if text_above:
                above = rest  # The paragraph goes on, also with less indentation
                continue
            if in_table and inside:
                continue
        paragraph, in_table = None, False
        containers = containers[:depth] + opened
        if code:
            end, hidden = re.compile(rf"^ {{0,3}}{code[1]}{code[1][0]}*\s*$"), True
            lines[-1] = line[: len(line) - len(rest)] + "CODE"
        elif comment or raw:
            end, hidden = re.compile("-->") if comment else RAW_HTML_END, True
            if end.search(rest):
                end = None
            else:
                lines[-1] = line[: len(line) - len(rest)]
        elif html:
            end, hidden = re.compile(r"^\s*$"), False
        elif heading:
            headings[number] = Heading(heading[2] or "", "" if containers else heading[1])
        elif rest.startswith("    "):
            lines[-1] = line[: len(line) - len(rest)] + "CODE"
        elif rest.strip() and not (RULE.fullmatch(rest) or LINK_TARGET.fullmatch(rest)):
            paragraph, above = number, rest
    for number, line in enumerate(lines):
        if HTML_HEADING.search(line):
            headings.setdefault(number, Heading(line.strip(), ""))
    return lines, dict(sorted(headings.items()))


def quote(line: str) -> str:
    """Return the start of a line for a message."""
    line = "".join(character for character in line.strip() if character.isprintable())
    line = line.replace("##[", "## [")  # GitHub's runner reads `##[error]` as a command
    return f'"{line[:60]}…"' if len(line) > 60 else f'"{line}"'


def count_sentences(text: str) -> int:
    """Count the sentences. When unsure, count fewer, because a false alarm blocks a merge.

    An abbreviation that is not in ABBREVIATION can still count as an end.
    """
    text = re.sub(r"\]\([^)]*\)", "]", text)
    text = re.sub(r"^\s*\d+[.)]\s+", "", text, flags=re.MULTILINE).strip()
    count = 0
    for end in SENTENCE_END.finditer(text):
        next_character = text[end.end() : end.end() + 1]
        if not next_character.islower() and not ABBREVIATION.search(text[: end.start()]):
            count += 1
    return count


def find_issue_problems(raw: list[str], lines: list[str], branch: str) -> list[str]:
    """Check the line with the issue."""
    problems = []
    first = raw[0].rstrip()
    if issue := BRANCH.fullmatch(branch):
        if first != f"Closes #{issue[1]}":
            problems.append(
                f"Write `Closes #{issue[1]}` on the first line, and nothing else there, because "
                f"the branch is for that issue. The line is now {quote(first)}."
            )
    elif re.match(r"\s*closes\b", first, re.IGNORECASE) and not re.fullmatch(
        r"Closes #[0-9]+", first
    ):
        problems.append(
            "Write only `Closes #` and the number of the issue on the first line, such as "
            "`Closes #42`. Remove the line if the work needs no issue."
        )
    for number, line in enumerate(lines[1:], start=1):
        if re.match(r"\s*closes\s+#", line, re.IGNORECASE):
            problems.append(
                f"`Closes` belongs only on the first line. Remove {quote(raw[number])} from line "
                f"{number + 1}."
            )
    return problems


def find_sections(
    raw: list[str], headings: dict[int, Heading]
) -> tuple[dict[str, list[int]], list[str]]:
    """Return the numbers of the lines in each section, and the problems with the headings."""
    problems = []
    sections: dict[str, list[int]] = {}
    current: list[int] = []
    allowed = ", ".join(f"`## {name}`" for name in SECTIONS)
    for number, line in enumerate(raw):
        heading = headings.get(number)
        if not heading:
            current.append(number)
            continue
        if heading.name not in SECTIONS or not heading.marks.startswith("#"):
            # The lines below it stay in the section above, so that they are still checked
            problem = (
                f"{quote(line)} is a heading, but not one of ours. Use only {allowed}, at the left "
                "edge. Move the text below it to one of them, or leave it out."
            )
            if heading.marks == "---":
                problem += " If you want a line and not a heading, leave a line empty above it."
            problems.append(problem)
            continue
        if heading.marks != "##":
            problems.append(f"Write `## {heading.name}` in place of {quote(line)}.")
        if heading.name in sections:
            problems.append(f"Write `## {heading.name}` only once.")
        current = sections.setdefault(heading.name, [])

    if list(sections) != [name for name in SECTIONS if name in sections]:
        problems.append(f"Put the sections in this order: {', '.join(SECTIONS)}.")
    problems += [f"Add the section `## {name}`." for name in REQUIRED if name not in sections]
    return sections, problems


def find_result_problems(raw: list[str], lines: list[str], section: list[int]) -> list[str]:
    """Check the bullets under Verification."""
    problems = []
    results = []
    count = 0
    words = ", ".join(f"`{word}:`" for word in RESULTS)
    for number in section:
        bullet = BULLET.fullmatch(lines[number])
        if not bullet or RULE.fullmatch(lines[number]):
            continue
        count += 1
        result = re.match(rf"({'|'.join(RESULTS)}):\s*(.*)", bullet[1] or "")
        if not result:
            problems.append(
                f"Start each bullet under Verification with {words}. This one does not: "
                f"{quote(raw[number])}."
            )
            continue
        results.append(RESULTS.index(result[1]))
        if not result[2].strip():
            problems.append(f"Say what you did and saw after `{result[1]}:` under Verification.")
    if not count:
        problems.append(f"Add a bullet under Verification that starts with {words}.")
    if results != sorted(results):
        problems.append(f"Put the bullets under Verification in this order: {', '.join(RESULTS)}.")
    return problems


def find_problems(description: str, branch: str) -> list[str]:
    """Return every problem, each with how to fix it."""
    text = description.replace("\r\n", "\n")  # GitHub's website sends these
    raw = text.split("\n")
    lines, headings = read_markdown(text)
    problems = find_issue_problems(raw, lines, branch)
    sections, heading_problems = find_sections(raw, headings)
    problems += heading_problems
    for name, section in sections.items():
        content = "\n".join(lines[number] for number in section)
        if name == "Verification":
            problems += find_result_problems(raw, lines, section)
        elif not content.strip():
            advice = "Write it" if name in REQUIRED else "Write it, or remove its heading"
            problems.append(f"The section {name} is empty. {advice}.")
        elif name == "Summary" and (count := count_sentences(content)) > MAX_SENTENCES:
            problems.append(
                f"Use at most {MAX_SENTENCES} sentences in Summary. This has {count}. An "
                "abbreviation with a full stop can count as an end, so write it out."
            )
    return problems


def read_event() -> tuple[str, str, str]:
    """Return the description, the branch and the author from the event of GitHub Actions.

    A long description in Thai would not fit in an environment variable, unlike a title.
    """
    event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text(encoding="utf-8"))
    pull_request = event["pull_request"]
    description = pull_request["body"]
    if description is None:  # GitHub sends this for an empty one
        description = ""
    values = description, pull_request["head"]["ref"], pull_request["user"]["login"]
    if not all(isinstance(value, str) for value in values):
        raise TypeError("a value in the event is not a text")
    return values


def main() -> int:
    author = ""
    try:
        match sys.argv[1:]:
            case ["event"]:
                description, branch, author = read_event()
            case ["file", path, branch]:
                description = Path(path).read_text(encoding="utf-8")
            case _:
                print(__doc__, file=sys.stderr)
                return 2
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"The description was not checked: {error!r}", file=sys.stderr)
        return 2

    if author == EXEMPT:
        print(f"The description was not checked, because {EXEMPT} wrote it.")
        return 0
    if branch.startswith(RELEASE_TOOL):
        print("The description was not checked, because release-please wrote it.")
        return 0
    problems = find_problems(description, branch)
    if not problems:
        return 0
    print("This description does not follow conventions/pull-requests.md:\n", file=sys.stderr)
    for problem in problems:
        print(f"- {problem}", file=sys.stderr)
    if author:
        print(
            "\nEdit the description on GitHub, which starts a new run. Do not start this run "
            "again, because it would read the old description.",
            file=sys.stderr,
        )
    return 1


if __name__ == "__main__":
    sys.exit(main())
