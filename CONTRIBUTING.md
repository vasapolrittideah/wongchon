# Contributing

These are the Git and GitHub rules for this repository. They apply equally to humans and AI agents.

Nothing checks these rules automatically yet, so follow them by hand. Enforcement is planned in the [roadmap](ROADMAP.md).

## Conventions

Read the file for the work you are about to do.

| Work | Rules |
|---|---|
| Opening or splitting an issue | [conventions/issues.md](conventions/issues.md) |
| Adding a label | [conventions/labels.md](conventions/labels.md) |
| Creating, naming, splitting or updating a branch | [conventions/branches.md](conventions/branches.md) |
| Writing a commit | [conventions/commits.md](conventions/commits.md) |
| Opening a pull request, or having it reviewed | [conventions/pull-requests.md](conventions/pull-requests.md) |
| Reviewing a pull request | [REVIEW.md](REVIEW.md) |
| Merging a pull request | [conventions/merging.md](conventions/merging.md) |

## Releases and fixes to old versions

- Release by tagging a commit on `main`.
- Create a release branch only when an older version needs a fix, and start it from that version's tag.
- Fix the problem on `main` first, then cherry-pick the fix to the release branch.

## Not decided yet

These rules are still open. Ask before settling one yourself.

| Topic | Roadmap step |
|---|---|
| Milestones and projects | 1.5 |
| Linters, formatters and common commands | 1.6 |
| GitHub repository settings | 1.7 |
| Version numbers and the release process | 4.4 |
