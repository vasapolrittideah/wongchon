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

A Claude Code cloud session needs [other commands](conventions/cloud-sessions.md#preparing-the-clone).

If you already have mise, any way of installing it is fine as long as its version is accepted. On Windows, follow [mise's own instructions](https://mise.jdx.dev/installing-mise.html). We have tested the commands in this file on a Mac, and `mise run check` also on Ubuntu in GitHub Actions. We have not tested them on Windows.

## The commands

| Command | What it does | Changes files |
|---|---|---|
| `mise run setup` | Prepares a fresh clone: installs the tools the project needs and the [Git hooks](#git-hooks). It is safe to run again, such as in a new worktree that [needs installed packages](conventions/branches.md#files-that-git-ignores) | Only what it installs |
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

A new project still has all six commands. One with nothing to run prints a message, such as `No tests yet`, and passes.

- When the first test exists, replace the message with the real command. From then on, it must fail if it finds no tests. The same goes for the other commands.
- The message shows that nothing was checked. See [Verification](conventions/pull-requests.md#verification) for how to report it.

## Tools for each kind of file

| Files | Tool | Settings |
|---|---|---|
| Markdown | [rumdl](https://github.com/rvben/rumdl) | [.rumdl.toml](.rumdl.toml) |
| TOML | [tombi](https://github.com/tombi-toml/tombi) | [tombi.toml](tombi.toml) |
| YAML, including the block at the top of a Markdown file | [ryl](https://github.com/owenlamont/ryl) | [.ryl.toml](.ryl.toml) |
| JSON | [Biome](https://github.com/biomejs/biome) | [biome.json](biome.json) |
| GitHub Actions workflows: does it work? | [arbitre](https://github.com/jdx/arbitre) | [.github/arbitre.yaml](.github/arbitre.yaml) |
| GitHub Actions workflows: is it safe? | [zizmor](https://github.com/zizmorcore/zizmor) | None |
| Python | [Ruff](https://github.com/astral-sh/ruff) | [ruff.toml](ruff.toml) |
| `lefthook.toml` | [lefthook](https://github.com/evilmartians/lefthook), besides tombi | None |
| "Used by" in `docs/research/` | [scripts/check_used_by.py](scripts/check_used_by.py) | None |
| Tests that the trial project is to do | [scripts/check_trial_promises.py](scripts/check_trial_promises.py) | None |

- `lint` also finds links to a file or heading in this repository that does not exist. It always reads the whole repository, because a link can break when another file changes.
- `lint` compares "Used by" in each research file with the links in the other files, by the [rule for that section](AGENTS.md#documents). Each message says what to add, but the script changes no file. It cannot find a file that relies on research without a link to it, an entry whose explanation is wrong, a missing entry for a file that is not Markdown, or an entry that is out of date for a file that is not Markdown or is in `.github/`. The [review](REVIEW.md#who-checks-what) looks for those.
- `lint` finds each file that says `the trial project will test`, by the [rule for these words](docs/principles.md#6-every-rule-earns-its-cost-and-a-guess-is-called-a-guess), when no note for Step 6.2 in `ROADMAP.md` links to that file. The message names the file and the line, and says what to add. It cannot find a promise in other words, a file with two promises and a note for only one of them, or a note that says the wrong things to count. The [review](REVIEW.md#who-checks-what) looks for those.
- `format` can change more than spacing. For example, it renumbers lists and repairs a link whose brackets are swapped, so read what it changed before you commit.
- `format` leaves four mistakes for you to fix, because its own fix could hide a real problem: a skipped heading level, a second main heading, a code block without a language, and a table row with a missing or extra cell. `lint` reports them.
- After `mise run setup`, `format`, `format:check` and `lint` need no network connection, so a failure of another service cannot stop them.
- tombi checks the settings in `mise.toml` and `.rumdl.toml` against copies of the lists from [mise](schemas/mise/schema.json) and [rumdl](schemas/rumdl/rumdl.schema.json), and those in `tombi.toml` against a list built into tombi. ryl, lefthook and Ruff each check their own settings file, so tombi checks only the TOML syntax and format there.
- `lint` fails with `Schema is out of date` if the list of rumdl does not fit the version of rumdl in `mise.toml`. Run `rumdl schema generate` through mise in its folder, and commit the result:

  ```bash
  cd schemas/rumdl && mise exec -- rumdl schema generate
  ```

- Before adding a TOML file for another tool, try a misspelled setting in it, then a wrong value such as text in place of `true`, and run `mise run lint` each time. If either passes, add a command of that tool that finds it to `lint`, or add a copy of its schema to `tombi.toml`, as for mise.
- `lint` misses some mistakes in a workflow, so check these by eye: a misspelled input of an action that arbitre does not know, such as `jdx/mise-action`, and a version in a comment that does not match the commit ID beside it.
- `lint` finds broken JSON and repeated keys, but not a misspelled setting in `renovate.json`. To check the settings, run `npx --package renovate renovate-config-validator --strict --no-global renovate.json`, which needs Node.js.
- Biome does not read `.json5` files, so use `.json`, or `.jsonc` if the file needs comments.
- `lint` does not check the shell commands in a workflow beyond their syntax. Keep them to a single command, such as `mise run check`. Before writing longer ones, pin shellcheck in `mise.toml` and change `--shellcheck=` in the `lint` command to `--shellcheck=shellcheck`. The empty value turns it off.
- A Mac with an Intel chip is not supported, because ryl has no version for it.

How these tools compare with others is in [tooling/formatters-and-linters-markdown.md](docs/research/tooling/formatters-and-linters-markdown.md), [tooling/formatters-and-linters-configuration.md](docs/research/tooling/formatters-and-linters-configuration.md) and [tooling/github-actions-workflow-checkers.md](docs/research/tooling/github-actions-workflow-checkers.md).

`mise.toml` pins the exact version of each tool, and `mise.lock` records a checksum for each system. After changing a version, run `mise lock` and commit both files.

### Updates from Renovate

[Renovate](https://docs.renovatebot.com/), a GitHub app from the company Mend, opens pull requests for new versions of the tools in `mise.toml` and of the actions in the workflows. Its settings are in [renovate.json](renovate.json).

- It opens pull requests on Mondays, Bangkok time, and takes only versions that have been out for at least seven days.
- Small updates come together in one pull request. Each major version gets its own. At most two are open at once.
- It opens a security update the next time it runs, whatever the day, the age of the version or the number of open pull requests. It learns about them from GitHub's [Dependabot alerts](conventions/repository-settings.md#dependabot-alerts-and-renovate), which do not cover the tools in `mise.toml` or actions pinned to a commit ID.
- It never merges. A person decides, as for [any other pull request](conventions/merging.md#who-merges).
- It does not update the [list of settings of rumdl](#tools-for-each-kind-of-file). If a new version of rumdl changes that list, the check of the pull request fails until someone generates the list again on its branch.
- It does not update [mise itself](#the-version-of-mise).
- It writes its own descriptions, so CI [does not check them](#the-description-of-a-pull-request).
- When installing the app, choose "Only select repositories" and pick the ones that need it, so that it cannot change the others.

**Why:** one group each week costs one review instead of many, but one bad update holds back the whole group. The schedule allows the whole of Monday, because Mend may run Renovate only once a day and does not say at what hour. Seven days gives others time to find a broken or harmful release. It is a starting value, not a number from a source. See [tooling/dependency-updaters.md](docs/research/tooling/dependency-updaters.md).

## Scripts

Write a command that fits on one line in `mise.toml`. Write anything longer as a Python script in `scripts/`, with its tests beside it in `test_<name>.py`. `mise run test` finds them.

- Use only what comes with Python, so that a script needs no packages.
- Python and Ruff are pinned in `mise.toml`. Start a script through mise, such as `mise exec -- python scripts/check_subject.py title 'docs: add a rule'`, so that it does not run with another version from your computer.
- Do not write scripts in Bash.

This is about the scripts of this repository. The language of the Claude Code plugin is not chosen yet.

**Why:** our first script was in Bash. It counted Thai text wrongly when the computer's language settings were not UTF-8, let two scopes through, and had a test that sometimes crashed. Python needed no extra work for these cases, and mise gives everyone the same version. The cost is a larger download, and about 0.02 seconds more for each commit. See [tooling/script-languages.md](docs/research/tooling/script-languages.md).

## Git hooks

[lefthook](https://github.com/evilmartians/lefthook) runs these quick checks on your computer. They are defined in [lefthook.toml](lefthook.toml), and `mise run setup` installs them once for a clone and all its worktrees.

| When | What runs | If it fails |
|---|---|---|
| Before a commit is saved | [scripts/check_subject.py](scripts/check_subject.py) checks the message against the [subject rules](conventions/commits.md#subject) | There is no commit. Fix the message and commit again |
| Before a commit is saved | [scripts/scan_secrets.py](scripts/scan_secrets.py) looks for passwords and keys in the staged changes and the message, with [betterleaks](https://github.com/betterleaks/betterleaks) | There is no commit. Follow [conventions/secrets.md](conventions/secrets.md#when-the-scan-finds-something) |
| Before a push | `mise run check` | Nothing is pushed. Fix the problem, commit and push again. If the failure is also on `main`, [fix `main` first](conventions/merging.md#when-mise-run-check-fails-on-main) |

- Before a commit, a hook looks only for secrets in files, so work can be saved while `mise run check` still fails.
- The check before a push reads the files in the folder, including changes that are not committed. The result on GitHub is the one that counts.
- The check before a push does not run when the last commit is marked [`wip:`](conventions/commits.md#unfinished-work), so unfinished work can be pushed.
- Do not skip a hook with `--no-verify` or `LEFTHOOK=0`. If a hook is wrong, fix the hook.
- After a change to `lefthook.toml` that adds a hook or changes how lefthook starts, run `mise run setup` again.
- A branch from before the hooks existed may not be able to commit, because its `mise.toml` does not have lefthook. [Update it from `main`](conventions/branches.md#updating-from-main).

**Why:** a hook reports a mistake before anyone else sees it, but anyone can skip it, so GitHub checks the files and the title again. The full check runs before a push and not before each commit, because lefthook hides changes that are not staged while it checks a commit, and [can delete a stash of another worktree](https://github.com/evilmartians/lefthook/issues/1619). It does this only in the `pre-commit` hook, so both checks before a commit use `commit-msg`. Secrets cannot wait for the push, because removing one from a saved commit means changing that commit. See [version-control/git-hook-managers.md](docs/research/version-control/git-hook-managers.md).

## In GitHub Actions

The workflow [pull-request-checks.yml](.github/workflows/pull-request-checks.yml) runs `mise run check` on every pull request, checks the [description](#the-description-of-a-pull-request), looks for a [`plan.md`](#a-planmd-in-a-pull-request), and checks the title and looks for secrets with the same scripts as the Git hook. The scan for secrets reads every commit of the pull request, not only the result. The workflow runs again after each push and each time the title or description is edited. GitHub tests the branch together with `main`, and does not start the workflow while there is a merge conflict. The [ruleset on `main`](conventions/repository-settings.md#the-ruleset-on-main) stops a merge until this check passes.

Several runs for the same commit do not cancel each other. Each one runs to its end, and the newest one decides. If a person cancels the newest run by hand, the pull request stays blocked until that run is started again with `gh run rerun <run-id>`. `gh pr checks` may show only an older run that passed. This prints the newest run for a commit:

```bash
gh run list --workflow pull-request-checks.yml --commit <full-commit-id> --json databaseId,conclusion,status --jq 'max_by(.databaseId)'
```

**Why:** a push and an edit of the description at the same moment start two runs, and GitHub does not guarantee their order. When runs still cancelled each other, the older one once cancelled the newest one and blocked the merge. The cost is that runs for outdated commits also run to the end, about half a minute each. See [tooling/github-actions-and-required-checks.md](docs/research/tooling/github-actions-and-required-checks.md#what-we-observed).

### The description of a pull request

[scripts/check_description.py](scripts/check_description.py) compares the description with the [rules for it](conventions/pull-requests.md#description), also in a draft: the `Closes` line, the sections and their order, the length of Summary, and the results under Verification. Each message says how to repair the problem. Edit the description, which starts a new run. A run that is started again reads the old description.

It does not find these, so the author and the [review](REVIEW.md) look for them:

- a text that is wrong or leaves something out
- a missing `Closes` line when the name of the branch has no issue number, such as `claude/<name>` in a cloud session
- a missing or wrong link to `spec.md`, or a missing line with a yes under it
- a missing [closing line](CONTRIBUTING.md#text-written-by-an-agent) of an agent
- a list of files in Summary
- text between the first line and Summary
- anything under Verification that is not a bullet at the left edge, such as a numbered or indented item with a checkbox or an emoji

It usually counts too few sentences rather than too many. For example, it misses one that starts with a lowercase letter. The exception is an abbreviation that the script does not know, such as "dept.", which can count as an end. If a branch for work without an issue starts with a number, such as `chore/2026-report`, it takes that for the number of an issue.

It skips a pull request that `renovate[bot]` opened, also after someone else pushed to that branch. It checks every other bot, until a person adds one to the script.

It also skips a branch whose name starts with `release-please--branches--`, because [release-please](conventions/releases.md#the-release-tool) keeps the release notes in the description. The name is all that it looks at, since the tool uses the account of a person. Someone who gives another branch such a name therefore gets around this check.

**Why:** the length of Summary was the part of the format that descriptions broke most often. Of 15 pull requests whose summary was too long in some version, 7 were merged that way. The number in the branch shows whether an issue is needed, so nobody has to write that down. A false alarm blocks a merge, which is why the count of sentences usually errs in the other direction. The script reads the file with the event, because a long description may not fit in an environment variable. See [pull-requests/descriptions.md](docs/research/pull-requests/descriptions.md#what-we-observed) and [tooling/github-actions-and-required-checks.md](docs/research/tooling/github-actions-and-required-checks.md).

### A `plan.md` in a pull request

[scripts/check_plan.py](scripts/check_plan.py) fails if the merge would bring a `plan.md` in `docs/active-work/` to `main`, at any depth and in capital or small letters. The file belongs [only on the work branch](conventions/work-documents.md#where-they-live). The message names the file and says what to do.

- **A draft fails too** as long as it holds the file. The other steps still run and report.
- **It is not part of `mise run check`,** because the [hook before a push](#git-hooks) runs that command, and a work branch with a `plan.md` has to be pushed.
- **It does not find** a plan with another name or in another folder, a `spec.md` of medium work, or a folder that should have been deleted. The author [looks for the last two](conventions/pull-requests.md#before-asking-for-review).

**Why:** the rule has no exception, so a script can check it. No `plan.md` had reached `main` by 2026-12-30, so this is a cheap guard and not the repair of a mistake that keeps coming back. A check that skipped drafts would leave a gap, because marking a draft as ready does not start the workflow. That is our reading of GitHub's documentation, and we have not tested it. See [pull-requests/size-and-drafts.md](docs/research/pull-requests/size-and-drafts.md).

## The version of mise

`min_version` in `mise.toml` stops an older mise with an error. Raise it only for a security fix or for something the project needs, and in the same pull request:

1. Change `version` in [pull-request-checks.yml](.github/workflows/pull-request-checks.yml) to the same number. Nothing reports a newer number there.
2. Replace the list of settings that tombi uses for `mise.toml` with the one of that version. Run this in the root folder of the repository:

   ```bash
   curl -fsSL "https://raw.githubusercontent.com/jdx/mise/v$(sed -n 's/^min_version = "\(.*\)"$/\1/p' mise.toml)/schema/mise.json" -o schemas/mise/schema.json
   ```

   Do not edit or format the file, so that it stays an exact copy. Biome skips it for this reason.

To update mise, run `mise self-update <version>`. Name the version here too, because mise skips releases that are less than 24 hours old. If you installed mise with a package manager, update it there. A package manager can be behind, so its newest version may not be accepted yet.

**Why:** fixed names mean that nobody has to search for the right command, and a failing name such as `format:check` says what to do next. Security problems in mise are found often, and an agent can miss a warning, so an old version stops instead. See [tooling/command-names.md](docs/research/tooling/command-names.md) and [tooling/command-runners.md](docs/research/tooling/command-runners.md).
