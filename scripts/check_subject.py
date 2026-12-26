"""Check a commit message or a pull request title against conventions/commits.md.

python scripts/check_subject.py commit <file with the message>
python scripts/check_subject.py title <title>
"""

import re
import subprocess
import sys
from pathlib import Path

TYPES = ["feat", "fix", "docs", "refactor", "test", "revert", "chore"]
SCOPES = ["conventions", "agents", "roadmap"]
MAX_LENGTH = 72

# Git writes these itself, and only the pull request title reaches `main`
GIT_SUBJECT = re.compile(
    r"Merge (branch|branches|remote-tracking branch|remote-tracking branches"
    r"|commit|commits|tag|tags) '"
    r"|(fixup|squash|amend)! "
)


def read_message(path: str) -> tuple[str, str]:
    """Return the subject and the line after it, without the parts that Git removes later."""
    message = Path(path).read_text(encoding="utf-8", errors="replace")
    # `git commit -v` adds the diff below this line
    message = re.split(r"^.* -{5,} >8 -{5,}$", message, maxsplit=1, flags=re.MULTILINE)[0]
    result = subprocess.run(
        ["git", "stripspace", "--strip-comments"],
        input=message,
        stdout=subprocess.PIPE,
        encoding="utf-8",
        check=True,
    )
    subject, next_line, *_ = [*result.stdout.split("\n"), ""]
    return subject, next_line


def find_problems(kind: str, subject: str, next_line: str = "") -> list[str]:
    """Return every problem, each with how to fix it. `kind` is "commit" or "title"."""
    problems = []
    parts = re.fullmatch(r"([^\W\d_]+)(\(([^()]*)\))?!?:(.*)", subject)
    if parts:
        type_, scope_part, scope, description = parts.groups()
        types = ", ".join(TYPES)
        if type_ == "wip" and kind == "title":
            problems.append(
                f"`wip` is only for a commit on a work branch. Use one of these types: {types}."
            )
        elif type_ == "wip":
            if not subject.startswith("wip:"):
                problems.append("Write `wip:` without a scope or `!`.")
        else:
            if type_ not in TYPES:
                problems.append(f"`{type_}` is not a type. Use one of these: {types}.")
            if scope_part and scope not in SCOPES:
                problems.append(
                    f"`{scope}` is not a scope. Use one of these, or leave the scope out: "
                    f"{', '.join(SCOPES)}."
                )

        if not re.match(r" \S", description):
            problems.append("Write one space and then a description after the colon.")
        elif description[1].isupper():
            problems.append("Start the description with a lowercase letter.")
    else:
        problems.append(
            "Write it as `type(scope): description`, such as "
            "`docs(conventions): add branch name rules`. The scope can be left out."
        )

    if subject.rstrip().endswith("."):
        problems.append("Remove the full stop at the end.")
    if re.search(r"#[0-9]", re.sub(r"`[^`]*`", "", subject)):
        problems.append(
            "Remove the issue number. Put `Closes #42` in the pull request description instead."
        )
    if next_line.strip():
        problems.append("Leave an empty line between the subject and the body.")

    length = len(subject.replace("`", ""))
    if length > MAX_LENGTH:
        problems.append(
            f"Use at most {MAX_LENGTH} characters, not counting backticks. This has {length}."
        )
    return problems


def main() -> int:
    match sys.argv[1:]:
        case ["commit", path]:
            kind, what = "commit", "commit message"
            subject, next_line = read_message(path)
            if GIT_SUBJECT.match(subject):
                return 0
        case ["title", subject]:
            kind, what, next_line = "title", "pull request title", ""
        case _:
            print(__doc__, file=sys.stderr)
            return 2

    problems = find_problems(kind, subject, next_line)
    if not problems:
        return 0
    print(f"This {what} does not follow conventions/commits.md:\n", file=sys.stderr)
    print(f"    {subject}\n", file=sys.stderr)
    for problem in problems:
        print(f"- {problem}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
