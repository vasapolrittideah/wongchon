# Intent: plugin skeleton and setup

Author: Vasapol Rittideah

Status: `Approved`

## Problem

Nobody can install `wongchon` in another project yet. Its skills, hooks, scripts, review roles, subagents, and conventions are at the root of this repository. The plugin has no manifest and no marketplace entry, and a project has no command that sets it up. Each copied skill and review role keeps its own copy of the license of its source. The checks that earlier decisions promise do not exist yet: Vale, markdownlint, the check of new code comments, the validation of the plugin, the check of standard library imports, the check of third-party records, and the check of stage skill names. This repository also has no `ARCHITECTURE.md`. The review guard blocks `gh pr create` for a PR whose title has a path or a command in backticks, although the commit message conventions require such titles. The PRs of this change need them.

This change is the last change of phase 5 of the [Roadmap](../../ROADMAP.md#phases). The verify phase needs a plugin that installs in a project of another stack, because its evals run there.

## Outcome

- The plugin installs from the marketplace of this repository into another project. The `ponytail` plugin that it depends on is installed without a separate install command.
- A person runs the setup command 1 time in a project. The command opens a PR with the configuration of the project, `AGENTS.md`, and the labels of the project.
- The checks of the plugin run in the CI of the project, and the stage skills and hooks work there.
- This repository keeps running its own stages, hooks, review roles, and checks after the files move into the plugin.
- Each third-party source has 1 license file, instead of 1 copy next to each skill and role.
- The plugin has the other 4 skills of the build phase.
- The CI of this repository checks prose, Markdown, new code comments, the plugin, and the rules that earlier decisions promise.
- `ARCHITECTURE.md` states the parts of the plugin, the reasons, and the rules.
- The agent opens a PR whose title has code in backticks, when the PR text has the approval stamp of the writing reviewer.

## Success criteria

- S1: The maintainer installs the plugin from the marketplace of this repository in a new TypeScript repository with no code. After `/wongchon:setup`, `ponytail` is installed there without a separate install command of the maintainer.
- S2: In that repository, `/wongchon:setup` opens a PR with the configuration of the project, `AGENTS.md` with its `CLAUDE.md` link, and the labels. On the first PR after the setup PR merges, the `PR metadata` job, the `Stage gate` job, and the check of new code comments run and pass.
- S3: In that repository, each stage skill loads and opens the conventions that it links, and the Git guard and the review guard block the commands that they block in this repository.
- S4: This repository runs its stages, hooks, review roles, and checks from the plugin files, and each existing test passes.
- S5: In this repository, a PR that breaks the rule of one of these checks fails it, and the ruleset of `main` requires each check. The checks are Vale, markdownlint, the check of new code comments, the validation of the plugin, the check of standard library imports, the check of third-party records and license files, and the check of stage skill names.
- S6: Each third-party source has exactly 1 license file, no skill or review role has its own copy, and each copied skill, the 4 new skills included, has its record.
- S7: `ARCHITECTURE.md` states the parts of the plugin, how they connect, the reasons, and the rules, and each rule names its check.
- S8: Each commit scope of a stage in the configuration of this repository lists the paths of its files.
- S9: The review guard allows `gh pr create` and `gh pr edit` with backticks inside a quoted title, when the PR text has the approval stamp of the writing reviewer. It still blocks a command substitution outside quotes.

## Affected users and systems

- The maintainer creates the TypeScript repository, installs the plugin there, runs the setup command, and makes the new checks required in the ruleset of `main`.
- This repository moves its skills, hooks, scripts, review roles, subagents, and conventions into the plugin, and its links, hooks, and CI change to match.
- The TypeScript repository gets the plugin, its configuration, `AGENTS.md`, its labels, and the CI of the checks of the plugin.
- Each project that installs the plugin later gets the setup command and the CI of the checks of the plugin.

## Constraints

- The review time of the maintainer is the main limit, as the [Version 1](../../ROADMAP.md#version-1) section of the roadmap states.
- Follow the Distribution, Skills, Prose checks, Code comments, Project documents, Setup command, Plugin layout, Stage skill names, and Protected checks decisions in the [Decisions](../../ROADMAP.md#decisions) section of the roadmap.
- Do the work that the [Phases](../../ROADMAP.md#phases) section of the roadmap gives to this change in the phase 5 row, such as markdownlint, 1 license file for each source, and `ARCHITECTURE.md`.
- The plan of this change comes from the `plan` skill, and each of its Issues from the `build` skill, without an edit of these skills or the plan convention to make them work, as R15 in the [Requirements](../specs/build-plans-and-tasks.md#requirements) section of the `build-plans-and-tasks` spec states.
- The agent does not create repositories or change the settings or rulesets of a repository.
- Write each rule, convention, and skill so that it works in a project of any stack.

## Out of scope

- A real change through the stages from intent to verify in the TypeScript repository, which comes in the verify phase and the release of version 1
- A link from this repository to the TypeScript repository as a Git submodule, which the verify phase decides
- Vale and markdownlint in the projects that install the plugin, which come after version 1
- The ruleset of the TypeScript repository
- The follow-up Issues that the triage of this change left to wait: #68, #81 to #87, #89, and #93 to #95

## Open questions

The design stage decides these questions:

- Does a link with `${CLAUDE_PLUGIN_ROOT}` in a skill open a convention outside the folder of the skill?
- Does Claude Code install `ponytail` from another marketplace as a dependency, or does the setup command install it?
- How does the CI of a project run the checks of the plugin at the installed version?
- How does this repository use its own plugin files after the move?

## Answers

| Question | Reply |
| --- | --- |
| Which open follow-up Issues of the area join the change? | #80, #88, #90, #91, and #92 join, because they depend on the plugin layout or the license files, or an earlier decision waits for them. The other Issues wait. |
| What result shows that the change succeeds? | The maintainer installs the plugin from the marketplace of this repository in a new repository of another stack, runs `/wongchon:setup`, and gets a PR with the configuration, `AGENTS.md`, and the labels. The stage skills load their conventions and the hooks block there. A real change from intent to verify there comes later. |
| Is the sample project of the verify phase the same repository, and where is it? | It is a separate GitHub repository, because the setup command must open a PR and create labels in it. This change only links it. The verify phase decides whether it becomes a Git submodule in `examples/`, because a submodule adds steps to each worktree and to CI, and only the evals need a pinned commit. |
| Which stack does the sample project use, and who creates it? | TypeScript, which differs from Go and from the Python of the plugin scripts. The maintainer creates the repository. |
| Does the change split into 2 changes? | No. It stays 1 change, as the roadmap states, with about 12 Issues. |
| Does the CI of the project run the checks of the plugin in this change? | Yes. A hook only finds mistakes, and the CI enforces the gates. So the first PR after the PR of the setup command shows the jobs of the plugin, and they pass. The jobs do not run on the PR of the setup command, because a `pull_request_target` workflow runs only from the default branch. |
| Which new checks run in a project that installs the plugin? | `PR metadata`, `Stage gate`, and the check of new code comments run in each project. Vale and markdownlint run only in this repository until after version 1. The validation of the plugin and the checks of imports, third-party records, stage skill names, and changed check files run only in this repository, because they check the plugin. The ruleset of `main` of this repository requires each of them. |
| Does #100 join the change? | Yes. The PR titles that the build stage of this change opens name paths and commands in backticks, as the commit message conventions state. The review guard blocks such a title. The fix comes before the first PR that needs it. |
