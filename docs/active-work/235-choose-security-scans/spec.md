# Spec: security scans of a whole codebase

For [issue #235](https://github.com/vasapolrittideah/wongchon/issues/235). This file is not finished: the requirements and the design follow when the choices under To confirm are settled.

## To confirm

1. How often does a scan run, and does a release or a change also start one?
2. Who checks a finding, and where does it go?

## What a person decided

- **What is scanned:** the project's own code, with its scripts and workflows, and the GitHub Actions that are pinned to a commit ID, which Dependabot alerts leave out. The rules say that the scan does not cover the tools in `mise.toml`, container images, or packages that Dependabot does not support. Not chosen: only the project's own code, or all of these together, which needs one more tool. Decided by @vasapolrittideah on 2026-12-30.
- **The tool for the project's own code:** the Claude Security plugin for Claude Code, if the trial below confirms it. Not chosen: Semgrep Community Edition, alone or together with the plugin, and an ordinary agent with instructions of our own. That last one is what we go back to if the trial fails. Decided by @vasapolrittideah on 2026-12-30.

## What a prototype showed

1. **The question:** does the Claude Security plugin find known vulnerabilities in a small project, and what does one scan cost?
   - The project is a made-up web application outside this repository, with six planted flaws in different files, and three places that look unsafe but are safe. Nothing in it says what is planted. One scan of the whole project runs with the effort `medium`, which is the default.
   - **At least five of the six flaws are found, and at most one of the safe places is reported:** the plugin stays the choice.
   - **Anything less, or a scan that does not finish within a budget of $20 at API prices:** the choice goes back to the person.
   - The trial installs a plugin and uses the quota of a Claude plan, so it goes beyond the limits for a prototype. Approved by @vasapolrittideah on 2026-12-30: install the plugin in a folder for the trial only, and run the scan.
