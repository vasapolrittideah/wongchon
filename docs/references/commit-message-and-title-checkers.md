# Checkers for commit messages and pull request titles

Tools that could check our [subject rules](../../conventions/commits.md#subject) in a commit message or a pull request title.

## What the sources say

| Tool | Version read | Stars | Needs | Rules of ours that it cannot check | Counts |
|---|---|---|---|---|---|
| [commitlint](https://github.com/conventional-changelog/commitlint) | 21.3.0 | 18,900 | Node.js | Backticks that do not count | Characters |
| [git-sumi](https://github.com/welpo/git-sumi) | 0.3.0 | 33 | Nothing | Backticks that do not count | Characters |
| [hk](https://github.com/jdx/hk) | 2.19.0 | 1,500 | Nothing | Backticks that do not count, lowercase, full stop | Characters |
| [committed](https://github.com/crate-ci/committed) | 1.1.12 | 188 | Nothing | Backticks that do not count, lowercase, `wip:` | Characters as a reader sees them |
| [cocogitto](https://github.com/cocogitto/cocogitto) | 7.0.0 | 1,200 | Nothing | Length, lowercase, full stop | Nothing |
| [convco](https://github.com/convco/convco) | 0.7.2 | 338 | Nothing | Length, lowercase, full stop | Nothing |
| [conform](https://github.com/siderolabs/conform) | 0.1.0-alpha.33 | 529 | Nothing, but has no Windows version | Backticks that do not count, Thai text | Bytes |
| [gitlint](https://github.com/jorisroovers/gitlint) | 0.19.1, from 2023 | 975 | Python | Backticks that do not count | Characters |
| [commitizen](https://github.com/commitizen-tools/commitizen) | 4.21.1 | 3,600 | Python | Backticks that do not count | Characters |

- hk is also a Git hook manager, so it would overlap with lefthook.
- commitlint skips the subjects that Git writes for a merge, a revert or a fixup by default. git-sumi has no such option.
- [action-semantic-pull-request](https://github.com/amannn/action-semantic-pull-request) 6.1.4 checks pull request titles only, and has no setting for the length.
- Git runs the `commit-msg` hook for a merge as well, but not for a `git revert` without a conflict.
- A check on GitHub cannot see an edit of the squash message in the merge box. GitHub's own rule for commit messages needs an Enterprise plan.

## What we observed

On 2026-12-26 we wrote our own script, [scripts/check-subject.sh](../../scripts/check-subject.sh), and tried it on a Mac:

- It works in Bash 3.2, which comes with macOS, and in Bash 5.3.
- With the locale `C`, Bash counted bytes and rejected a Thai title that was short enough. The script now sets a UTF-8 locale itself.
- Bash 5.3.15 from Homebrew crashed in 44 of 600 runs when a test changed the locale inside `$(...)`. The crash was in a macOS library. It did not happen in 600 runs when `env` set the locale, or in 600 runs of the script itself.
- Every subject on `main` passed.

## Limits of the evidence

- The table comes from reading the documentation and source code of each tool. None of them was run.
- "Backticks that do not count" comes from the length rules having no such setting. For hk, committed and conform, it comes from their source code. For commitlint and gitlint, [backticks.md](backticks.md) has the sources. For git-sumi and commitizen, a custom pattern might do it, and we did not try.
- The script was not tried on Windows.

## Sources

Read on 2026-12-26 by research subagents.

- [commitlint's rules](https://commitlint.js.org/reference/rules.html) and [the subjects it skips](https://github.com/conventional-changelog/commitlint/blob/v21.3.0/%40commitlint/is-ignored/src/defaults.ts)
- [git-sumi's rules](https://sumi.rs/docs/rules)
- [hk's command](https://github.com/jdx/hk/blob/v2.19.0/docs/cli/util/check-conventional-commit.md)
- [How committed handles `wip`](https://github.com/crate-ci/committed/blob/v1.1.12/crates/committed/src/checks.rs)
- [Git hooks](https://git-scm.com/docs/githooks)
- [GitHub's rules for commit messages](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets#metadata-restrictions)
- For the other tools, the repositories linked in the table

## Used by

- [scripts/check-subject.sh](../../scripts/check-subject.sh), [pull-request-checks.yml](../../.github/workflows/pull-request-checks.yml) and the [subject rules](../../conventions/commits.md#subject)
