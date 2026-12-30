# agent-skills and similar tools

What agent-skills and BMAD-METHOD cover, with each of the 26 skills of agent-skills, what they leave open and the problems reported about agent-skills. Both are open source and work with Claude Code. A short part covers a critique of three spec-driven tools.

## What the sources say

### agent-skills

**What it covers**

- Version 0.6.21 has 26 skills and ten commands for six stages: Define, Plan, Build, Verify, Review and Ship. It has the MIT licence, is a Claude Code plugin and also supports other agents.
- Its Git skill recommends trunk-based development, but allows other ways to branch. It has six commit types, advises about 100 changed lines for each change, and does not accept a later squash as an excuse for messy commits. It also covers branch names, version numbers, tags and changelogs.
- Its CI skill advises one approval, required checks, automatic merging and no force pushes to `main`. Nothing in the plugin sets these up.
- `constraint-driven-development` writes a [quality bar](quality-bar.md) to `CONSTRAINTS.md` in the user's project, and helps to connect it to real checks.

**What it leaves open**

| Topic | What we found |
|---|---|
| Enforcing its rules | The plugin connects no hooks. Until version 0.6.9 it connected one, which only loaded the skill that chooses other skills |
| GitHub's merge method | Not mentioned |
| Milestones and GitHub Projects | Not mentioned |
| Labels on issues and pull requests | No guidance |
| Pull request template | None, but the review skill says how to describe a change |
| GitHub issues | Only as one example of a tracker, in the planning skill and briefly in `/plan`: one item for each task, criteria in the body and dependencies linked. Items of another plan are never closed or deleted in bulk |
| Turning production signals into new work | No defined path. Other skills cover alerts, runbooks, error budgets and debugging incidents |

**Reported problems**

All three issues were open on 2026-12-26.

