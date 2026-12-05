# Spec: plugin skeleton and setup

Author: Vasapol Rittideah

Status: `Approved`

Intent: [`docs/intents/plugin-skeleton-and-setup.md`](../intents/plugin-skeleton-and-setup.md)

## Current state

The skills, subagents, hooks, scripts, review roles, and conventions are at the root of this repository, in `skills/`, `agents/`, `hooks/`, `scripts/`, `reviewers/`, and `docs/conventions/`. `.claude/skills/` and `.claude/agents/` link to them, and `.claude/settings.json` runs the hooks from `hooks/`. The repository has no plugin manifest and no marketplace, as [ADR-0001](../adrs/0001-distribute-as-the-wongchon-plugin.md) and [ADR-0017](../adrs/0017-keep-the-plugin-in-a-plugin-folder.md) wait for them. `scripts/review.py` reads each role file from the default branch, as [ADR-0021](../adrs/0021-isolate-each-review-role-with-safe-mode.md) states, and the protected jobs of [ADR-0026](../adrs/0026-run-pr-data-checks-from-main-with-pull-request-target.md) run from `main`. Each copied skill and the code reviewer keep a copy of their license, as [ADR-0006](../adrs/0006-copy-agent-skills-and-depend-on-ponytail.md) states.

[ADR-0015](../adrs/0015-set-up-a-project-with-wongchon-setup.md) names the setup command, [ADR-0007](../adrs/0007-check-prose-with-skills-vale-and-a-reviewer.md) and [ADR-0008](../adrs/0008-write-no-code-comments-by-default.md) wait for Vale and the check of code comments, and [ADR-0011](../adrs/0011-require-4-project-documents.md) requires `ARCHITECTURE.md`. The stage scopes of `.wongchon/config.json` have no paths. The review guard blocks each `gh pr create` whose title has a backtick ([#100](https://github.com/vasapolrittideah/wongchon/issues/100)).

## Requirements

| ID | Requirement | Criterion | Proof |
| --- | --- | --- | --- |
| R1 | Given a new repository without `ponytail`, when the maintainer adds the marketplace of this repository and installs `wongchon`, then Claude Code installs `ponytail` from the same marketplace and both plugins load. | S1 | Manual check in the TypeScript repository |
| R2 | Given that repository, when the maintainer runs `/wongchon:setup` and answers its questions, then it opens 1 PR with the files of the Setup skill part and creates the labels. | S2 | Manual check in the TypeScript repository |
| R3 | Given the first PR in that repository after the PR of the setup merges, when CI runs, then the `PR metadata`, `Stage gate`, and `Code comments` jobs run from the pinned commit of this repository and pass. | S2 | Manual check of the CI run |
| R4 | Given that repository, when the agent runs each stage skill, then the skill reads each convention that it links. | S3 | Manual check in the TypeScript repository |
| R5 | Given that repository, when the agent runs a command that the Git guard or the review guard blocks in this repository, then the hook of the plugin blocks it. | S3 | Manual check in the TypeScript repository |
| R6 | Given a review script outside the repository under review, when it runs a role, then it reads the role file next to the script. Given a review script inside that repository, then it reads the role file from the default branch. | S3, S4 | Unit test |
| R7 | Given each relative link in a Markdown file under `plugin/`, when the plugin check runs, then it fails on a link whose target is missing or outside `plugin/`. | S3, S4 | Unit test |
| R8 | Given this repository after the move, when the agent runs a stage skill, a hook, a review role, or a check, then it runs the files under `plugin/`, and each existing test passes. | S4 | Unit test and CI |
| R9 | Given the existing protected jobs and the commands that the Git guard and the review guard block, when this change merges, then each job keeps its job name and its result, and each guard blocks the same commands. | S4 | Unit test and CI |
| R10 | Given an added line of a code file with a comment that the Code comments check part does not allow, or with `TODO`, `FIXME`, `HACK`, or `shortcut:`, when the `Code comments` job runs, then it fails and names the file and the line. An allowed directive passes. | S2, S5 | Unit test |
| R11 | Given a Markdown file that breaks a rule of the Vale style or of the markdownlint configuration, when the `Prose` or `Markdown` job runs, then the job fails. | S5 | CI run on test files |
| R12 | Given a script or a hook under `plugin/` that imports a module outside the standard library and outside `plugin/`, when the plugin check runs, then it fails and names the file and the module. | S5 | Unit test |
| R13 | Given a skill folder that has no row in `THIRD_PARTY.md` and whose name is not a stage name, `plan`, or `setup`, or given a row without its license file, a license file without a row, or a `LICENSE` file under `skills/` or `reviewers/`, when the plugin check runs, then it fails and names the case. | S5, S6 | Unit test |
| R14 | Given a manifest or a marketplace that `claude plugin validate` rejects, when the `Plugin` job runs, then the job fails. | S5 | CI run |
| R15 | Given each new job of R10 to R14, and each check that the Project checks workflow part renames, when that job or check passed on `main` once, then the ruleset of `main` requires it. | S5 | Manual check by the maintainer |
| R16 | Given the 4 skills of the Copied skills part, when they are in `plugin/skills/`, then each has a row in `THIRD_PARTY.md` with its changes. | S6 | Unit test of R13 and the review of the PR |
| R17 | Given `ARCHITECTURE.md`, when the artifact reviewer reviews it, then it follows the architecture convention, and each rule names its check. | S7 | Manual check by the artifact reviewer |
| R18 | Given `.wongchon/config.json`, when this change merges, then each stage scope has the paths of the Commit scopes part. | S8 | Manual check |
| R19 | Given `gh pr create` or `gh pr edit` with backticks inside a single-quoted title and the approval stamp of the PR text, when the review guard runs, then it allows the command. A backtick outside quotes or inside double quotes still blocks it. | S9 | Unit test |

## Design

### Plugin layout

`plugin/` holds `.claude-plugin/plugin.json`, `skills/`, `agents/`, `hooks/`, `scripts/`, `reviewers/`, `conventions/`, and `licenses/`, as [ADR-0039](../adrs/0039-move-the-conventions-into-the-plugin.md) states. The tests stay next to their scripts and hooks. `docs/` keeps the intents, specs, plans, and ADRs of this repository. Each skill and agent links a convention as `${CLAUDE_PLUGIN_ROOT}/conventions/<file>.md`, which Claude Code replaces with the path of the installed plugin. The move updates the links of each accepted ADR and each merged intent, spec, and plan to a moved file. This change makes the ADR, intent, spec, and plan conventions allow this edit and no other, as ADR-0039 states.

### Manifest and marketplace

`plugin/.claude-plugin/plugin.json` has `name: wongchon`, `version`, `description`, `author`, and `dependencies: ["ponytail"]`. `.claude-plugin/marketplace.json` at the root lists `wongchon` with `source: ./plugin` and `ponytail` with a GitHub source of `DietrichGebert/ponytail` at a pinned commit, as [ADR-0040](../adrs/0040-list-ponytail-in-the-marketplace-of-wongchon.md) states. A bare dependency name resolves in the same marketplace, so the install of `wongchon` installs `ponytail`. `plugin/hooks/hooks.json` registers both guards for `PreToolUse` on `Bash`, with `python3 "${CLAUDE_PLUGIN_ROOT}/hooks/<name>.py"`, and the messages of the review guard name the absolute path of `scripts/review.py`.

### This repository

`.claude/skills/` and `.claude/agents/` link to the folders under `plugin/`, and `.claude/settings.json` runs `plugin/hooks/git_guard.py` and `plugin/hooks/review_guard.py`, as [ADR-0041](../adrs/0041-load-the-plugin-files-of-this-repository-in-place.md) states. This repository does not install its own plugin, so the hooks run once.

### Review script and review guard

`plugin/scripts/review.py` finds the role folder next to the script. If that folder is inside the Git repository under review, it reads the role file from the default branch, as before. Otherwise it reads the file on disk, because a change cannot edit the installed plugin, as [ADR-0042](../adrs/0042-read-role-files-from-the-installed-plugin-in-a-project.md) states. `plugin/hooks/review_guard.py` treats a backtick inside single quotes as text. A backtick outside quotes or inside double quotes still marks a command substitution.

### Setup skill

`plugin/skills/setup/SKILL.md` has `disable-model-invocation: true`, as [ADR-0043](../adrs/0043-write-the-project-files-and-checks-workflow-in-setup.md) states. It asks the user for the commit scopes, the language of the conversation, a paragraph about the project, and the GitHub Project, if any. It then creates the branch `chore/wongchon-setup` and opens 1 PR with the label `type:chore` that adds these files:

| File | Content |
| --- | --- |
| `.wongchon/config.json` | `version`, `commit.scopes`, and `github.project` if the user has one |
| `AGENTS.md` and `CLAUDE.md` | A template of the plugin with the project paragraph, the language, the delivery authority, the Git workflow, the checks, and the review roles. `CLAUDE.md` is a symbolic link to `AGENTS.md`. An existing `AGENTS.md` gets a `wongchon` section at its end. |
| `.claude/settings.json` | The deny rules of this repository |
| `.github/workflows/wongchon.yml` | A `pull_request_target` workflow that calls the project checks workflow at the commit of the installed plugin |
| `.github/pull_request_template.md` | The template of the pull request conventions |

It also creates the `type:*` labels, `breaking`, and 1 `area:<scope>` label for each scope, as the GitHub label conventions state. It does not write `CONSTRAINTS.md` or `ARCHITECTURE.md`, and it does not change the GitHub settings or rulesets of the repository.

### Project checks workflow

`.github/workflows/project-checks.yml` is a reusable workflow with the jobs `PR metadata`, `Stage gate`, and `Code comments`, as [ADR-0050](../adrs/0050-run-the-checks-of-a-project-in-a-reusable-workflow-after-setup.md) states. Each job checks out the repository of the caller at its default branch, fetches the head of the PR as data, and checks out this repository at `job.workflow_sha` to run the scripts. The protected checks workflow of this repository calls it with `./` from the job `Project checks`, and keeps `Check changes` and the jobs of the Repository checks part. The checks of the called jobs are named `Project checks / PR metadata`, `Project checks / Stage gate`, and `Project checks / Code comments`, and each job keeps its job name.

### Code comments check

`plugin/scripts/check_comments.py <base> --head <sha>` reads the added lines of each changed file that does not end in `.md`, as [ADR-0045](../adrs/0045-check-new-code-comments-by-file-extension.md) states. It finds comments by the extension: `#` in `.py`, `.sh`, `.yml`, `.yaml`, `.toml`, and `.rb`, and `//` or `/*` in `.ts`, `.tsx`, `.js`, `.jsx`, `.go`, `.java`, `.c`, `.rs`, `.swift`, and `.kt`. It reads Python with `tokenize` and skips markers in strings in the other languages. It allows a shebang on line 1, an encoding line, and the directives `noqa`, `type: ignore`, `pragma`, `eslint-disable`, `@ts-expect-error`, `prettier-ignore`, `nolint`, `//go:`, `SPDX-License-Identifier`, and `yaml-language-server`. It leaves doc comments and docstrings to the code reviewer, and fails on `TODO`, `FIXME`, `HACK`, and `shortcut:` in each comment. It exits with `0` for a pass and `1` for a failure.

### Repository checks

The protected checks workflow of this repository adds 3 jobs, as [ADR-0046](../adrs/0046-run-the-checks-of-this-repository-as-protected-jobs.md) states. Each job runs from `main` and reads the head of the PR as data.

| Job | Contract |
| --- | --- |
| `Prose` | Vale at a pinned version with a checked SHA-256, with the style `.vale/styles/Wongchon/` from the English prose conventions and the words of the `humanizer` skill, on each changed Markdown file |
| `Markdown` | `markdownlint-cli2` through its action at a pinned commit, as [ADR-0049](../adrs/0049-check-markdown-with-markdownlint-cli2.md) states, with a configuration that follows the Markdown conventions, on each changed Markdown file |
| `Plugin` | `claude plugin validate` on the root and on `plugin/`, and `plugin/scripts/check_plugin.py` |

`check_plugin.py` checks the rules of R7, R12, and R13, and that each link of `.claude/skills/` and `.claude/agents/` and each hook command of `.claude/settings.json` points under `plugin/`. It reads imports with `ast`, and takes the standard library from `sys.stdlib_module_names`. Vale and markdownlint run only in CI. Each check enters in the order of the [Phases](../../ROADMAP.md#phases). First comes a script with tests, and then a command in the Checks of `AGENTS.md`, which step 8 of the `build` skill runs. Then comes a protected job, and last a required job of the ruleset.

### License files

`plugin/licenses/` holds 1 file for each source, `agent-skills.LICENSE`, `humanizer.LICENSE`, and `SimpleEnglish.LICENSE`, as [ADR-0047](../adrs/0047-keep-1-license-file-for-each-source.md) states. A rule of the plugin check covers the records, the license files, and the skill names, as [ADR-0048](../adrs/0048-check-the-records-licenses-and-skill-names-together.md) states. The License column of each `THIRD_PARTY.md` links the file, and the rules of the `THIRD_PARTY.md` files in `skills/` and `reviewers/` change to match.

### Copied skills

| Skill | Rewrite |
| --- | --- |
| `debugging-and-error-recovery` | Keep reproduce, localize, fix, and guard. The guard is a failing test first, as `test-driven-development` states. Out-of-scope work becomes a follow-up Issue. |
| `code-simplification` | Keep the same behavior. Refactoring goes in its own commit or PR, and the rules of the structure come from `ARCHITECTURE.md`. |
| `git-workflow-and-versioning` | Remove the rules that the branch name, commit message, and pull request conventions replace, and link the conventions. Keep worktrees, checkpoint commits, and conflicts. Remove releases, tags, and changelogs. |
| `frontend-ui-engineering` | Copy as it is, without the links to the skills of the verify phase. |

The examples of each skill have no comments, and the `build` skill does not link the 4 skills.

### Architecture convention

`plugin/conventions/architecture.md` defines `ARCHITECTURE.md` with the sections Parts, Connections, Reasons, and Rules. Each rule has a Check column. `ARCHITECTURE.md` lists no folders and no versions, as ADR-0011 states. This repository writes its `ARCHITECTURE.md` from the Rules of its specs after the plugin layout exists.

### Commit scopes

| Scope | Paths |
| --- | --- |
| `intent` | `plugin/skills/{intent,interview-me,idea-refine}/**`, `plugin/conventions/intents.md` |
| `design` | `plugin/skills/{design,spec-driven-development,api-and-interface-design,documentation-and-adrs,constraint-driven-development}/**`, `plugin/conventions/{specs,adrs,constraints,glossary-entries}.md` |
| `build` | `plugin/skills/{plan,build,planning-and-task-breakdown,incremental-implementation,test-driven-development,debugging-and-error-recovery,code-simplification,git-workflow-and-versioning,frontend-ui-engineering}/**`, `plugin/conventions/{plans,github-issues,architecture}.md` |

The other scopes move their paths under `plugin/`, and `plugin` also covers `.claude-plugin/**`, `plugin/licenses/**`, `plugin/skills/setup/**`, and the skills of all stages.

## Rules

| Rule | Check |
| --- | --- |
| Each file that a skill or an agent reads is under `plugin/`, and each relative link under `plugin/` stays inside it. | `check_plugin.py` in the `Plugin` job |
| Scripts and hooks import only the standard library and modules under `plugin/`. | `check_plugin.py` in the `Plugin` job |
| Each skill is a third-party skill with its record or a skill named after a stage, `plan`, or `setup`, and each source has 1 license file. | `check_plugin.py` in the `Plugin` job |
| New code has no comment that a tool does not read. | The `Code comments` job |

## Boundaries

- Ask first: Add a dependency of the plugin other than `ponytail`, or a job to the project checks workflow.

## Decisions

| Decision | ADR |
| --- | --- |
| The conventions move into `plugin/conventions/`, and the move updates the links of accepted artifacts. | [ADR-0039](../adrs/0039-move-the-conventions-into-the-plugin.md) |
| The marketplace of this repository lists `ponytail` at a pinned commit, and the plugin depends on it by name. | [ADR-0040](../adrs/0040-list-ponytail-in-the-marketplace-of-wongchon.md) |
| This repository loads its plugin files in place, through links and its settings. | [ADR-0041](../adrs/0041-load-the-plugin-files-of-this-repository-in-place.md) |
| The review script reads a role file from the default branch only when the plugin is in the repository under review. | [ADR-0042](../adrs/0042-read-role-files-from-the-installed-plugin-in-a-project.md) |
| `/wongchon:setup` writes the project files, the deny rules, the checks workflow, and the PR template. | [ADR-0043](../adrs/0043-write-the-project-files-and-checks-workflow-in-setup.md) |
| A project runs the checks of the plugin through a reusable workflow at a pinned commit. | [ADR-0050](../adrs/0050-run-the-checks-of-a-project-in-a-reusable-workflow-after-setup.md) |
| A script finds new code comments by the extension of each file, with a list of allowed directives. | [ADR-0045](../adrs/0045-check-new-code-comments-by-file-extension.md) |
| Vale, markdownlint, and the plugin check run as protected jobs of this repository only. | [ADR-0046](../adrs/0046-run-the-checks-of-this-repository-as-protected-jobs.md) |
| The plugin keeps 1 license file for each source. | [ADR-0047](../adrs/0047-keep-1-license-file-for-each-source.md) |
| A rule of the plugin check covers the third-party records, the license files, and the skill names. | [ADR-0048](../adrs/0048-check-the-records-licenses-and-skill-names-together.md) |
| `markdownlint-cli2` checks the Markdown of this repository. | [ADR-0049](../adrs/0049-check-markdown-with-markdownlint-cli2.md) |

## Concerns

| Concern | Resolution |
| --- | --- |
| The heuristic of the comment check can miss or misread a comment outside Python, such as `//` in a regular expression. | The maintainer accepts it. A false result becomes a follow-up Issue. |
| S9 allows backticks inside a quoted title, but the shell runs a backtick inside double quotes as a command substitution. | Only a single-quoted title passes, as R19 states. |
| GitHub puts the name of the calling job before the name of each called job in the check name. So the checks `PR metadata` and `Stage gate` of this repository get the names that the Project checks workflow part states. | The maintainer accepts it. After the first PR that calls the workflow merges, the maintainer changes the required checks of the ruleset to the new names. |
| Vale and markdownlint do not run on the machine of the agent, so a problem shows only in CI. | The maintainer accepts it. The `build` skill marks a PR ready only after CI passes. |

## Assumptions and open questions

- `pull_request_target` works with a reusable workflow, and `job.workflow_sha` names the commit of this repository. The PR of the project checks workflow proves it, and a full workflow that the setup skill writes into the project is the fallback.
- `claude plugin validate` runs in CI without a login. The PR of the `Plugin` job proves it. Otherwise the job checks the manifests with the standard library, and a follow-up Issue tracks the validation.
- The setup skill finds the commit of the installed plugin in the clone of the marketplace. The PR of the setup skill proves it.

## Answers to the intent

| Open question of the intent | Answer |
| --- | --- |
| Does a link with `${CLAUDE_PLUGIN_ROOT}` in a skill open a convention outside the folder of the skill? | Claude Code replaces the variable in the body of a skill with the path of the installed plugin, so the link opens a file under `plugin/`. R4 proves it in the TypeScript repository. |
| Does Claude Code install `ponytail` from another marketplace as a dependency, or does the setup command install it? | Neither. The marketplace of this repository lists `ponytail`, so the install of `wongchon` installs it, as ADR-0040 states. |
| How does the CI of a project run the checks of the plugin at the installed version? | Through the reusable workflow of this repository at the commit of the installed plugin, as ADR-0050 states. |
| How does this repository use its own plugin files after the move? | In place, through `.claude/` links and settings, as ADR-0041 states. |

## Answers

| Question | Reply |
| --- | --- |
| How is `plugin/` laid out, and what happens to the links of old artifacts? | As the Plugin layout part states. All conventions move into `plugin/conventions/`, and the tests stay next to their code. The ADR, intent, spec, and plan conventions allow an edit of the links to a moved file, and the move fixes them. |
| How does this repository use its own plugin? | In place through links and settings, so that an edit on a branch takes effect at once and the hooks run once. The TypeScript repository proves the install. |
| How does the CI of a project run the checks of the plugin? | Through a reusable workflow of this repository at a pinned commit, because the checks then live in 1 place and an update changes 1 commit. A full workflow that setup writes into each project is the fallback. |
| How does the plugin get `ponytail`? | The marketplace of this repository lists `ponytail` at a pinned commit. A dependency on another marketplace stops `wongchon` from loading until the user adds that marketplace. |
| Where does the review script read a role file in a project? | Next to the script in the installed plugin, which a change cannot edit. In this repository it still reads the default branch. |
| What does `/wongchon:setup` write? | The files of the Setup skill part and the labels, in 1 PR. Not `CONSTRAINTS.md`, `ARCHITECTURE.md`, hooks, or the GitHub settings of the repository. |
| How does `ARCHITECTURE.md` come into being? | This change adds the architecture convention and writes the file of this repository. A follow-up Issue adds a task for it to the plans of other projects, because this change does not edit the `plan` skill. |
| Which tools check prose and Markdown? | Vale as a pinned binary with the style of this repository, and `markdownlint-cli2` through its action at a pinned commit. They check Markdown in CI, so the reason against Node in ADR-0007, which is about prose tools on the machine, does not apply. |
| How does the check of new code comments work? | As the Code comments check part states. Doc comments are left to the code reviewer, and a false result of the heuristic becomes a follow-up Issue. |
| How are licenses and third-party records checked? | The plugin keeps 1 license file for each source, and 1 check covers records, licenses, and skill names. The check closes [#91](https://github.com/vasapolrittideah/wongchon/issues/91) and [#92](https://github.com/vasapolrittideah/wongchon/issues/92). |
| Where do the new checks run, and in which order do they enter? | As protected jobs from `main`, in the order of the roadmap: a script, the Checks of `AGENTS.md`, a protected job, and then the ruleset. Vale and markdownlint run only in CI. |
| How are the other 4 skills of the build phase rewritten? | As the Copied skills part states, without links from the `build` skill. |

## References

| Source | What this spec takes from it | Parts read only in a summary |
| --- | --- | --- |
| [Plugins reference](https://code.claude.com/docs/en/plugins/manifest-reference) | The fields of `plugin.json`, `dependencies`, the layout, `hooks/hooks.json`, and where `${CLAUDE_PLUGIN_ROOT}` is replaced | None |
| [Plugin dependencies](https://code.claude.com/docs/en/plugin-dependencies) and [Plugin marketplaces](https://code.claude.com/docs/en/plugins/marketplace-reference) | A bare dependency name resolves in the same marketplace, a relative source, and the failure of a dependency from a marketplace that is not added | None |
| [Plugin loading](https://code.claude.com/docs/en/plugins/loading) | The cache copies only the plugin folder, and a symbolic link outside the plugin fails | None |
| [Skills](https://code.claude.com/docs/en/skills) | `disable-model-invocation`, `${CLAUDE_SKILL_DIR}`, and plugin skill names | The last part of the page |
| [CLI reference](https://code.claude.com/docs/en/cli-reference) | `claude plugin validate` and its exit codes | None |
| [Reusing workflows](https://docs.github.com/en/actions/reference/workflows-and-actions/reusing-workflow-configurations) | The `uses` syntax of a reusable workflow, its token, and `job.workflow_sha` | None |
| [Vale styles](https://vale.sh/docs/topics/styles) and [markdownlint-cli2](https://github.com/DavidAnson/markdownlint-cli2) | Own styles with `StylesPath`, and the configuration and action of markdownlint | None |
