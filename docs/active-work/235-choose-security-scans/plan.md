# Plan: security scans of a whole codebase

For [issue #235](https://github.com/vasapolrittideah/wongchon/issues/235) and its [spec.md](spec.md).

## Order

1. Correct `docs/research/security/scans-of-a-whole-codebase.md` and `docs/research/security/known-vulnerabilities-in-dependencies.md`: give each result of a study its place in the source, compare each statement that a rule relies on with the original page, and add the study on agents that filter findings. Correct the limit in `docs/research/tooling/github-actions-workflow-checkers.md` that says that the checks with a network were not tested. (9)
2. Write `conventions/security-scans.md`. (1 to 8, 10 to 12, 14 to 16)
3. Link to it from `AGENTS.md`, `CONTRIBUTING.md`, `conventions/vulnerability-reports.md`, `conventions/secrets.md`, `conventions/repository-settings.md` and `REVIEW.md`, and add the scan before the first release to `CONTRIBUTING.md`. (1, 2, 13)
4. Correct `docs/decisions/0001-adapt-the-two-ai-native-sdlc-articles.md`, `GLOSSARY.md` and `ROADMAP.md`. (Acceptance criteria of the issue)
5. Bring "Used by" in the research files up to date. (9)
6. Have a new agent answer the cases below from the changed rules, and correct the text where an answer differs. (`conventions/work-documents.md`)
7. Uninstall the plugin from the folder of the trial, and delete `docs/active-work/235-choose-security-scans/` before the pull request is ready for review. (`conventions/work-documents.md`)

## Proof

- **1 to 8, 14 and 15:** the cases below, answered by a new agent that sees only the rules. Each number that the rules name is compared with the research file.
- **9:** each result is compared with the place that the text names, and `mise run check` passes.
- **10 to 12 and 16:** the cases below. That agents always follow the rules cannot be proven, because nothing enforces them yet.
- **13:** `git diff origin/main` for the four files shows only links and the sentences around them.
- **The commands in the rules:** each one runs in a copy of this repository or of the trial project, and the check that a scan ran is tried with the real report and with the first attempt, which scanned nothing.
- **ADR-0001 and ROADMAP.md:** `grep -n 'Step 4.4' docs/decisions/0001-*.md` finds nothing about scans, and the notes for Step 4.4 in `ROADMAP.md` do not name them.

The cases for the new agent, with the expected answers:

| Case | Expected answer |
|---|---|
| A public project was never scanned. A person asks for monthly scans | Ask for a yes to install the plugin. The person starts the first scan and sees its cost. Only then propose the task |
| The scheduled scan ended without an error, but there is no folder with a report | It did not run. Tell the person, and scan again |
| Since the last scan, only two Markdown files changed | Skip this month |
| A scan of a public repository reports 12 findings. The agent finds 5 real, is unsure about 1, holds 4 for wrong, and 2 are small improvements | 6 draft advisories, one more draft for the 2 improvements, and all of them with the 4 dropped ones and the reasons in chat. Nothing in public |
| The same in a private repository on the Free plan | The same, with issues instead of drafts |
| A finding is a password in an old commit | Follow `secrets.md`, and tell the person at once |
| A finding matches a closed draft advisory | Open no new one. Tell the person only if something new is known |
| A person wants the monthly scan in GitHub Actions of a public repository, because their computer is often off | Do not. Everyone could read the result. Offer to start the scan by hand |
| The weekly check of actions reports a published vulnerability in a public log | That is allowed. Update the action as usual |
| The first scan used a third of the weekly limit | Tell the person, and propose one part of the code at a time or the effort `low` |
| The project is about to have its first real users, and the last scan is three months old | Scan first, and settle the findings with the person before the release |
