# Roadmap

This roadmap states the purpose of `wongchon`, its sources, its principles and decisions, and the order of the work. Read it before you plan a change in this repository, so that each session starts with the same context.

## Purpose

`wongchon` is a Claude Code plugin that runs an AI-native software development lifecycle (SDLC) in projects of any stack and any business model. An AI-native SDLC is a lifecycle in which AI agents do most of the writing and checking, and people make the decisions at fixed gates.

The maintainer built a working agent workflow in the flowspace-api project, but that workflow depends on Go, a hexagonal architecture, and one product domain. This project takes the parts of that workflow that work in any project, improves them with the sources below, and ships them as a plugin.

The first user is the maintainer, in personal projects with different stacks. The repository is public, but version 1 does not support other users.

## Version 1

Version 1 succeeds when these results are true:

- The maintainer installs the plugin in a greenfield personal project that uses a stack other than Go. A greenfield project is a new project that has no code yet.
- In that project, 1 real change goes through the stages from intent to verify, and nobody edits a file of the plugin during the change.
- The eval suite of the plugin passes.

The review time of the maintainer is the main limit of version 1. Each gate must be a decision that the maintainer can take from a short artifact and the evidence of its checks. A higher use of tokens is acceptable when it saves review time. The design of each change must not assume that a project has no code or no documents, so that support for brownfield projects can come after version 1.

## Sources

