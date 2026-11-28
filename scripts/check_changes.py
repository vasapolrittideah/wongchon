#!/usr/bin/env python3
import argparse
import re
import subprocess
import sys

CHECK_PATHS = (".github/workflows/", "scripts/", "hooks/", "reviewers/", "agents/")
AGENTS = "agents/"
READ_ONLY_TOOLS = ("Read", "Grep", "Glob", "WebFetch", "WebSearch")
AGENT_KEYS = ("name", "description", "tools", "model", "color", "effort")
FRONT_MATTER = "---"
FRONT_KEY = re.compile(r"^([A-Za-z][A-Za-z0-9_-]*):(?: (.*))?$")
LIST_ITEM = re.compile(r"^ +- ([A-Za-z]+)$")
CHECK_FILES = (".claude/settings.json",)
WORKFLOWS = ".github/workflows/"
PROTECTED_WORKFLOW = ".github/workflows/protected-checks.yml"
PROTECTED_JOBS = ("PR metadata", "Stage gate", "Check changes")
PROTECTED_EVENT = "pull_request_target"


def git(*args):
    return subprocess.run(["git"] + list(args), check=True, stdout=subprocess.PIPE,
                          universal_newlines=True).stdout


def escape_data(value):
    return value.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")


def escape_property(value):
    return escape_data(value).replace(":", "%3A").replace(",", "%2C")


def changed_files(base, head):
    output = git("diff", "-z", "--name-only", "--no-renames", base + "..." + head)
    return [path for path in output.split("\0") if path]


def check_files(paths):
    return [path for path in paths if path.startswith(CHECK_PATHS) or path in CHECK_FILES]


def workflow_files(head):
    output = git("ls-tree", "-r", "-z", "--name-only", head, "--", WORKFLOWS)
    return [path for path in output.split("\0") if path.endswith((".yml", ".yaml"))]


def protected_names(text):
    names = []
    for line in text.splitlines():
        match = re.match(r"^\s+(?:- )?name:\s*(.*?)\s*$", line)
        if match:
            raw = match.group(1)
            if not raw.startswith(("'", '"')):
                raw = re.sub(r"\s+#.*$", "", raw)
            value = " ".join(raw.strip("\"'").split())
            if value in PROTECTED_JOBS and value not in names:
                names.append(value)
    return names


def protected_events(text):
    lines = text.splitlines()
    starts = [index for index, line in enumerate(lines) if re.match(r"^[\"']?on[\"']?\s*:", line)]
    if len(starts) != 1 or lines[starts[0]].split(":", 1)[1].strip():
        return None
    events = []
    for line in lines[starts[0] + 1:]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if not line.startswith(" "):
            break
        if line.startswith("   "):
            continue
        match = re.match(r"^  [\"']?([A-Za-z_]+)[\"']?\s*:", line)
        if not match:
            return None
        events.append(match.group(1))
    return events


def agent_files(head):
    output = git("ls-tree", "-r", "-z", "--name-only", head, "--", AGENTS)
    return [path for path in output.split("\0") if path.endswith(".md")]


def plain_value(value):
    if not value:
        return True
    if value[0] in "'\"":
        return len(value) > 1 and value[-1] == value[0] and value[0] not in value[1:-1] and "\\" not in value
    return value[0] not in "|>&*!%@`{[]#?-," and "'" not in value and '"' not in value


def agent_tools(text):
    if any(char in text for char in "\u2028\u2029\u0085\ufeff"):
        return None
    lines = [line[:-1] if line.endswith("\r") else line for line in text.split("\n")]
    if not lines or lines[0] != FRONT_MATTER or FRONT_MATTER not in lines[1:]:
        return None
    tools, in_list = None, False
    for line in lines[1:lines.index(FRONT_MATTER, 1)]:
        if not line.strip():
            continue
        item = LIST_ITEM.match(line)
        if in_list and item:
            tools.append(item.group(1))
            continue
        match = FRONT_KEY.match(line)
        if not match or match.group(1) not in AGENT_KEYS or not plain_value((match.group(2) or "").strip()):
            return None
        in_list = False
        if match.group(1) == "tools":
            value = (match.group(2) or "").strip()
            if tools is not None or value.startswith(("'", '"')):
                return None
            tools = [tool.strip() for tool in value.split(",")] if value else []
            in_list = not value
    return tools


def tool_problems(path, text):
    tools = agent_tools(text)
    if not tools:
        return ["{0} has no readable tools field, so the subagent can get each tool, also tools that write".format(
            path)]
    return ["{0} has the tool {1!r}, which is not a read-only tool: {2}".format(path, tool, ", ".join(READ_ONLY_TOOLS))
            for tool in tools if tool not in READ_ONLY_TOOLS]


def agent_findings(head):
    problems = []
    for path in agent_files(head):
        problems += tool_problems(path, git("show", "{0}:{1}".format(head, path)))
    return problems


def findings(head):
    problems = agent_findings(head)
    for path in workflow_files(head):
        text = git("show", "{0}:{1}".format(head, path))
        if path == PROTECTED_WORKFLOW:
            if protected_events(text) != [PROTECTED_EVENT]:
                problems.append("{0} must run only on {1}, in the block form `on:` and `  {1}:`".format(
                    path, PROTECTED_EVENT))
            continue
        for name in protected_names(text):
            problems.append("{0} uses the protected job name {1!r}".format(path, name))
    return problems


def main(argv=None):
    parser = argparse.ArgumentParser(description="Show changed check files, and fail on protected job names.")
    parser.add_argument("base", nargs="?", default="origin/main")
    parser.add_argument("--head", default="HEAD")
    args = parser.parse_args(argv)
    try:
        changed = check_files(changed_files(args.base, args.head))
        problems = findings(args.head)
    except subprocess.CalledProcessError:
        print("Cannot read the changes from {0} to {1}. Fetch both refs.".format(args.base, args.head),
              file=sys.stderr)
        return 2
    for path in changed:
        print("::warning file={0},title=Check file changed::This PR changes {1}, which a check or a hook runs. "
              "The protected checks run the version of main until this PR merges.".format(escape_property(path),
                                                                                   escape_data(path)))
    for problem in problems:
        print("::error title=Protected check::" + escape_data(problem))
    if problems:
        print("Check changes fails: a workflow of this PR can report the result of a protected check, or a "
              "subagent has a tool that can write.", file=sys.stderr)
        return 1
    print("Check changes passes: {0} changed check files, no workflow uses a protected job name, and each "
          "subagent has only read-only tools.".format(len(changed)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
