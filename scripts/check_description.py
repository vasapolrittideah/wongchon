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

SECTIONS = ["Summary", "Tradeoffs", "Risks", "Verification"]
REQUIRED = ["Summary", "Verification"]
RESULTS = ["FAILED", "NOT TESTED", "PASSED"]
MAX_SENTENCES = 5
# Renovate writes its own description, and usually writes it again after someone corrects it.
# Another bot is checked until a person decides otherwise
EXEMPT = "renovate[bot]"

# From conventions/branches.md. A name from a tool, such as `claude/2-fixes`, holds no issue number
BRANCH = re.compile(r"(?:feat|fix|chore)/([0-9]+)(?:-.*)?")
FENCE = re.compile(r"\s*(?:[-*+]\s+)?(`{3,}|~{3,})")
CODE = re.compile(r"(?<!`)(`+)(?!`)(.+?)(?<!`)\1(?!`)")
COMMENT = re.compile(r"<!--.*?(?:-->|\Z)", re.DOTALL)
HEADING = re.compile(r" {0,3}(#{1,6})(?:\s+(.*?))?(?:\s+#+)?\s*")
RULE = re.compile(r"\s*([-*_])(?:\s*\1){2,}\s*")
BULLET = re.compile(r"[-*+](?:\s+(.*))?")
SENTENCE_END = re.compile(r"[.!?]+[)\]\"'*_”’]*(?:\s+|$)")
ABBREVIATION = re.compile(r"\b(?:e\.g|i\.e|vs)$", re.IGNORECASE)


def without_code(text: str) -> list[str]:
    """Return the lines, with an X in place of code, and without comments.

    The number of lines stays the same, so that a message can quote the original line.
    """
    lines = []
    fence = ""
    for line in text.split("\n"):
        match = FENCE.match(line)
        if fence:
            if match and match[1].startswith(fence) and not line[match.end() :].strip():
                fence = ""
            lines.append("")
        elif match and "`" not in line[match.end() :]:
            fence = match[1]
            lines.append("X")
        else:
            lines.append(CODE.sub("X", line))
    text = COMMENT.sub(lambda comment: "\n" * comment[0].count("\n"), "\n".join(lines))
    return text.split("\n")


def quote(line: str) -> str:
    """Return the start of a line for a message."""
    line = "".join(character for character in line.strip() if character.isprintable())
    return f'"{line[:60]}…"' if len(line) > 60 else f'"{line}"'


def count_sentences(text: str) -> int:
    """Count the sentences. When unsure, count fewer, because a false alarm blocks a merge."""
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


def find_sections(raw: list[str], lines: list[str]) -> tuple[dict[str, list[int]], list[str]]:
    """Return the numbers of the lines in each section, and the problems with the headings."""
    problems = []
    sections: dict[str, list[int]] = {}
    current: list[int] = []
    for number, line in enumerate(lines):
        heading = HEADING.fullmatch(line)
        if not heading:
            current.append(number)
            continue
        name = heading[2] or ""
        if name not in SECTIONS:
            # The lines below it stay in the section above, so that they are still checked
            problems.append(
                f"{quote(raw[number])} is not one of our headings. Use only {', '.join(SECTIONS)}. "
                "Move the text below it to one of them, or leave it out."
            )
            continue
        if heading[1] != "##":
            problems.append(f"Write `## {name}` in place of {quote(raw[number])}.")
        if name in sections:
            problems.append(f"Write `## {name}` only once.")
        current = sections.setdefault(name, [])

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
    raw, lines = text.split("\n"), without_code(text)
    problems = find_issue_problems(raw, lines, branch)
    sections, heading_problems = find_sections(raw, lines)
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
