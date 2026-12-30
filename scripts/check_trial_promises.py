"""Find rules that the trial project will test, but that have no note for Step 6.2 in ROADMAP.md.

The rule is in docs/principles.md, under principle 6. What this cannot find is in COMMANDS.md.

python scripts/check_trial_promises.py
"""

import re
import subprocess
import sys

from check_used_by import (
    CODE,
    RESEARCH,
    ROADMAP,
    TEMPORARY,
    find_links,
    read_files,
    steps_of_lines,
    without_code,
)

STEP = "Step 6.2"
# Exactly these words, so that a sentence that only mentions the trial project does not count
PROMISE = re.compile(r"\bthe\s+trial\s+project\s+will\s+test\b", re.IGNORECASE)


def find_promises(text: str) -> list[int]:
    """Return the number of each line on which a promise starts. The first line is 1."""
    # Something has to stay in place of the code, or the words around it would join up
    text = "\n".join(CODE.sub("``", line) for line in without_code(text))
    starts = [match.start() for match in PROMISE.finditer(text)]
    return list(dict.fromkeys(text.count("\n", 0, start) + 1 for start in starts))


def find_noted(roadmap: str) -> set[str]:
    """Return every file that a note for the step links to."""
    lines = without_code(roadmap)
    steps = steps_of_lines(lines)
    return {
        link.path
        for link in find_links(ROADMAP, lines)
        # The table of steps names the step too, but a row in it is no note
        if STEP in (steps[link.line] or set()) and not lines[link.line].startswith("|")
    }


def find_problems(files: dict[str, str]) -> list[str]:
    """Return every problem, each with how to repair it. `files` holds every Markdown file."""
    noted = find_noted(files.get(ROADMAP, ""))
    return [
        f"{file}:{line}: says that the trial project will test something, but no note for {STEP} "
        f"in {ROADMAP} links to this file. Add one that says what to count, such as: "
        f"- **{STEP.removeprefix('Step ')}:** test [the rule]({file}). Count how often …"
        for file, text in files.items()
        if file != ROADMAP and file not in noted and not file.startswith((RESEARCH, TEMPORARY))
        for line in find_promises(text)
    ]


def main() -> int:
    if len(sys.argv) > 1:
        print(__doc__, file=sys.stderr)
        return 2
    try:
        files = read_files()
    except (OSError, UnicodeDecodeError, subprocess.CalledProcessError) as error:
        print(f"Promised tests were not checked: {error}", file=sys.stderr)
        return 2
    if ROADMAP not in files:
        print(f"Promised tests were not checked: there is no {ROADMAP}", file=sys.stderr)
        return 2

    problems = find_problems(files)
    if not problems:
        return 0
    print(
        "A promised test has no note. The rule is in docs/principles.md, under principle 6:\n",
        file=sys.stderr,
    )
    for problem in problems:
        print(f"- {problem}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
