# Spec: security scans of a whole codebase

For [issue #235](https://github.com/vasapolrittideah/wongchon/issues/235). This file is not finished: the requirements and the design follow when the choices under To confirm are settled.

## To confirm

1. Who checks a finding, and where does it go?

## What a person decided

- **What is scanned:** the project's own code, with its scripts and workflows, and the GitHub Actions that are pinned to a commit ID, which Dependabot alerts leave out. The rules say that the scan does not cover the tools in `mise.toml`, container images, or packages that Dependabot does not support. Not chosen: only the project's own code, or all of these together, which needs one more tool. Decided by @vasapolrittideah on 2026-12-30.
- **The tool for the project's own code:** the Claude Security plugin for Claude Code, which the trial below confirmed. Not chosen: Semgrep Community Edition, alone or together with the plugin, and an ordinary agent with instructions of our own. That last one was the choice to go back to if the trial failed. Decided by @vasapolrittideah on 2026-12-30.
- **How often the code is scanned:** once a month if the code has changed since the last scan, and before the first release that people really use. A person starts the first scan of a project and looks at what it cost, before scans start by themselves. If a scan costs too much, it covers one part of the code at a time, or uses the effort `low`, which uses fewer agents and may find less. Not chosen: every week, which costs about four times as much, and only before each release, which leaves out projects without releases. The month is a guess, because we found no study that compares frequencies. Decided by @vasapolrittideah on 2026-12-30.

## What a prototype showed

1. **The question:** does the Claude Security plugin find known vulnerabilities in a small project, and what does one scan cost?
   - The project is a made-up web application outside this repository, with six planted flaws in different files, and three places that look unsafe but are safe. Nothing in it says what is planted. One scan of the whole project runs with the effort `medium`, which is the default.
   - **At least five of the six flaws are found, and at most one of the safe places is reported:** the plugin stays the choice.
   - **Anything less, or a scan that does not finish within a budget of $20 at API prices:** the choice goes back to the person.
   - The trial installs a plugin and uses the quota of a Claude plan, so it goes beyond the limits for a prototype. Approved by @vasapolrittideah on 2026-12-30: install the plugin in a folder for the trial only, and run the scan.
2. **What was tried and what came out:** version 0.13.1 of the plugin scanned the project with Claude Opus 5.6 on 2026-12-30. It found all six flaws and rated them as the six most serious. It reported one of the three safe places, but for another reason than the one that makes it look unsafe: a missing limit on the size of pictures. So the plugin stays the choice. The scan took 14 minutes and would have cost $12.69 at API prices. The details are in [security/scans-of-a-whole-codebase.md](../../research/security/scans-of-a-whole-codebase.md#what-we-observed). The code is only in a temporary folder and not in a commit.
   - The first attempt scanned nothing, because Dynamic workflows were off, and still ended as a success. It would have cost $1.43. The rules have to say how someone sees that a scan really ran.
3. **What the result does not prove:** how much the plugin finds in a large project, in another language or in code that people wrote over years, what a scan costs there, or that a second scan finds the same.
