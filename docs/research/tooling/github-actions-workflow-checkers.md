# Checkers for GitHub Actions workflows

A checker reads the workflow files in `.github/workflows/` without running them. Some look for mistakes that stop a workflow from working, and some for settings that are not safe.

## What the sources say

| | actionlint | actionlint, fork by kjanat | arbitre | zizmor |
|---|---|---|---|---|
| Version compared | 1.7.12 | 1.17.1 | 3.1.0 | 1.33.1 |
| Released | March 2026 | November 2026 | December 2026 | November 2026 |
| Wrong settings, expressions and runner names | Yes | Yes | Yes | No |
| Actions that are not pinned | No | Yes | Yes | Yes |
| Permissions that are too wide | No | Not checked | Yes | Yes |
| Text from outsiders that could run as a command | Known cases | Known cases | Yes | Yes, more cases |
| Stars on GitHub | 4,508 | 78 | 514 | 7,390 |

**actionlint**

- Its last release was in March 2026. It reports newer features of GitHub as mistakes, such as the runner `ubuntu-26.04`.
- mise's list of tools marks it as replaced by arbitre. The author of mise also wrote arbitre, so this is not a neutral opinion.

**arbitre**

- It started in October 2026 from the code of actionlint, had 15 releases in 90 days, and was rewritten in Rust on 2026-12-17. One person does most of the work.
- Rules come in three sets: `correctness`, `default` and `pedantic`.
- It reads a person's own settings if the repository has none.
- By its author's own measurement, it finds 92.8% of what zizmor finds.

**zizmor**

- It looks only at safety, so it adds to a checker such as arbitre and does not replace it.
- It runs more checks when it finds a GitHub token, so the result can differ between computers. `--offline` turns those checks off.

**shellcheck**

- arbitre and actionlint use it to check the shell commands in a workflow. If it is not installed, they skip that check and still pass.

## What we observed

Tested on 2026-12-26 with arbitre 3.1.0 and zizmor 1.33.1, on one Mac with Apple silicon. We put 18 mistakes in copies of our workflow, one at a time.

- Together, the two tools found 16 with arbitre's `default` rules and 14 with its `correctness` rules. The difference was a permission to write, and a mistake in shell syntax.
- arbitre found a misspelled input of `actions/checkout`, but not of `jdx/mise-action`, whose inputs it does not know. Neither tool found a version in a comment that did not match the commit ID beside it.
- zizmor reported a missing `persist-credentials: false`, but accepted `persist-credentials: true` when it was written out.
- Both fail when there is no workflow to check.
- With `--shellcheck=`, arbitre did not call a stand-in program named `shellcheck` on the `PATH`. With `--shellcheck=shellcheck`, it did, and it failed when there was no such program.
- A person's own arbitre settings changed the result until the repository had settings of its own.

## Limits of the evidence

- Only arbitre and zizmor were run, on one small workflow.
- We know only from a quote in an issue that the author of actionlint has no time for it.
- We tested only one of the checks that need a network, the one for [known vulnerabilities in actions](../security/known-vulnerabilities-in-dependencies.md#what-we-observed).

## Sources

Read on 2026-12-26 by a research subagent.

- actionlint: [releases](https://github.com/rhysd/actionlint/releases), [checks](https://github.com/rhysd/actionlint/blob/v1.7.12/docs/checks.md), [the author's situation](https://github.com/rhysd/actionlint/issues/719) and [an unknown runner](https://github.com/rhysd/actionlint/issues/760)
- [Fork of actionlint by kjanat](https://github.com/kjanat/actionlint)
- arbitre: [releases](https://github.com/jdx/arbitre/releases), [settings](https://github.com/jdx/arbitre/blob/v3.1.0/docs/config.md), [missing shellcheck](https://github.com/jdx/arbitre/blob/v3.1.0/docs/usage.md), [compared with zizmor](https://github.com/jdx/arbitre/blob/v3.1.0/docs/zizmor-parity.md), [measurements](https://github.com/jdx/arbitre/blob/v3.1.0/docs/zizmor-measurements.md) and [the change to Rust](https://github.com/jdx/arbitre/blob/v3.1.0/docs/rust-port.md)
- zizmor: [checks](https://github.com/zizmorcore/zizmor/blob/v1.33.1/docs/audits.md) and [how to run it](https://github.com/zizmorcore/zizmor/blob/v1.33.1/docs/usage.md)
- [actionlint in mise's list of tools](https://github.com/jdx/mise/blob/v2026.12.17/registry/actionlint.toml)

## Used by

- [COMMANDS.md](../../../COMMANDS.md), [mise.toml](../../../mise.toml) and [.github/arbitre.yaml](../../../.github/arbitre.yaml)
