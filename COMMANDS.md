# Commands

Every project has the same six commands, whatever its language. People, agents, Git hooks and CI all run these, so there is one answer to "how do I check this?"

[mise](https://mise.jdx.dev/) runs them. They are defined in [mise.toml](mise.toml).

## Set up a fresh clone

1. **Install mise.** On macOS and Linux, run this in the root folder of the repository. It installs the oldest version that the project accepts, which it reads from `mise.toml`:

   ```bash
   curl -fsSL https://mise.run | MISE_VERSION="v$(sed -n 's/^min_version = "\(.*\)"$/\1/p' mise.toml)" sh
   ```

   Always name the version. Without one, the script takes a release that is at least 24 hours old, which can be older than the project accepts.
2. **Check that `mise --version` works.** If the command is not found, add `~/.local/bin` to your `PATH`. Nothing else in your shell needs to change.
3. **Prepare the project:**

   ```bash
   mise run setup
   ```

If you already have mise, any way of installing it is fine as long as its version is accepted. On Windows, follow [mise's own instructions](https://mise.jdx.dev/installing-mise.html). We have tested the commands in this file on a Mac, and `mise run check` also on Ubuntu in GitHub Actions. We have not tested them on Windows.

## The commands

| Command | What it does | Changes files |
|---|---|---|
| `mise run setup` | Prepares a fresh clone, including the tools the project needs. It is safe to run again | Only what it installs |
| `mise run format` | Fixes the format of files | Yes |
| `mise run format:check` | Reports format problems. Fix them with `mise run format` | No |
| `mise run lint` | Reports mistakes that a tool can find without running the project | No |
| `mise run test` | Runs the tests | No |
| `mise run check` | Runs `format:check`, `lint` and `test` | No |

- Write `mise run lint`, not `mise lint`. A later version of mise could add a command of its own with the same name.
- Do not rename a command or leave one out. A project may add others.
- A command must fail when it finds a problem, so that agents, hooks and CI can stop.
- `check` must never run `format`, because a check does not change files.

### When there is nothing to run yet

A new project still has all six commands. One with nothing to run prints a message, such as `No tests yet`, and passes. Here, that is only `test`.

- When the first test exists, replace the message with the real command. From then on, it must fail if it finds no tests. The same goes for the other commands.
- The message shows that nothing was checked. See [Verification](conventions/pull-requests.md#verification) for how to report it.

## Tools for each kind of file

| Files | Tool | Settings |
|---|---|---|
| Markdown | [rumdl](https://github.com/rvben/rumdl) | [.rumdl.toml](.rumdl.toml) |
| TOML | [tombi](https://github.com/tombi-toml/tombi) | [tombi.toml](tombi.toml) |
| YAML, including the block at the top of a Markdown file | [ryl](https://github.com/owenlamont/ryl) | [.ryl.toml](.ryl.toml) |
| GitHub Actions workflows: does it work? | [arbitre](https://github.com/jdx/arbitre) | [.github/arbitre.yaml](.github/arbitre.yaml) |
| GitHub Actions workflows: is it safe? | [zizmor](https://github.com/zizmorcore/zizmor) | None |

- `lint` also finds links to a file or heading in this repository that does not exist. It always reads the whole repository, because a link can break when another file changes.
- `format` can change more than spacing. For example, it renumbers lists and repairs a link whose brackets are swapped, so read what it changed before you commit.
- `format` leaves four mistakes for you to fix, because its own fix could hide a real problem: a skipped heading level, a second main heading, a code block without a language, and a table row with a missing or extra cell. `lint` reports them.
- `format`, `format:check` and `lint` need a network connection. tombi downloads the lists of allowed settings and keeps them for a day. Without them the commands fail instead of skipping the check.
- `lint` misses some mistakes in a workflow, so check these by eye: a misspelled input of an action that arbitre does not know, such as `jdx/mise-action`, and a version in a comment that does not match the commit ID beside it.
- `lint` does not check the shell commands in a workflow beyond their syntax. Keep them to a single `mise run`. Before writing longer ones, pin shellcheck in `mise.toml` and change `--shellcheck=` in the `lint` command to `--shellcheck=shellcheck`. The empty value turns it off.
- A Mac with an Intel chip is not supported, because ryl has no version for it.

`mise.toml` pins the exact version of each tool, and `mise.lock` records a checksum for each system. After changing a version, run `mise lock` and commit both files.

## In GitHub Actions

The workflow [check.yml](.github/workflows/check.yml) runs `mise run check` on every pull request. GitHub tests the branch together with `main`, and does not start the workflow while there is a merge conflict. The [ruleset on `main`](conventions/merging.md#the-ruleset-on-main) stops a merge until this check passes.

If the check fails because tombi could not download its lists, run it again with `gh run rerun <run-id> --failed`.

## The version of mise

`min_version` in `mise.toml` stops an older mise with an error. Raise it only for a security fix or for something the project needs, and change `version` in [check.yml](.github/workflows/check.yml) to the same number. Nothing reports a newer number there.

To update mise, run `mise self-update <version>`. Name the version here too, because mise skips releases that are less than 24 hours old. If you installed mise with a package manager, update it there. A package manager can be behind, so its newest version may not be accepted yet.

**Why:** fixed names mean that nobody has to search for the right command, and a failing name such as `format:check` says what to do next. Security problems in mise are found often, and an agent can miss a warning, so an old version stops instead.
