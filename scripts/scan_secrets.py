"""Scan for secrets with betterleaks. conventions/secrets.md says what to do with a finding.

python scripts/scan_secrets.py commit <file with the message>
python scripts/scan_secrets.py history [<first>..<last>]

`commit` reads the staged changes and the message of the commit that is being made.
`history` reads every commit in the range, or in all branches and tags without one.
"""

import os
import re
import subprocess
import sys
from pathlib import Path

OPTIONS = [
    "--redact",  # Without this, betterleaks prints the whole secret
    # Never send a secret to the service it belongs to. Analysis would turn validation on again
    "--validate=false",
    "--analyze=false",
    "--no-banner",
    "--log-level=warn",
]
IGNORE_FILE = ".betterleaksignore"

# Changes to binary files count too, and a person's own Git settings do not change the format
STAGED_CHANGES = [
    *["git", "diff", "--cached", "--text", "--no-ext-diff", "--no-textconv", "--no-color"],
    *["--src-prefix=a/", "--dst-prefix=b/"],
]


def scan(*source: str, text: bytes | None = None) -> bool:
    """Run one scan and return whether it finished without a finding."""
    # A person's own settings could turn on validation, or hide a finding
    env = {name: value for name, value in os.environ.items() if not name.startswith("BETTERLEAKS_")}
    ignore = [f"--ignore-file={IGNORE_FILE}"] if Path(IGNORE_FILE).exists() else []
    command = ["betterleaks", *source, *OPTIONS, *ignore]
    return subprocess.run(command, input=text, env=env, check=False).returncode == 0


def scan_commit(message_path: str) -> bool:
    changes = subprocess.run(STAGED_CHANGES, stdout=subprocess.PIPE, check=True).stdout
    message = Path(message_path).read_bytes()
    # `git commit -v` adds the diff below this line, with the lines that the commit removes
    message = re.split(rb"^.* -{5,} >8 -{5,}$", message, maxsplit=1, flags=re.MULTILINE)[0]
    # Run both, so that one attempt shows every finding
    return all([scan("stdin", "--git-diff", text=changes), scan("stdin", text=message)])


def main() -> int:
    match sys.argv[1:]:
        case ["commit", message_path]:
            clean = scan_commit(message_path)
        case ["history", *revision] if len(revision) <= 1:
            # betterleaks leaves out merges and messages unless it is told to read them
            include = "--include=merges,commit-messages"
            clean = scan("git", ".", include, *[f"--revision={range_}" for range_ in revision])
        case _:
            print(__doc__, file=sys.stderr)
            return 2

    if clean:
        return 0
    print(
        "The scan found a secret or could not finish. Do not skip it. "
        "conventions/secrets.md says what to do.",
        file=sys.stderr,
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