| Source | What this project takes from it |
| --- | --- |
| [The AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook) by Louis Claxton, Anthropic, August 21, 2026 | The 6 stages, 1 committed artifact for each stage, a human gate at the end of each stage, hooks that enforce rules instead of conventions alone, and an eval suite that runs when the agent configuration changes |
| [All Code Is Slop (Except Mine)](https://newsfilter.io/interviews/all-code-is-slop-except-mine-lauren-tan-spacexsi-342ba344fb715c56825bd332d28d494c), a summary of a keynote by Lauren Tan (Poteto), November 14, 2026 | Trust in the environment instead of the agent, the conversion of each correction into a deterministic rule, a clean codebase as the main input of agents, code without comments, because comments go out of date and agents copy them, and review of verification artifacts instead of each line of code |
| [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) by Erik Schluntz and Barry Zhang, Anthropic | The evaluator-optimizer, routing, and parallelization patterns that the review roles of flowspace-api use |
| flowspace-api, a private project of the maintainer | The reference implementation: conventions, review roles, approval stamps, the Git guard, and the build modes. Agents read it but never change it. |
| [agent-skills](https://github.com/addyosmani/agent-skills) by Addy Osmani, version 0.6.17, MIT License | Engineering skills that this project copies selectively and rewrites for its stages |

The bundled `simple-english` and `humanizer` skills are also sources. [`skills/THIRD_PARTY.md`](skills/THIRD_PARTY.md) lists their versions and licenses.

## Principles

- Each stage commits 1 artifact, and the next stage reads it. The Git history is the audit trail of each change.
- Trust the environment, not the agent. If a rule must always hold, a deterministic check enforces it, such as a hook, a linter, or a CI check. A convention without a check is advice.
- When the maintainer corrects an agent, turn the correction into a rule, and then into a check where a check is possible.
- Expect verification to be most of the work. Lauren Tan reports that verification uses about 70% of the daily tokens of her team. Each stage skill ends with the checks of its own stage, and the maintainer reviews the evidence of the checks.
- A change cannot edit its own checks. Hooks and CI read their checks from `main`, not from the branch that they check.
- Put each instruction where its force matches the rule. Keep always-on context in `AGENTS.md` under 200 lines, put procedures in skills, and enforce each rule that must always hold with a hook or a permission.
- Agents work up to each gate, but they do not pass it. The maintainer approves a gate when they merge its pull request (PR).
- Build each stage by hand on this repository first. If a convention, a template, or a skill causes a problem, write the fix as a follow-up task in the PR description. Then turn these fixes into templates, conventions, and skills. Do not record a lesson that leads to no fix.
- Keep each rule free of a language, a framework, or a cloud provider. A sample project in another stack, under `evals/`, proves this.
- The framework fixes the rules, and each project follows them. A project cannot change a convention, a stage, or the path of a framework document. `.wongchon/config.json` holds only facts that the framework cannot know, such as the commit scopes and the build and test commands of the project.
- Each rule in `ARCHITECTURE.md` needs a deterministic check in the stack of the project, such as a linter rule or a dependency check. The framework cannot write these checks, because it does not know the stack. Its reviewers ask for a check when a rule has none.
- Use trunk-based development with short-lived branches, squash merges by the maintainer only, Semantic Versioning, and release-please.
- Give research and self-review to read-only subagents. A research subagent returns the answer, its evidence as a file and line or a URL, and the parts that it did not check. A self-review before the review gate only gives advice.
- Talk with the maintainer in Thai, and write every file in English.
- Make the smallest change that does the whole job.

## Decisions

Each decision of this project that rejects options is an architecture decision record (ADR) in `docs/adrs/`. This table links each ADR.

| Topic | Decision | ADR |
| --- | --- | --- |
| Distribution | The framework is a Claude Code plugin named `wongchon`, with a marketplace in this repository. | [ADR-0001](docs/adrs/0001-distribute-as-the-wongchon-plugin.md) |
| Agents | Version 1 supports only Claude Code, and `AGENTS.md` stays free of rules for 1 agent. | [ADR-0002](docs/adrs/0002-support-only-claude-code-in-version-1.md) |
| Scope of version 1 | Version 1 covers the intent, design, build, and verify stages in greenfield projects. | [ADR-0003](docs/adrs/0003-cover-4-stages-in-greenfield-projects.md) |
| Stage names | The stages are `intent`, `design`, `build`, `verify`, `deploy`, and `maintain`. | [ADR-0004](docs/adrs/0004-name-the-stages.md) |
| Scripts and hooks | Scripts and hooks use Python 3.9 or later with the standard library only. | [ADR-0005](docs/adrs/0005-write-scripts-and-hooks-in-python.md) |
| Skills | The project copies and rewrites the skills of agent-skills, and the plugin depends on `ponytail`, which the marketplace of this repository lists at a pinned commit. | [ADR-0040](docs/adrs/0040-list-ponytail-in-the-marketplace-of-wongchon.md) |
| Prose checks | Prose is written with `simple-english` and `humanizer` and checked with Vale and a writing reviewer. | [ADR-0007](docs/adrs/0007-check-prose-with-skills-vale-and-a-reviewer.md) |
| Code comments | Code has no comments by default, except the comments that a tool reads. | [ADR-0008](docs/adrs/0008-write-no-code-comments-by-default.md) |
| Git guardrails | The `hooks/git_guard.py` hook blocks the commands that only the maintainer runs. | [ADR-0009](docs/adrs/0009-block-maintainer-commands-with-a-git-guard.md) |
| Review gate | A script runs each review role as a separate process, and a hook blocks a commit or a PR without its stamp. | [ADR-0010](docs/adrs/0010-run-review-roles-in-a-review-script.md) |
| Project documents | A project has `AGENTS.md`, `CONSTRAINTS.md`, and `ARCHITECTURE.md` at its root, and `GLOSSARY.md` after its first term of the domain. | [ADR-0011](docs/adrs/0011-require-4-project-documents.md) |
| Stage artifacts | Each kind of stage artifact has its own folder, such as `docs/specs/`, and all files of 1 change share its name. | [ADR-0012](docs/adrs/0012-keep-1-folder-for-each-kind-of-artifact.md) |
| Decision records | The design stage records each decision that rejects options in an ADR, which the merge of its PR accepts. | [ADR-0013](docs/adrs/0013-record-decisions-in-adrs.md) |
| Small changes | A change of 1 PR that changes no ADR, `ARCHITECTURE.md`, or `CONSTRAINTS.md` starts at the build stage. | [ADR-0014](docs/adrs/0014-start-small-changes-at-the-build-stage.md) |
| Setup command | A project runs `/wongchon:setup` 1 time to write its configuration, `AGENTS.md`, deny rules, checks workflow, and PR template, and to create the labels. | [ADR-0043](docs/adrs/0043-write-the-project-files-and-checks-workflow-in-setup.md) |
| Stage gate | A `Stage gate` CI job fails while an intent, a spec, or a plan of the PR is not `Approved`. | [ADR-0016](docs/adrs/0016-block-unapproved-artifacts-with-a-stage-gate.md) |
| Plugin layout | The plugin lives in `plugin/`, and the marketplace at the root points to it. | [ADR-0017](docs/adrs/0017-keep-the-plugin-in-a-plugin-folder.md) |
| Stage skill names | Each stage skill has the name of its stage, such as `/wongchon:verify`. | [ADR-0018](docs/adrs/0018-name-each-skill-after-its-stage.md) |
| Change names | Each change has the name `<scope>-<capability>`, such as `design-specs-and-adrs`. | [ADR-0019](docs/adrs/0019-name-each-change-after-its-scope-and-capability.md) |
| Changes of this repository | From phase 3, each phase of this roadmap is 1 change or more, with its own intent, spec, plan, and evidence. | [ADR-0020](docs/adrs/0020-split-version-1-into-1-change-for-each-phase.md) |
| Review isolation | Each review role runs with `--safe-mode` and read-only tools, with its role file from the default branch in this repository and from the installed plugin in a project. | [ADR-0042](docs/adrs/0042-read-role-files-from-the-installed-plugin-in-a-project.md) |
| Approval stamps | Approval stamps live in the Git common directory, keyed by tree hash or PR text hash. | [ADR-0022](docs/adrs/0022-store-approval-stamps-in-the-git-common-dir.md) |
| Review role paths | Fixed path rules of the framework choose the review roles of each commit. | [ADR-0023](docs/adrs/0023-choose-review-roles-from-fixed-paths.md) |
| Review verdict | The review script decides the verdict from structured findings, without a second pass. | [ADR-0024](docs/adrs/0024-decide-the-verdict-from-structured-findings.md) |
| Review rounds | The review script counts the rounds and refuses a fourth round. | [ADR-0025](docs/adrs/0025-count-review-rounds-in-the-review-script.md) |
| Protected checks | A `pull_request_target` workflow runs the checks of PR data from `main`. | [ADR-0026](docs/adrs/0026-run-pr-data-checks-from-main-with-pull-request-target.md) |
| Role files | Each review role is a role file in `reviewers/` with its model and effort. | [ADR-0027](docs/adrs/0027-keep-review-roles-in-role-files.md) |
| Review guard | A separate hook blocks a commit or a PR without its stamps. | [ADR-0028](docs/adrs/0028-block-unstamped-commits-in-a-separate-hook.md) |
| Self-review | The self-review uses `doubt-driven-development` with a `self-reviewer` subagent. | [ADR-0029](docs/adrs/0029-self-review-with-a-self-reviewer-subagent.md) |
| Plan tasks | Version 1 tracks the tasks of a plan as GitHub Issues, with a milestone for each change with a spec. | [ADR-0038](docs/adrs/0038-give-a-milestone-only-to-a-change-with-a-spec.md) |
| Follow-up tasks | Each follow-up task is an Issue without a milestone, which the agent creates. | [ADR-0031](docs/adrs/0031-make-each-follow-up-task-an-issue-without-a-milestone.md) |
| Build modes | The `build` skill builds 1 Issue at a time, in single or chain mode. | [ADR-0032](docs/adrs/0032-build-1-issue-at-a-time-in-single-or-chain-mode.md) |
| Order of plan Issues | A script checks the order of the Issues of a plan in the skills and in the `Stage gate` job. | [ADR-0033](docs/adrs/0033-check-the-order-of-plan-issues-in-skills-and-the-stage-gate.md) |
| Small change checks | A small change is a plan with the Spec line `None`, and a PR that changes an ADR links a spec. | [ADR-0034](docs/adrs/0034-detect-a-small-change-from-its-plan-and-its-related-artifacts.md) |
| Subagent tools | `Check changes` checks the tools of each subagent against an allowlist. | [ADR-0035](docs/adrs/0035-check-the-tools-of-subagents-with-an-allowlist.md) |
| Later review rounds | A later review round gets the diff since the last round, and a new problem outside that diff is a `Nit`, except a bug that loses data, opens a security hole, or crashes the program. | [ADR-0036](docs/adrs/0036-show-a-review-role-the-changes-since-its-last-round.md) |
| Writing review of artifacts | The writing reviewer applies the convention of each artifact that it reviews. | [ADR-0037](docs/adrs/0037-make-the-writing-reviewer-apply-the-convention-of-each-artifact.md) |
| Conventions in the plugin | The conventions move into `plugin/conventions/`, and the move updates the links of accepted artifacts. | [ADR-0039](docs/adrs/0039-move-the-conventions-into-the-plugin.md) |
| Plugin files of this repository | This repository loads its plugin files in place, through links and its settings. | [ADR-0041](docs/adrs/0041-load-the-plugin-files-of-this-repository-in-place.md) |
| Checks of a project | A project runs the checks of the plugin through a reusable workflow at a pinned commit. | [ADR-0050](docs/adrs/0050-run-the-checks-of-a-project-in-a-reusable-workflow-after-setup.md) |
| Code comment check | A script finds new code comments by the extension of each file, with a list of allowed directives. | [ADR-0045](docs/adrs/0045-check-new-code-comments-by-file-extension.md) |
| Checks of this repository | Vale, markdownlint, and the plugin check run as protected jobs of this repository only. | [ADR-0046](docs/adrs/0046-run-the-checks-of-this-repository-as-protected-jobs.md) |
| License files | The plugin keeps 1 license file for each source. | [ADR-0047](docs/adrs/0047-keep-1-license-file-for-each-source.md) |
| Plugin records check | A rule of the plugin check covers the third-party records, the license files, and the skill names. | [ADR-0048](docs/adrs/0048-check-the-records-licenses-and-skill-names-together.md) |
| Markdown linter | `markdownlint-cli2` checks the Markdown of this repository. | [ADR-0049](docs/adrs/0049-check-markdown-with-markdownlint-cli2.md) |

## Phases

Do the phases in this order. A phase starts after the maintainer merges the PRs of the phase before it.

| Phase | Work | Change | Status |
| --- | --- | --- | --- |
| 0. Bootstrap | Conventions for prose, Markdown, branches, commits, PRs, and labels. `AGENTS.md`, `README.md`, the license, and the bundled skills. | None | Done in [#1](https://github.com/vasapolrittideah/wongchon/pull/1) |
| 1. Git guardrails | Deny rules in `.claude/settings.json` and the `hooks/git_guard.py` hook with tests. As extra work before phase 3, a minimal CI gate runs the checks of `AGENTS.md` and the PR metadata check of `scripts/check_pr_metadata.py`, which checks the title and the description, on each PR, so that the result does not depend on the report of the agent. | None | Done in [#2](https://github.com/vasapolrittideah/wongchon/pull/2) and [#10](https://github.com/vasapolrittideah/wongchon/pull/10) |
| 2. Intent | Write the intent of the framework by hand, from an interview with the maintainer. Then turn it into the intent convention, the intent template, and the `intent` skill. Copy and rewrite the skills of this phase from the [Skills from agent-skills](#skills-from-agent-skills) section. | None | Done in [#5](https://github.com/vasapolrittideah/wongchon/pull/5), [#7](https://github.com/vasapolrittideah/wongchon/pull/7), [#8](https://github.com/vasapolrittideah/wongchon/pull/8), and [#9](https://github.com/vasapolrittideah/wongchon/pull/9) |
| 3. Design | Write the intent of the change, and then its spec. Plan the layout of the plugin, which is the planned project structure of this repository, and decide the location of stage artifacts in a project. Read each skill in the Skills from agent-skills section, and confirm or change its phase. Then turn the spec into the spec convention and template and the `design` skill, and copy and rewrite the skills of this phase. The [spec](docs/specs/design-specs-and-adrs.md#order-of-the-work) lists the PRs of this phase. | `design-specs-and-adrs` | Done in [#14](https://github.com/vasapolrittideah/wongchon/pull/14), [#17](https://github.com/vasapolrittideah/wongchon/pull/17), [#18](https://github.com/vasapolrittideah/wongchon/pull/18), [#19](https://github.com/vasapolrittideah/wongchon/pull/19), [#20](https://github.com/vasapolrittideah/wongchon/pull/20), [#21](https://github.com/vasapolrittideah/wongchon/pull/21), [#22](https://github.com/vasapolrittideah/wongchon/pull/22), [#23](https://github.com/vasapolrittideah/wongchon/pull/23), [#25](https://github.com/vasapolrittideah/wongchon/pull/25), [#26](https://github.com/vasapolrittideah/wongchon/pull/26), and [#27](https://github.com/vasapolrittideah/wongchon/pull/27) |
| 4. Agent workflow | Write and approve the plan of the workflow that the subagent principle and the Review gate decision describe. Add the research subagent, the self-review, the review script, the approval stamps, the hook that blocks a commit or a PR without a stamp, and the first review roles, such as a code reviewer and a writing reviewer. Stop a PR from editing its own checks: a `pull_request` workflow runs from the branch of the PR, so a PR can change the CI that checks it, which breaks the principle "A change cannot edit its own checks". Research the options first, such as required workflows in a ruleset and required review of each change to `.github/workflows/**`. Copy and rewrite the skills of this phase, which all stages use. Do this phase before the build phase, so that the review gate checks the code of the plugin. The [spec](docs/specs/plugin-review-gate.md) states the design, and the [plan](docs/plans/plugin-review-gate.md) lists its PRs. | `plugin-review-gate` | Done in [#28](https://github.com/vasapolrittideah/wongchon/pull/28), [#29](https://github.com/vasapolrittideah/wongchon/pull/29), [#31](https://github.com/vasapolrittideah/wongchon/pull/31), [#40](https://github.com/vasapolrittideah/wongchon/pull/40), [#41](https://github.com/vasapolrittideah/wongchon/pull/41), [#42](https://github.com/vasapolrittideah/wongchon/pull/42), [#43](https://github.com/vasapolrittideah/wongchon/pull/43), [#44](https://github.com/vasapolrittideah/wongchon/pull/44), [#46](https://github.com/vasapolrittideah/wongchon/pull/46), and [#47](https://github.com/vasapolrittideah/wongchon/pull/47) |
| 5. Build | Write and approve the plan of each change. In `build-plans-and-tasks`, turn the plan of phase 4 into the plan convention, the plan template, and the `plan` and `build` skills. Copy and rewrite `planning-and-task-breakdown`, `incremental-implementation`, and `test-driven-development`, which these skills use. Add the CI checks of small changes. Also in `build-plans-and-tasks`, make each follow-up task a GitHub Issue. The PR metadata check fails on a follow-up task without an Issue. At the start of each change, the intent skill lists the open follow-up Issues of its area, and the owner decides for each one: join the change, wait, or close it with a reason. First, turn the follow-up tasks of merged PRs into Issues, or close each one with a reason. Limit an Issue title to 72 characters, and make it name the change and the thing that it changes. Add a check that fails when 2 Issues of a milestone change or create the same file and no `Blocked by` orders them. Run it before a plan becomes `Approved` and before the build of each Issue. Add `docs/plans/` to the stage gate check. Add a check that the subagents in `agents/` have no tool that writes, as [ADR-0029](docs/adrs/0029-self-review-with-a-self-reviewer-subagent.md) states. Let the review guard accept a `git commit` with `2>&1`, which it blocks now. When the last PR of the change merges, check requirement 13 of the plugin review gate spec. In `plugin-skeleton-and-setup`, create the plugin skeleton in `plugin/`, move the skills, hooks, scripts, and conventions into it, and add the setup command. Keep 1 license file for each source, such as `licenses/agent-skills.LICENSE`. Remove the copies next to each skill and role, and update the rules of `skills/THIRD_PARTY.md`. Then copy and rewrite the other skills of this phase, and add Vale, markdownlint, a check of the new code comments in each diff, and the other CI checks. After the plugin layout exists, write `ARCHITECTURE.md` from the reasons and rules of the design. Add each check in this order: standalone, embedded in a stage skill, chained, and then required on each PR. Make the CI checks required in the ruleset of `main`. | `build-plans-and-tasks` and then `plugin-skeleton-and-setup` | `build-plans-and-tasks` done in [#51](https://github.com/vasapolrittideah/wongchon/pull/51), [#52](https://github.com/vasapolrittideah/wongchon/pull/52), [#54](https://github.com/vasapolrittideah/wongchon/pull/54), [#55](https://github.com/vasapolrittideah/wongchon/pull/55), [#67](https://github.com/vasapolrittideah/wongchon/pull/67), [#69](https://github.com/vasapolrittideah/wongchon/pull/69), [#70](https://github.com/vasapolrittideah/wongchon/pull/70), [#73](https://github.com/vasapolrittideah/wongchon/pull/73), [#74](https://github.com/vasapolrittideah/wongchon/pull/74), [#76](https://github.com/vasapolrittideah/wongchon/pull/76), [#79](https://github.com/vasapolrittideah/wongchon/pull/79), [#97](https://github.com/vasapolrittideah/wongchon/pull/97), [#98](https://github.com/vasapolrittideah/wongchon/pull/98), and [#99](https://github.com/vasapolrittideah/wongchon/pull/99). `plugin-skeleton-and-setup` planned |
| 6. Verify | Add the verify skill, and copy and rewrite the skills of this phase. The verify skill collects end-to-end, property, and differential test results as evidence. Add a commit gate that starts in observe mode before it enforces. Add an eval suite of 20 to 50 real tasks, and evals of the reviewers from past failures. Add the sample project in another stack under `evals/`. Run the evals when a skill, a hook, or `AGENTS.md` changes. Add the review roles for security, accessibility, and web performance, and a test reviewer. Add an eval of the consistency of the reviewers, and start it with the PR text of #46 and the diff of #43. Pin the full model ID of each review role, in an ADR that supersedes [ADR-0027](docs/adrs/0027-keep-review-roles-in-role-files.md). Measure how often an edit of the files of 1 role makes another role review its unchanged files again. Then decide whether the approval stamp of a role depends only on the diff of the files that the role reviews, in an ADR that supersedes [ADR-0022](docs/adrs/0022-store-approval-stamps-in-the-git-common-dir.md). Decide with the evals of the reviewers whether a second pass confirms each finding, as [ADR-0024](docs/adrs/0024-decide-the-verdict-from-structured-findings.md) defers. | `verify-evidence-and-evals` | Planned |
| 7. Release of version 1 | Release version 1 with release-please, and write the install steps in `README.md` | Decided in phase 7 | Planned |

After version 1, the work continues with these items:

- The deploy and maintain stages
- Support for brownfield projects
- Support for other agents, such as Codex
- Task trackers other than GitHub, such as Jira, Monday.com, ClickUp, and GitLab
- A separate GitHub identity for the agent, such as a bot account or a GitHub App
- Vale rules that target projects can turn on

## Skills from agent-skills

This table states the phase in which this project copies and rewrites each skill of agent-skills. The design phase read each skill at version 0.6.17 and confirmed the table. The skills of phase 4 do not belong to 1 stage, because each stage uses them.

| Phase | Skills |
| --- | --- |
| 2. Intent | `interview-me` and `idea-refine` |
| 3. Design | `spec-driven-development`, `api-and-interface-design`, `documentation-and-adrs`, and `constraint-driven-development` |
| 4. Agent workflow | `source-driven-development`, `doubt-driven-development`, and `context-engineering` |
| 5. Build | `planning-and-task-breakdown`, `incremental-implementation`, `test-driven-development`, `debugging-and-error-recovery`, `code-simplification`, `git-workflow-and-versioning`, and `frontend-ui-engineering` |
| 6. Verify | `code-review-and-quality`, `security-and-hardening`, `performance-optimization`, `browser-testing-with-devtools`, and `accessibility-engineering` |
| After version 1, deploy stage | `shipping-and-launch` and `ci-cd-and-automation` |
| After version 1, maintain stage | `observability-and-instrumentation` and `deprecation-and-migration` |

- Copy only the parts of `spec-driven-development` about how to build a change, because the intent states what the change must achieve.
- Copy only the ADR part of `documentation-and-adrs`. The [Code comments](#decisions) decision replaces its rules for comments.
- Copy `constraint-driven-development` in the design phase, because it writes `CONSTRAINTS.md`. The review gate of phase 4 uses its check of a lowered quality bar.
- Keep `planning-and-task-breakdown` in the build phase, because the approval of the plan is the gate of the build stage.
- Do not copy `using-agent-skills`, because it defines a lifecycle of its own.
- The agents of agent-skills go to the review roles in `reviewers/`, not to the subagents in `agents/`, because a role that can block a change runs in the review gate. The agent workflow phase based the code reviewer on `code-reviewer`. The verify phase turns `security-auditor`, `accessibility-auditor`, and `web-performance-auditor` into review roles, and a reviewer reads measured results as evidence that the verify stage collects.
- `test-engineer` of agent-skills writes tests, so it is neither a review role nor a read-only subagent. The build phase takes its choice of a test level and its Prove-It pattern into `test-driven-development`, and the verify phase takes its review of test quality into a test reviewer.

## Research in each phase

Start each phase with research, so that the decisions of the phase rest on sources and not on the memory of an agent. Follow these steps:

1. Search for sources about the stage of the phase. Look first at the official documentation of Anthropic and Claude Code, and then at articles by teams that use the practice.
2. Keep a source only if all these conditions hold. A reader can open it without a registration. You read the whole source, not only its summary. It adds a point that the playbook and the keynote of Lauren Tan do not cover.
3. In the artifact of the phase, write a References section. For each source, state what the phase takes from it, and state which parts you read only in a summary.
4. If 2 sources conflict, write the conflict as an open question in the artifact. The maintainer decides it.

Keep only the main sources in the Sources section of this roadmap. The table below lists the sources that agents already read for later phases. Start the research of each phase with them.

| Phase | Sources already read |
| --- | --- |
| 3. Design | [Steering Claude Code](https://claude.com/resources/articles/steering-claude-code-skills-hooks-rules-subagents-and-more) and [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices) |
| 4. Agent workflow | [How the Claude Code team does code review](https://claude.dev/blog/solving-code-review-at-anthropic/) |
| 6. Verify | [How the Claude Code team thinks about verification](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/) and [Building verification loops in Claude Code with skills](https://claude.com/resources/articles/building-verification-loops-in-claude-code-with-skills) |

## Open questions

- How does a brownfield project move its project documents into the paths of the framework? This question waits until after version 1.
- Does a link with `${CLAUDE_PLUGIN_ROOT}` in a skill open a convention outside the folder of the skill? The documentation implies it, but nobody tested it. The `plugin-skeleton-and-setup` change tests it.
- Does Claude Code install the `ponytail` plugin from another marketplace as a dependency, as the documentation states? The `plugin-skeleton-and-setup` change tests it.
- How does the CI of a project run the checks of the plugin, such as the `Stage gate` job? The `plugin-skeleton-and-setup` change decides this. A possible answer is a workflow that the setup command writes, which checks out this repository at the installed version.

## Changes to this roadmap

- Update this roadmap in the PR that finishes a phase, changes a decision, or answers an open question.
- Keep the details of each stage in the artifacts of the stage. This roadmap only links them.
