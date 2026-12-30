# ADR-0003: Adapt parts of agent-skills, and do not depend on it

[@vasapolrittideah](https://github.com/vasapolrittideah) decided this on 2026-12-28, in [issue #128](https://github.com/vasapolrittideah/wongchon/issues/128).

## Context and problem statement

[agent-skills](https://github.com/addyosmani/agent-skills) is an open source Claude Code plugin with 26 skills for the whole development cycle. @vasapolrittideah has used it in other projects. Its stages and content worked well, but it recommends some Git and review rules without fixing them, so each project still had to settle its own.

Wongchon has no skills yet. Does it depend on agent-skills, adapt parts of it or write its own? The later steps of the [roadmap](../../ROADMAP.md), which define the stages, their standards and the plugin, build on the answer.

## Considered options

The option in bold was chosen.

- Depend on agent-skills, unchanged
- Depend on our own copy of it, without the parts that conflict with our rules
- **Adapt parts of it into our own skills, without depending on it**
- Write everything ourselves

## Decision outcome

Wongchon does not depend on agent-skills. It writes its own skills for what it decides itself, and reuses ideas and passages from agent-skills where they fit.

- **Not unchanged,** because 13 of the 26 skills conflict with our rules. When this was decided, it was 12. According to the documentation, Wongchon could block them with a hook, and probably hide them with a [mod](../research/agents/claude-code-plugin-dependencies-and-updates.md#what-the-sources-say). We tested neither. Wongchon would then have to maintain code that filters the skills of another plugin, and check with each new version which skills to filter. By default, such a mod does not work for everyone, such as people who sign in with a Team or Enterprise plan.
- **Not unchanged, also because of the context.** The names and descriptions of its skills and agents take about 3,000 tokens, which is an estimate. The list of skills may use only 1% of the context window. In a window of 200,000 tokens, Claude Code would drop some descriptions instead, and Wongchon's own skills share that limit.
- **Not our own copy,** because each new version would have to be merged by hand. All 5 skills on Wongchon's own topics would have to be cut or rewritten, and 9 others are about topics that our [scope](../principles.md#scope) leaves to others.
- **Not everything ourselves,** because the content has worked well for @vasapolrittideah, and its [MIT licence](../research/documents/licences.md) allows reuse. Text that we adapt has to keep the copyright notice and the text of the licence. [ADR-0004](0004-use-mit-0-as-the-licence.md) says where they go.

### How the skills compare with our rules

This is about version 0.6.21, read on 2026-12-28. What each skill covers is in the [research file](../research/agents/agent-skills-and-similar-tools.md#the-26-skills). A conflict means that an agent cannot follow both texts, at least in the case that the skill describes.

| Relation to our [scope](../principles.md#scope) | Skills with a conflict | Skills without one |
|---|---|---|
| Wongchon decides this itself | `git-workflow-and-versioning`, `interview-me`, `planning-and-task-breakdown`, `spec-driven-development`, `using-agent-skills` | None |
| Mixed | `ci-cd-and-automation`, `code-review-and-quality`, `debugging-and-error-recovery`, `doubt-driven-development`, `performance-optimization`, `security-and-hardening`, `shipping-and-launch` | `constraint-driven-development`, `context-engineering`, `documentation-and-adrs`, `incremental-implementation`, `test-driven-development` |
| Knowledge that Wongchon leaves to others | `idea-refine` | `accessibility-engineering`, `api-and-interface-design`, `browser-testing-with-devtools`, `code-simplification`, `deprecation-and-migration`, `frontend-ui-engineering`, `observability-and-instrumentation`, `source-driven-development` |

These are the conflicts that we found, with the most harmful first. The order is our own judgement.

| agent-skills | Wongchon |
|---|---|
| `ci-cd-and-automation` advises auto-merge once the checks pass and the change is approved | An agent asks before each merge and [never uses `--auto`](../../conventions/merging.md#an-agent-merges-after-a-clear-yes) |
| `security-and-hardening` purges the history after a secret was pushed | [Pushed commits are not rewritten](../../conventions/secrets.md#after-a-push) |
| `shipping-and-launch` rolls back at once, with `git revert` and `git push` | [A person orders a rollback](0001-adapt-the-two-ai-native-sdlc-articles.md#maintain), and every change to `main` [goes through a pull request](../../conventions/branches.md) |
| `spec-driven-development` keeps the spec as the source of truth, and prefers an outdated one to none | [Tests say what a feature must do](0001-adapt-the-two-ai-native-sdlc-articles.md#where-each-document-lives), and the spec is deleted |
| `code-review-and-quality` ends with a verdict that can be "Approve" | [An agent's review is never an approval](../../conventions/pull-requests.md#review) |
| `ci-cd-and-automation` requires at least one approval before a merge | [No approval is required](../../conventions/repository-settings.md#the-ruleset-on-main), because a person who works alone cannot approve their own pull request |
| `spec-driven-development` asks for a spec when work touches several files or takes more than 30 minutes, and `using-agent-skills` for anything that is not trivial | Work that needs no design [has no spec](../../conventions/issues.md#work-size) |
| `planning-and-task-breakdown` saves to `tasks/`, and `spec-driven-development` to `SPEC.md` or `spec/`. `interview-me` offers `docs/intent/`, and `idea-refine` offers `docs/ideas/` | Documents live in [`docs/active-work/`](../../conventions/work-documents.md#where-they-live), and tasks [only in GitHub Issues](../../conventions/issues.md#where-work-is-tracked) |
| `planning-and-task-breakdown` makes one item in the tracker for each task | [One issue leads to one pull request](../../conventions/issues.md#splitting-the-work) |
| `debugging-and-error-recovery` fixes the cause, then writes the test | For a bug, [the failing test comes first](../../conventions/commits.md#a-failing-test-for-a-bug) |
| `planning-and-task-breakdown` and `spec-driven-development` wait for approval of every plan | A person approves a plan [only for high-risk work](0001-adapt-the-two-ai-native-sdlc-articles.md#human-approval-and-risk) |
| `doubt-driven-development` asks about a second model in every interactive round | An agent [carries the work through](../../AGENTS.md#when-to-ask) and asks only at the points listed there |
| `git-workflow-and-versioning` uses other branch names and puts worktrees next to the repository. `code-review-and-quality` allows a branch that starts from another one | [Our names](../../conventions/branches.md#names) and [our place for worktrees](../../conventions/branches.md#starting), and every branch starts from `main` |
| `git-workflow-and-versioning` allows a release branch to stabilise a release | A release branch is [only for a fix to an older version](../../CONTRIBUTING.md#releases-and-fixes-to-old-versions) |
| `code-review-and-quality` has labels such as `Nit:`, and lets the reviewer change code for an experiment | [Our labels](../../REVIEW.md#comments), and a reviewer changes code only [in a copy outside the repository](../../REVIEW.md#proving-a-finding-about-code) |
| `performance-optimization` writes every attempt in the pull request or in `PERF.md`, also those that were undone | A change that was taken out is in the pull request [only in some cases](../../conventions/agent-workflow.md#failed-attempts) |
| `using-agent-skills` says that skills are "workflows, not suggestions" | [Free in the way of working](../principles.md#2-strict-about-results-free-in-the-way-of-working) |

`git-workflow-and-versioning` also argues against squashing. That is not a conflict in practice, because clean commits that are [squashed at the merge](../../conventions/merging.md) satisfy both.

### The skill `constraint-driven-development`

Wongchon does not take this skill, but reuses its ideas. The skill settles where the quality bar lives and which numbers it starts with. For Wongchon, [conventions/quality-bar.md](../../conventions/quality-bar.md) says that each number comes from the project, and Step 4.5 of the [roadmap](../../ROADMAP.md) decides where the bar lives. The skill does not say whether its numbers were measured or guessed, as [principle 6](../principles.md#6-every-rule-earns-its-cost-and-a-guess-is-called-a-guess) asks. The parts worth reusing are in [agents/quality-bar.md](../research/agents/quality-bar.md). @vasapolrittideah decided on them on 2026-12-30, in [issue #190](https://github.com/vasapolrittideah/wongchon/issues/190):

| Part | Choice | What Wongchon does, and why |
|---|---|---|
| A value that must not get worse | Change | A better value [has to be recorded](../../conventions/quality-bar.md#a-value-that-must-not-get-worse), or it could be lost. The tolerance of 0.5% is left out, because we found no source for the number. The allowed difference comes from measurements |
| A test of each check | Take | [Also when its settings or the way CI runs it change](../../conventions/quality-bar.md#testing-a-check), and for the date of an exception |
| Five signs that an agent weakened the bar | Change | Four are examples of [weakening a check](../../conventions/quality-bar.md#weakening-a-check) or [a test](../../conventions/tests.md#weakening-a-test). Unfinished work is left out, because the acceptance criteria and the review cover it |
| Exceptions with an end | Change | [Only a person allows one, and a check reads the date](../../conventions/quality-bar.md#exceptions). The default of 90 days is left out, because we found no source for the number |
| How easily a check can be fooled | Change | Only advice. At least one check from outside is not required, because not every project has a suitable one |

### Ideas for the intent and the spec

@vasapolrittideah decided on these on 2026-12-29, in [issue #162](https://github.com/vasapolrittideah/wongchon/issues/162). [conventions/work-documents.md](../../conventions/work-documents.md#what-they-contain) holds the rules.

| Skill | Idea | Choice | What Wongchon does, and why |
|---|---|---|---|
| `spec-driven-development` | Criteria that can be tested | Take | They are the acceptance criteria in the issue, and someone can check each requirement in `spec.md` |
| `spec-driven-development` | What must not change | Take | It is one of the four kinds of requirements |
| `interview-me` | A summary of the intent that the person confirms | Change | `intent.md` is the summary, and the merge confirms it, so there is no further approval |
| `idea-refine` | A list of what will not be done | Take | It is under Out of scope in the issue or in `intent.md`, with the reason for each item |

### An idea for the review

@vasapolrittideah decided on this on 2026-12-30, in [issue #191](https://github.com/vasapolrittideah/wongchon/issues/191). [REVIEW.md](../../REVIEW.md#proving-a-finding-about-code) holds the rules. What other tools do is in [pull-requests/checking-findings-before-posting.md](../research/pull-requests/checking-findings-before-posting.md).

| Skill | Idea | Choice | What Wongchon does, and why |
|---|---|---|---|
| `code-review-and-quality` | Check a finding against the callers, guards and tests before reporting it | Change | It applies to findings that say that code does something wrong. A test that passes does not rule a finding out by itself, and a `(blocking)` finding also needs a run |

### Ideas for work with a number as its goal

@vasapolrittideah decided on these on 2026-12-30, in [issue #193](https://github.com/vasapolrittideah/wongchon/issues/193). [conventions/measured-goals.md](../../conventions/measured-goals.md) holds the rules.

| Skill | Idea | Choice | What Wongchon does, and why |
|---|---|---|---|
| `performance-optimization` | Measure again in the same way as at the start | Take | The way of measuring stands in the issue before the first change |
| `performance-optimization` | Keep a change only if it is better by more than the noise | Change | The skill names no limit. Wongchon has [one rule](../../conventions/measured-goals.md#what-counts-as-a-real-gain) that two agents apply in the same way |
| `performance-optimization` | Change one thing at a time, then keep or revert it | Change | Only the result is fixed: no change without a real gain stays. When it is undone is [up to the agent](../principles.md#2-strict-about-results-free-in-the-way-of-working) |
| `performance-optimization` | Log every attempt in the pull request or in `PERF.md` | Leave out | The rules on [failed attempts](../../conventions/agent-workflow.md#failed-attempts) already keep what later work would repeat. A file would go out of date, and studies [do not agree](../research/agents/work-towards-a-measured-number.md) on whether a full history helps |

### Ideas for when work is done

@vasapolrittideah decided on where the end is, and on one list with conditions, on 2026-12-30, in [issue #194](https://github.com/vasapolrittideah/wongchon/issues/194). The agent chose the rest. [conventions/merging.md](../../conventions/merging.md#ready-to-merge) holds the rules. What others call done is in [work-tracking/definitions-of-done.md](../research/work-tracking/definitions-of-done.md).

| File | Idea | Choice | What Wongchon does, and why |
|---|---|---|---|
| `definition-of-done.md` | Work needs its own acceptance criteria and a fixed list for the whole project | Take | The criteria are one point of the list |
| `definition-of-done.md` | A person approves before the merge | Change | It is not a point of the list for the agent. The list says when the agent has done its part, and the decision comes after it |
| `definition-of-done.md` | Levels for a task, a feature and a release | Leave out | The levels do not fit the sentence that every change meets the whole list. Wongchon has one list, and a point says itself when it applies |
| `definition-of-done.md` | Points on the quality of code, such as names and duplicated logic | Leave out | How to write code well is [not decided by Wongchon](../principles.md#scope) |

### Adopters who also install agent-skills

Wongchon neither needs nor supports agent-skills. An adopter may install it, but gets the conflicts above. Wongchon's rules apply where the two disagree, but we cannot promise that a model follows them. The guide for adopters, which Phase 7 of the roadmap writes, will name the conflicts.

### Consequences

- Good, because agent-skills brings no text into Wongchon that goes against Wongchon's rules.
- Good, because a new version of agent-skills cannot change how Wongchon behaves.
- Good, because Wongchon's skills do not share the limited space for skill descriptions with 26 others.
- Bad, because adopters get no skills about engineering from Wongchon and have to find them elsewhere.
- Bad, because we do not get improvements of agent-skills unless we look for them.
- Bad, because we did not install agent-skills or test which text a model follows when the two disagree. That the conflicts do harm is our own conclusion. The list may also miss some.
