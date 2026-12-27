# Command names

The names that projects and tools give to common jobs, such as setting up a clone, checking the format and running the tests.

## What the sources say

No source we read defines a name for every job. Each one covers part of the set.

| Job | Name | Used by |
|---|---|---|
| Prepare a fresh clone | `setup` | Scripts to Rule Them All |
| | `bootstrap` | Scripts to Rule Them All, for dependencies only; mise, for a whole computer |
| | `install` | npm, for dependencies; GNU and Maven, for the finished product; mise, for tools |
| Fix the format | `fmt` | Cargo, Go, Deno, mise |
| | `format` | Ruff, Biome |
| Check the format only | A `--check` option | Prettier, Ruff, Deno, mise |
| Find mistakes | `lint` | The AI-native SDLC playbook, Biome, examples in mise's documentation |
| Run the tests | `test` | npm, Cargo, Go, Maven, Scripts to Rule Them All |
| Run everything | `check` | Gradle, an example in mise's documentation |
| | `verify` | Maven |
| | `ci` | The workflow that mise generates |

**One word, several meanings**

- `check` only compiles in Cargo, runs the tests in GNU projects, checks format and mistakes in Biome, and runs every check in Gradle.
- `verify` checks the results of integration tests in Maven. In Claude Code, `/verify` builds and runs the app.

**One command for agents**

- The playbook advises wrapping the checks in one command that fails when a check fails. The name is only an example.
- Claude Code's documentation advises writing down the exact commands for tests and checks. It gives no standard name.

**Names that mise uses itself**

- `install`, `bootstrap` and `fmt` are mise's own commands, so `mise fmt` would not run a project's command. The names `setup`, `format`, `lint`, `test`, `check`, `verify` and `ci` were free in version 2026.12.18.
- mise advises writing `mise run <task>` in scripts and documents, because a later version may add a command with the same name.

**When there is nothing to run**

- Tools differ. The `test` script that npm generates fails on purpose. Go prints `[no test files]` and carries on. pytest stops with exit code 5. Jest fails unless it is given `--passWithNoTests`.
- mise reports an error for a task that is not defined.

## Limits of the evidence

- We found no source that uses the name `format:check`. It is our own choice.
- Passing with a message when there is nothing to run is our own choice too. No source recommends it for a whole set of commands.
- The pages of the playbook, Scripts to Rule Them All and npm scripts were read through a summary, not in full.
- The GNU standards were read in a copy on GitHub, because the original site did not respond.

## Sources

Read on 2026-12-25 by a research subagent.

- [Scripts to Rule Them All](https://github.com/github/scripts-to-rule-them-all)
- [The AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook)
- [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices)
- [GNU standard targets](https://raw.githubusercontent.com/coreutils/gnulib/master/doc/make-stds.texi)
- [npm scripts](https://docs.npmjs.com/cli/v11/using-npm/scripts) and the [script npm generates](https://raw.githubusercontent.com/npm/init-package-json/main/lib/default-input.js)
- [Cargo build commands](https://doc.rust-lang.org/cargo/commands/build-commands.html) and [cargo check](https://doc.rust-lang.org/cargo/commands/cargo-check.html)
- [go command](https://pkg.go.dev/cmd/go) and Go's [test for packages without tests](https://github.com/golang/go/blob/master/src/cmd/go/testdata/script/test_no_tests.txt)
- [Gradle base plugin](https://docs.gradle.org/current/userguide/base_plugin.html)
- [Maven lifecycle](https://maven.apache.org/guides/introduction/introduction-to-the-lifecycle.html)
- [Prettier](https://prettier.io/docs/cli), [Biome](https://biomejs.dev/reference/cli/), [Deno](https://docs.deno.com/runtime/reference/cli/fmt/) and [Ruff](https://docs.astral.sh/ruff/formatter/)
- [pytest exit codes](https://docs.pytest.org/en/stable/reference/exit-codes.html) and [Jest options](https://jestjs.io/docs/cli)
- [mise: running tasks](https://github.com/jdx/mise/blob/v2026.12.18/docs/tasks/running-tasks.md)

## Used by

- [COMMANDS.md](../../../COMMANDS.md)
