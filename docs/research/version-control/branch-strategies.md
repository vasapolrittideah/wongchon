# Branch strategies

How GitHub flow, trunk-based development and Git flow differ in branches, releases and fixes to old versions, and what is known about their results.

## What the sources say

| Strategy | Branches | Path to `main` | Releases and old versions |
|---|---|---|---|
| GitHub flow | `main` and one branch per change, with no stated time limit | Pull request | Assumes one version in production |
| Trunk-based, short-lived branches | Trunk and branches of about two days at most, including review | Pull request with prompt review and passing checks | Tag the trunk. Create a release branch late, only when a patch is needed. Fix the trunk first, then cherry-pick |
| Trunk-based, straight to trunk | Trunk only | Direct push after a full local build. Review happens afterwards | As above |
| Git flow | Permanent `master` and `develop`, plus feature, release and hotfix branches | Merges between branches | Built for explicit versions and several supported versions |

- GitHub flow and trunk-based development with short-lived branches are nearly the same in practice. The second adds a time limit and a way to patch old versions.
- DORA suggests at most three active branches, each merged at least daily.
- The author of Git flow added a note in 2020 that points teams who deliver continuously to something simpler.
- In a simulation of 107,000 agent pull requests, 27.67% had text conflicts. The rate was about 10% for the smallest changes and 32 to 33% for larger ones.
- Claude Code gives each worktree its own branch, started from the default branch. This suits a single permanent branch.

## Limits of the evidence

- DORA's surveys disagree about trunk-based development: positive in 2021, negative in 2022, and slightly positive but with more burnout in 2023. They are based on self-reports and show correlation only.
- The conflict study covered only open pull requests and ones closed without merging. Its rates are not general.
- We found no study that compares branch strategies for solo developers or for code written by agents.

## Sources

Read on 2026-12-24 by a research subagent.

- [GitHub flow](https://docs.github.com/en/get-started/using-github/github-flow)
- [Short-Lived Feature Branches](https://trunkbaseddevelopment.com/short-lived-feature-branches/)
- [Branch for release](https://trunkbaseddevelopment.com/branch-for-release/)
- [Committing straight to the trunk](https://trunkbaseddevelopment.com/committing-straight-to-the-trunk/)
- [Alternative branching models](https://trunkbaseddevelopment.com/alternative-branching-models/)
- [A successful Git branching model](https://nvie.com/posts/a-successful-git-branching-model/)
- [DORA: Trunk-based development](https://dora.dev/capabilities/trunk-based-development/)
- DORA reports for [2021](https://dora.dev/publications/pdf/state-of-devops-2021.pdf), [2022](https://services.google.com/fh/files/misc/2022_state_of_devops_report.pdf) and [2023](https://dora.dev/research/2023/dora-report/2023-dora-accelerate-state-of-devops-report.pdf)
- [AgenticFlict: merge conflicts in AI coding agent pull requests](https://arxiv.org/abs/2604.03551)
- [Worktrees in Claude Code](https://code.claude.com/docs/en/worktrees)

## Used by

- The branch rules in [conventions/branches.md](../../../conventions/branches.md)
- The rules for releases in [conventions/releases.md](../../../conventions/releases.md)
