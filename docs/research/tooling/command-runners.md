# Command runners

A command runner keeps a project's common commands in one place, so that people, agents and CI all run the same ones. The names of those commands are in [tooling/command-names.md](command-names.md).

## What the sources say

The options compared were mise, just, Task and Make. mise also pins the versions of a project's tools. The rest of this file is about mise.

**Security**

- mise published 16 security advisories between April and 24 December 2026: one critical, eight high and seven medium. Thirteen of them came between June and October.
- Version 2026.12.17 is the lowest one that none of them affects.

**Installing**

- mise recommends its own script on macOS and Linux, and a PowerShell script on Windows. It advises using only one method on each computer.
- The script installs to `~/.local/bin`, and stops if the checksum of the download does not match. It does not change any shell file. A copy signed with GPG is available.
- Without a version, the script takes the newest release that is at least 24 hours old.
- Homebrew's formula followed a release by a median of 2.3 hours, over 29 releases in seven weeks. On 25 December 2026 it still offered 2026.12.16, which two advisories affect.

**Updating**

- `mise self-update` checks a signature, where the release was built, and the digest of the download. It also skips releases that are less than 24 hours old, unless a version is named.
- Homebrew and winget turn `mise self-update` off, so people update with the package manager.
- A plain `min_version` stops an older mise with an error. A `soft` one only warns. mise suggests `soft` for the version you would like people to have.

**Running tasks**

- `mise run` loads the project's tools by itself, so a shell needs no setup beyond finding `mise` on the `PATH`. A Git hook started from a graphical app may not have that `PATH`.
- Tasks in `depends` run at the same time, in no fixed order. A failing one stops the run.
- A `mise.toml` with only a minimum version, plain tool versions and tasks needs no trust. With `[settings]` or `[env]` it does. `mise run` and `mise install` then trust the project by themselves, but a command such as `mise tasks` fails without a terminal, such as when an agent or a script runs it.

**Lock file**

- `mise.lock` has not been experimental since version 2026.2.0. `mise lock` creates it, but only once at least one tool is pinned.
- `mise install --locked` is the strict form for CI. `mise lock --check` finds a lock file that is out of date.
- How much is recorded depends on where a tool comes from. Some entries have a checksum and others only a version.

**With other tools**

- `mise-action` runs mise in GitHub Actions. We found nothing that shows it reads `min_version` from `mise.toml`, so it may need a version of its own.
- Renovate's support for mise covers the tools, but not `min_version`.

## What we observed

Tested on 2026-12-26, on one Mac with Apple silicon, in a fresh clone and without shell activation.

- The script installed the version we named, and did not change `.zshrc`.
- Tasks ran without a trust prompt, also when nobody could answer one.
- With `min_version` at 2026.12.17, version 2026.12.16 refused to run a task. It named both versions, advised `mise self-update` and ended with exit code 1. `mise self-update 2026.12.17` still worked inside that project, and the task ran afterwards.
- When one of the tasks in `depends` failed, the whole run ended with the exit code of that task.
- With no tools pinned, `mise install` passed and created no lock file.

## Limits of the evidence

- mise is covered in much more detail than the other options.
- The delay of package managers other than Homebrew was not checked.
- Nothing was tested on Linux or Windows.
- mise releases almost every day, so check versions and advisories again before relying on them.

## Sources

Read on 2026-12-24 and 2026-12-25 by a research subagent. The list of advisories was checked a second time on 2026-12-26.

- mise: [repository](https://github.com/jdx/mise), [security advisories](https://github.com/jdx/mise/security/advisories) and [releases](https://github.com/jdx/mise/releases)
- mise's documentation at version 2026.12.18: [installing](https://github.com/jdx/mise/blob/v2026.12.18/docs/installing-mise.md), [shell setup](https://github.com/jdx/mise/blob/v2026.12.18/docs/shell-setup.md), [self-update](https://github.com/jdx/mise/blob/v2026.12.18/docs/cli/self-update.md), [configuration](https://github.com/jdx/mise/blob/v2026.12.18/docs/configuration.md), [security](https://github.com/jdx/mise/blob/v2026.12.18/docs/security.md), [tasks](https://github.com/jdx/mise/tree/v2026.12.18/docs/tasks) and [mise.lock](https://github.com/jdx/mise/blob/v2026.12.18/docs/dev-tools/mise-lock.md)
- mise's source code: the [lock command](https://github.com/jdx/mise/blob/v2026.12.18/src/cli/lock.rs)
- [mise-action](https://github.com/jdx/mise-action)
- Homebrew's [formula for mise](https://github.com/Homebrew/homebrew-core/blob/HEAD/Formula/m/mise.rb)
- Renovate's [mise manager](https://docs.renovatebot.com/modules/manager/mise/)
- [just](https://github.com/casey/just)
- [Task](https://github.com/go-task/task)

## Used by

- [COMMANDS.md](../../../COMMANDS.md) and [mise.toml](../../../mise.toml)