- [Issue 433](https://github.com/addyosmani/agent-skills/issues/433), from a user: the skills fill the context all the time, give newer models too many instructions and overlap with commands that Claude Code already has. The owner accepted the overlap, corrected the cost figure and left the rest to be measured.
- [Issue 602](https://github.com/addyosmani/agent-skills/issues/602), from a user: the agent does not load a skill that another skill only names, such as "see X". The owner says that most of these pointers are optional on purpose. In a test for a proposed fix, the named skills loaded in 0 of 6 runs with either wording.
- [Issue 620](https://github.com/addyosmani/agent-skills/issues/620), from a collaborator: skills rarely load when the code is already in the prompt. Eight such prompts loaded the expected skill in 0 of 6 runs each. Since then, seven merged pull requests have changed the descriptions of single skills, and most of the reported skills now load in the reporters' tests, such as in 9 of 9 and 12 of 12 runs. `incremental-implementation` still loaded in 0 of 12 runs on 2026-11-30. Later comments name two skills outside the first report that did not load either.

#### The 26 skills

This is what each skill covers, with its advice on process where it has some. All of it is from version 0.6.21.

| Skill | Covers | Advice on process |
|---|---|---|
| `accessibility-engineering` | Finding and fixing accessibility problems | |
| `api-and-interface-design` | APIs and other interfaces that stay stable | |
| `browser-testing-with-devtools` | Checks in a real browser with Chrome DevTools | |
| `ci-cd-and-automation` | Pipelines and deployment | At least one approval. Merge automatically once the checks pass and the change is approved. For updates of dependencies it names Dependabot and Renovate, with a sample for Dependabot |
| `code-review-and-quality` | Review on several axes | A verdict that can be "Approve", labels such as `Nit:`, and a change that may start from another unmerged one. The reviewer changes one condition in the code to see whether a test fails. Check a finding [against the callers, guards and tests](../pull-requests/checking-findings-before-posting.md) before reporting it, and accept a review without findings |
| `code-simplification` | Making code clearer without changing what it does | |
| `constraint-driven-development` | A [quality bar](quality-bar.md) in `CONSTRAINTS.md` | An interview with the user about which qualities matter |
| `context-engineering` | Rules files and what an agent has in context | What to save before a session ends: scope and decisions, the state of the tasks, changed files, results of checks and open questions |
| `debugging-and-error-recovery` | Finding the cause of an error | Fix the cause, then write a test that guards against it |
| `deprecation-and-migration` | Removing and replacing old systems | |
| `documentation-and-adrs` | Decision records and documents that fall behind the code | Keep old decision records |
| `doubt-driven-development` | A reviewer with a fresh context for each important decision | In every interactive round, ask the user whether to use a second model |
| `frontend-ui-engineering` | User interfaces | |
| `git-workflow-and-versioning` | Commits, branches, versions and changelogs | Branches of one to three days, named `feature/<short-description>`, with worktrees next to the repository. A release branch may stabilise a release. No squashing. The tag decides the version |
| `idea-refine` | Turning a vague idea into a clear one | A list of what will not be done, with reasons. The result can be saved in `docs/ideas/` |
| `incremental-implementation` | Building in small slices | |
| `interview-me` | Finding out what the user really wants | One question at a time, then a summary that the user confirms. It can be saved in `docs/intent/` |
| `observability-and-instrumentation` | Logs, measurements and alerts | A runbook of three lines for each alert |
| `performance-optimization` | Making software faster | Measure, change one thing, then keep or revert it. Log every attempt, including those that failed |
| `planning-and-task-breakdown` | A plan and a list of tasks | Files in `tasks/`, or one item for each task in a tracker. A person approves the plan |
| `security-and-hardening` | Vulnerabilities, privacy and dependencies | After a leaked secret, replace it and then remove it from the history |
| `shipping-and-launch` | Launch, gradual release and rollback | A template for a rollback plan, which uses `git revert` and `git push` |
| `source-driven-development` | Code based on official documentation | |
| `spec-driven-development` | A spec before the code | A spec for work over 30 minutes or in several files, approved by a person and kept up to date after the work, in `SPEC.md` or `spec/`. Turn a vague request into criteria that can be tested, and say what must not change |
| `test-driven-development` | A failing test first, for every change of behaviour | |
| `using-agent-skills` | Choosing among the other skills | Follow the steps of a skill in order. Start with a spec when in doubt |

- Only a person can start the ten commands, because each one sets `disable-model-invocation`.
- We counted the names and descriptions of the 26 skills and 5 agents: about 12,100 characters. At 4 characters for each token, which is a guess, that is about 3,000 tokens. Claude Code [loads them in every session](claude-code-plugin-dependencies-and-updates.md#what-the-sources-say).

### BMAD-METHOD

- Version 7.3.0 describes four activities that need no fixed order: clarify, plan, build and verify, learn and adjust. Agents with roles do the work, and small changes go straight to building.
- It has the MIT licence, but its names are trademarks. Another product may say that it is compatible, but not use the name as its own.
- By default, an initiative becomes a GitHub milestone, an epic a parent issue and a story a sub-issue. Labels show the kind of work and its status. It advises against publishing initiatives as milestones when a project uses milestones for releases.
- Its agent commits on the computer and pushes only with permission. It opens one pull request for each epic or story, when asked.
- For the user's project, we found no merge method, no pull request template and no commit format, except the words "conventional message" in a skill that is being retired.
- Its two main plugins connect no hooks, so its Git advice is only text for the agent. An optional module for testing has hooks, but only for the quality of tests.

### Spec-driven tools

In October 2025, Birgitta Böckeler described her trial of Kiro, spec-kit and Tessl on Martin Fowler's website. These tools write a spec first and build from it.

- One workflow did not fit work of every size. Kiro turned a small bug into four user stories with 16 acceptance criteria.
- The tools made a lot of repetitive Markdown to review.
- Agents still ignored some of the instructions.
- It was often unclear what belongs in a functional spec and what in a technical one.
- She still finds it valuable in many situations to write a spec first.

## Limits of the evidence

- Nothing was installed or run.
- "Not mentioned" and "no guidance" for agent-skills come from searching its skills, commands, agents, references and hooks. For BMAD-METHOD we read the pages listed below and only searched the rest, so something may be missing.
- The test results in the three issues are the reporters' own, with few runs. We did not repeat them, and read the seven pull requests for issue 620 only in part.
- The table of the 26 skills is one agent's reading. We checked only the advice on process against the source.
- agent-skills and BMAD-METHOD change often. We checked on 2026-12-28 that agent-skills was still at the same commit, but did not check BMAD-METHOD again.
- The critique of spec-driven tools is one person's trial from September 2025, when Tessl was in a private beta.

## Sources

Read on 2026-12-24, and checked again on 2026-12-26 by a second research subagent, at commit `702dac3` of agent-skills and `2047f07` of BMAD-METHOD. On 2026-12-28 a third one read all 26 skills, the commands and the agents at the same commit.

- agent-skills: [all 26 skills at commit `702dac3`](https://github.com/addyosmani/agent-skills/tree/702dac3bb2282d8c88c003acb15070e21331cd08/skills), [README](https://github.com/addyosmani/agent-skills/blob/main/README.md), [plugin manifest](https://github.com/addyosmani/agent-skills/blob/main/.claude-plugin/plugin.json), and the skills on [Git](https://github.com/addyosmani/agent-skills/blob/main/skills/git-workflow-and-versioning/SKILL.md), [CI](https://github.com/addyosmani/agent-skills/blob/main/skills/ci-cd-and-automation/SKILL.md), [planning](https://github.com/addyosmani/agent-skills/blob/main/skills/planning-and-task-breakdown/SKILL.md), [review](https://github.com/addyosmani/agent-skills/blob/main/skills/code-review-and-quality/SKILL.md), [monitoring](https://github.com/addyosmani/agent-skills/blob/main/skills/observability-and-instrumentation/SKILL.md), [launching](https://github.com/addyosmani/agent-skills/blob/main/skills/shipping-and-launch/SKILL.md) and [constraints](https://github.com/addyosmani/agent-skills/blob/main/skills/constraint-driven-development/SKILL.md)
- agent-skills pull requests: [574](https://github.com/addyosmani/agent-skills/pull/574), which removed the hook, [657](https://github.com/addyosmani/agent-skills/pull/657), the test for issue 602, and the changes for issue 620: [678](https://github.com/addyosmani/agent-skills/pull/678), [696](https://github.com/addyosmani/agent-skills/pull/696), [757](https://github.com/addyosmani/agent-skills/pull/757), [758](https://github.com/addyosmani/agent-skills/pull/758), [762](https://github.com/addyosmani/agent-skills/pull/762), [763](https://github.com/addyosmani/agent-skills/pull/763) and [823](https://github.com/addyosmani/agent-skills/pull/823)
- BMAD-METHOD: [how it works](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/start/how-bmad-works.md), [building and verifying](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/build/build-and-verify.md), [mapping to a tracker](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/reference/map-your-tracker.md), [licence](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/LICENSE), [trademarks](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/TRADEMARK.md) and [its plugins](https://github.com/bmad-code-org/bmad-plugins)
- [Understanding spec-driven development: Kiro, spec-kit and Tessl](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html), by Birgitta Böckeler

How agent-skills and BMAD-METHOD handle single topics, such as issues or pull request size, is in the other files of this folder.

## Used by

- [ADR-0003](../../decisions/0003-adapt-parts-of-agent-skills.md)
- The notes for steps 4.3 and 4.4 and for Phase 7 in [ROADMAP.md](../../../ROADMAP.md)
