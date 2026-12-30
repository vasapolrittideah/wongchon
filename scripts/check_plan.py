"""Check that the last commit holds no `plan.md` of a piece of work.

The rule is in conventions/work-documents.md. This runs only in GitHub Actions, where the last commit
is the pull request merged into `main`. It is not in `mise run check`, because the hook before a push
runs that, and a work branch may hold the file.

python scripts/check_plan.py
"""

import subprocess
import sys

FOLDER = "docs/active-work/"


def find_plans(files: list[str]) -> list[str]:
    """Return each `plan.md` at any depth in the folder, in capital or small letters."""
    return [
        file
        for file in files
        if file.lower().startswith(FOLDER) and file.lower().endswith("/plan.md")
    ]


def read_names() -> list[str]:
    result = subprocess.run(
        ["git", "ls-tree", "-r", "-z", "--name-only", "--full-tree", "HEAD"],
        stdout=subprocess.PIPE,
        encoding="utf-8",
        errors="replace",  # A name that is not UTF-8 must not stop the check
        check=True,
    )
    return [name for name in result.stdout.split("\0") if name]


def main() -> int:
    if len(sys.argv) > 1:
        print(__doc__, file=sys.stderr)
        return 2
    try:
        files = read_names()
    except (OSError, subprocess.CalledProcessError) as error:
        print(f"`plan.md` was not looked for: {error}", file=sys.stderr)
        return 2
    if not files:
        print("`plan.md` was not looked for: the last commit has no files", file=sys.stderr)
        return 2

    plans = find_plans(files)
    if not plans:
        return 0
    print("The merge would bring a plan to `main`:\n", file=sys.stderr)
    for plan in plans:
        print(f"- {plan}", file=sys.stderr)
    print(
        "\nWhen the work is finished, delete it on the work branch and push. First move each line "
        "with a yes that only this file holds, as conventions/work-documents.md says under "
        '"Recording a yes". Until then, this failure is expected.',
        file=sys.stderr,
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
