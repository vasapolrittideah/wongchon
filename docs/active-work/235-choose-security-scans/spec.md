# Spec: security scans of a whole codebase

For [issue #235](https://github.com/vasapolrittideah/wongchon/issues/235).

This file and `plan.md` were accepted by @vasapolrittideah on 2026-12-30.

## What a person decided

- **What is scanned:** the project's own code, with its scripts and workflows, and the GitHub Actions that are pinned to a commit ID, which Dependabot alerts leave out. The rules say that the scan does not cover the tools in `mise.toml`, container images, or packages that Dependabot does not support. Not chosen: only the project's own code, or all of these together, which needs one more tool. Decided by @vasapolrittideah on 2026-12-30.
- **The tool for the project's own code:** the Claude Security plugin for Claude Code, which the trial below confirmed. Not chosen: Semgrep Community Edition, alone or together with the plugin, and an ordinary agent with instructions of our own. That last one was the choice to go back to if the trial failed. Decided by @vasapolrittideah on 2026-12-30.
- **How often the code is scanned:** once a month if the code has changed since the last scan, and before the first release that people really use. A person starts the first scan of a project and looks at what it cost, before scans start by themselves. If a scan costs too much, it covers one part of the code at a time, or uses the effort `low`, which uses fewer agents and may find less. Not chosen: every week, which costs about four times as much, and only before each release, which leaves out projects without releases. The month is a guess, because we found no study that compares frequencies. Decided by @vasapolrittideah on 2026-12-30.
- **What happens to a finding:** an agent checks every finding and records the real ones at once, in a draft advisory in a public repository and in an issue in a private one. It then tells the person which ones it recorded and which ones it dropped, each with the reason. One that it is unsure about counts as real. Each vulnerability gets a record of its own, and small improvements without a known way to do harm share one. The person decides what is fixed or closed. Not chosen: asking the person before anything is recorded, which keeps findings on one computer until the answer comes, and leaving every check to the person. Decided by @vasapolrittideah on 2026-12-30.

## What the agent filled in

- **A file of its own for the rules,** `conventions/security-scans.md`. The other option was a section in `vulnerability-reports.md`, which is already the longest of these files and covers what happens after a vulnerability is found.
- **What starts the monthly scan:** a scheduled task in Claude Code's desktop app, on the computer of one person, because the result then stays there. A scheduled task in the cloud was the other option. Its machine is thrown away after the scan, and with it the report that the next scan compares with. GitHub Actions is ruled out, because everyone can read the result in a public repository.
- **What starts the check of the actions:** a workflow on GitHub, once a week, with zizmor and without `--offline`. Its result may be public, because the vulnerability is already published. The other option was to run it in every pull request too, but a new advisory would then stop a change that has nothing to do with it. The week is a guess.
- **One folder for all scans:** `.claude/worktrees/security-scan`, a worktree without a branch that is set to the newest `main` before each scan. The plugin compares a scan with the last report, so the reports have to stay together.
- **"The code has changed"** means that a file other than a Markdown file differs from the commit of the last scan.
- **Dropped findings** are written with their reason in a file beside the report. Git ignores that folder, so nothing becomes public, and the next scan can use it.
- **No decision record.** The choice is easy to reverse, because the plugin can be replaced without changing a project. The reasons go in the rules, in the research file and in the pull request.

## What a prototype showed

1. **The question:** does the Claude Security plugin find known vulnerabilities in a small project, and what does one scan cost?
   - The project is a made-up web application outside this repository, with six planted flaws in different files, and three places that look unsafe but are safe. Nothing in it says what is planted. One scan of the whole project runs with the effort `medium`, which is the default.
   - **At least five of the six flaws are found, and at most one of the safe places is reported:** the plugin stays the choice.
   - **Anything less, or a scan that does not finish within a budget of $20 at API prices:** the choice goes back to the person.
   - The trial installs a plugin and uses the quota of a Claude plan, so it goes beyond the limits for a prototype. Approved by @vasapolrittideah on 2026-12-30: install the plugin in a folder for the trial only, and run the scan.
2. **What was tried and what came out:** version 0.13.1 of the plugin scanned the project with Claude Opus 5.6 on 2026-12-30. It found all six flaws and rated them as the six most serious. It reported one of the three safe places, but for another reason than the one that makes it look unsafe: a missing limit on the size of pictures. So the plugin stays the choice. The scan took 14 minutes and would have cost $12.69 at API prices. The details are in [security/scans-of-a-whole-codebase.md](../../research/security/scans-of-a-whole-codebase.md#what-we-observed). The code is only in a temporary folder and not in a commit.
   - The first attempt scanned nothing, because Dynamic workflows were off, and still ended as a success. It would have cost $1.43. The rules have to say how someone sees that a scan really ran.
3. **What the result does not prove:** how much the plugin finds in a large project, in another language or in code that people wrote over years, what a scan costs there, or that a second scan finds the same.

## Requirements

What must be true:

1. The rules say what a scan covers and what it adds to Dependabot alerts, Renovate, betterleaks and the review. They say that it does not cover the tools in `mise.toml`, container images, and packages that Dependabot does not support.
2. They name the Claude Security plugin for the code and zizmor with a network for the actions, each with its frequency and the reason. They call the month and the week guesses.
3. A person starts the first scan of a project and sees its cost before scans start by themselves. The rules give two ways to make a scan cheaper.
4. A scan counts only if its folder has a report, and the file with the revision names the scanned commit and says `verified`. A command that ended without an error does not prove a scan.
5. An agent checks every finding against the code, records the real ones without asking, and tells the person the recorded and the dropped ones with the reasons. When unsure, it counts a finding as real. The person decides what is fixed or closed.
6. A secret that a scan finds follows `secrets.md`, and a vulnerability that is already published follows the usual way for updates.
7. A private repository on GitHub's Free plan does the same, except that a finding goes in an issue.
8. The rules say what a scan cost in our trial, and which numbers are measured.
9. `docs/research/` holds the facts and the trial, with the place in the source for each result of a study.

What must not happen:

10. Nothing about a finding reaches a public place before it is checked, and a real one not before its fix. This covers issues, commits, pull requests, comments and the output of a workflow.
11. No agent installs the plugin, turns on Dynamic workflows, creates a scheduled task or adds the workflow without a yes.
12. No agent drops a finding without telling the person.

What must not change:

13. The rules for reports, secrets, the review and the settings keep their meaning. They link to the new file and do not repeat it.

Edge cases:

14. A scan that finds something which is recorded already adds to that record instead of opening another.
15. If a scan stops halfway or the computer was off, the next run makes up for it, and the person is told.
16. If the plugin is not available or no longer works, the agent asks the person and does not choose another tool.

## Design

- **`conventions/security-scans.md`** is new. Its sections: what is scanned, the first scan, the monthly scan, checking that a scan ran, what to do with the findings, the weekly check of actions, a private repository, what a scan costs, and why.
- **`AGENTS.md` and `CONTRIBUTING.md`** each get one line that leads to it. In `CONTRIBUTING.md`, the rules for a release also ask for a scan before the first release that people really use.
- **`conventions/vulnerability-reports.md`** says that its rules for vulnerabilities that we find also apply to a scan. **`REVIEW.md`**, **`conventions/secrets.md`** and **`conventions/repository-settings.md`** each get a link where they name what they do not cover.
- **`ADR-0001`** names the new rules instead of Step 4.4 for the scans, and says that the plugin is taken and only the hosted Claude Security is left out.
- **`GLOSSARY.md`** gets "Security scan", and "Security review" says how the two differ.
- **`ROADMAP.md`** loses the part of the note for Step 4.4 on scans and names the rules in the row of that step. Step 4.4 stays the current step, because issues #231 to #234 are open. A note for Step 5.4 says that setup has to include the scans.
- **The research files** get the places of the results, and new entries under Used by.
- Nothing is set up in this repository, because the issue leaves that out.

## Risks

- **A finding becomes public too early.** The scan runs only on a computer, its folder is ignored by Git, and the rules name every public place. A mistake by an agent is still possible, and a revert does not take it back.
- **An agent drops a real vulnerability.** In one study with an older model, an agent dropped 22% of the real ones in a synthetic test. So the person sees every dropped finding with the reason, and doubt counts as real.
- **Wrong findings fill the drafts,** which we found no way to delete. The check before the record lowers that, and a wrong draft can be closed.
- **A scan costs much more in a large project** than the one we measured. So a person starts the first one.
- **The scheduled task does not run,** because the computer is off or the plugin needs an answer. We have not tried the plugin in such a task. The rules say how to see that a scan ran.
- **The plugin changes or ends,** because it is a beta. The rules then ask a person.
- To undo all of this, revert the pull request, and turn off the task and the workflow in the projects that set them up.
