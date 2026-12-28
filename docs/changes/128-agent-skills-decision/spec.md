# Spec: how far Wongchon relies on agent-skills

For [issue #128](https://github.com/vasapolrittideah/wongchon/issues/128). This file is deleted before the pull request is ready for review. What still matters moves to ADR-0003 and `docs/research/`.

## What has to be decided

1. Does Wongchon depend on [agent-skills](https://github.com/addyosmani/agent-skills), adapt parts of it or write its own skills?
2. What happens with its skill `constraint-driven-development`?
3. What does Wongchon tell an adopter who wants to install agent-skills as well?

## What we found

Everything here is about version 0.6.21, commit `702dac3`, read on 2026-12-28. Nothing was installed or run.

### How the 26 skills fit Wongchon

A "conflict" means that an agent cannot follow both texts, at least in the case that the skill describes.

| Relation to the [scope](../../principles.md#scope) | Skills | With a conflict |
|---|---|---|
| Wongchon decides this itself | 5: `git-workflow-and-versioning`, `interview-me`, `planning-and-task-breakdown`, `spec-driven-development`, `using-agent-skills` | 5 |
| Mixed | 11: `ci-cd-and-automation`, `code-review-and-quality`, `constraint-driven-development`, `context-engineering`, `debugging-and-error-recovery`, `documentation-and-adrs`, `doubt-driven-development`, `incremental-implementation`, `security-and-hardening`, `shipping-and-launch`, `test-driven-development` | 6 |
| Engineering knowledge, which Wongchon leaves to others | 10: `accessibility-engineering`, `api-and-interface-design`, `browser-testing-with-devtools`, `code-simplification`, `deprecation-and-migration`, `frontend-ui-engineering`, `idea-refine`, `observability-and-instrumentation`, `performance-optimization`, `source-driven-development` | 0 |

The conflicts, with the most harmful first. The order is our own judgement.

| agent-skills | Wongchon |
|---|---|
| `ci-cd-and-automation` turns on auto-merge after checks and an approval | An agent never merges without a clear yes and [never uses `--auto`](../../../conventions/merging.md) |
| `security-and-hardening` purges the history after a secret was pushed | [Pushed commits are not rewritten](../../../conventions/secrets.md#after-a-push) |
| `shipping-and-launch` rolls back with `git revert` and `git push`, at once | Nothing is pushed to `main`, and [a person orders a rollback](../../decisions/0001-adapt-the-two-ai-native-sdlc-articles.md#maintain) |
| `spec-driven-development` keeps the spec as the source of truth, and prefers an old spec to none | [Tests say what a feature must do](../../decisions/0001-adapt-the-two-ai-native-sdlc-articles.md#where-each-document-lives), and the spec is deleted |
| `code-review-and-quality` lets the reviewing agent approve | [An agent's review is never an approval](../../../conventions/pull-requests.md#review) |
| `planning-and-task-breakdown`, `interview-me` and `/spec` save to `tasks/`, `docs/intent/` and `SPEC.md` | One folder in [`docs/changes/`](../../../conventions/work-documents.md#where-they-live), and tasks only in GitHub Issues |
| `debugging-and-error-recovery` fixes the bug, then writes the test | [The failing test comes first](../../../conventions/commits.md#a-failing-test-for-a-bug) |
| `planning-and-task-breakdown` waits for approval of every plan, and `doubt-driven-development` always asks about a second model | A person approves the plan [only for high risk](../../../AGENTS.md#when-to-ask) |
| `git-workflow-and-versioning` and `code-review-and-quality` use other branch names and allow stacked branches | [Our names, and every branch starts from `main`](../../../conventions/branches.md) |
| `using-agent-skills` says that skills are "workflows, not suggestions" | [Free in the way of working](../../principles.md#2-strict-about-results-free-in-the-way-of-working) |

Squash merging is not a conflict in practice. `git-workflow-and-versioning` argues against it, but clean commits that are squashed at the merge satisfy both.

### What Claude Code allows

- **Fixing the version works.** Wongchon's own marketplace can list agent-skills with a fixed commit (`sha`), and the dependency then resolves to that entry. A range of versions does not work, because agent-skills has no tags of the form `agent-skills--v<version>`.
- **Turning off single skills does not.** The setting `skillOverrides` does not affect skills from plugins in a marketplace. An adopter can block a skill with a deny rule. A user reports that it still stays in the list that the model reads.
- **Nothing says who wins.** We found no statement about which text the model follows when a skill and a project's own rules disagree. Claude Code's documentation calls both "a request, not a guarantee".
- **It costs context in every session.** The names and descriptions of its 26 skills and 5 agents have about 12,100 characters. That is about 3,000 tokens, estimated at 4 characters for each token. The list of skills may use 1% of the context window. Beyond that, Claude Code drops the descriptions of the skills that are used least, and Wongchon's own skills share that limit.

## Options

| | A. Depend on it, unchanged | B. Depend on our own copy without the conflicts | C. Adapt parts into our own skills | D. Write everything ourselves |
|---|---|---|---|---|
| Conflicts | All stay, in 11 of 26 skills | Removed by us | None come in | None come in |
| Engineering knowledge | Included | Included | Not included. An adopter can add it from elsewhere | Not included |
| Context in every session | About 3,000 tokens more | Less, depending on what we cut | Only our own skills | Only our own skills |
| Upkeep | Test each new version, then move the fixed commit | Merge each new version into our copy by hand | None after a passage is adapted | None |
| Licence | Nothing to add | Keep the MIT notice | Keep the MIT notice with adapted text | Nothing to add |
| Fit with the [scope](../../principles.md#scope) | Ships knowledge that the scope leaves out | The same | Fits | Fits |
| Main risk | An agent merges, rewrites history or keeps specs because a skill said so | Upkeep that may be too much for one person | We miss later improvements | We solve again what is already solved well |

## Proposed design

**Option C.** Wongchon does not depend on agent-skills. It writes its own skills for what it decides itself, and reuses ideas and passages from agent-skills where they fit.

- **Why not A:** the conflicts are in the topics that Wongchon exists to settle, and it cannot turn off single skills. The maintainer's experience points the same way: the content worked well, but each project still had to settle its Git and review rules.
- **Why not B:** all 5 skills on Wongchon's own topics would have to be cut or rewritten, and the 10 without a conflict are outside the scope.
- **Why not D:** the content already worked well for the maintainer in other projects, and the MIT licence allows us to use it.
- **What it costs:** an adopter gets no engineering skills from Wongchon. This already follows from the scope. We also have to look for improvements in agent-skills ourselves.

### `constraint-driven-development`

Do not take the skill, but pass its ideas on to the steps that define the quality bar. The skill decides where the bar lives and what the default numbers are, which are open until Steps 4.3 and 4.5. Its defaults are not marked as measured or guessed, as [principle 6](../../principles.md#6-every-rule-earns-its-cost-and-a-guess-is-called-a-guess) asks. These ideas are worth reusing:

- a value that may only get better, for when there is no number yet
- a test of each check with a violation, a clean case and an error of the tool
- five signs that an agent weakened the bar
- exceptions with an owner and an end date

### An adopter who also installs agent-skills

Wongchon neither requires nor supports it. The guide for adopters, which Phase 7 of the roadmap writes, names the conflicts, so that an adopter knows what to expect. Wongchon's rules apply where the two disagree, but we cannot promise that a model follows them.

### Ideas passed on to later steps

These go into the notes of the roadmap. Each step decides for itself whether to use them.

| Step | From | Idea |
|---|---|---|
| 3.3 | `context-engineering` | What to save before a session ends |
| 4.1 | `spec-driven-development`, `interview-me`, `idea-refine` | Turn a vague request into criteria that can be tested, say what must not change, restate the intent, and list what will not be done |
| 4.3 | `performance-optimization` | A loop that keeps or reverts each change, with a log of failed attempts |
| 4.3 | `code-review-and-quality` | Check a finding against the callers and the tests before reporting it |
| 4.3, 4.5, 5.3 | `constraint-driven-development` | The four ideas above |
| 4.4 | `shipping-and-launch`, `observability-and-instrumentation` | A template for a rollback plan, and a short runbook for each alert |

## What the pull request will contain

1. `docs/decisions/0003-….md` with the choice, the options and the reasons.
2. `docs/research/agents/agent-skills-and-similar-tools.md` with the comparison of all 26 skills, and corrections: it leaves out the advice on auto-merge, and more than one bullet covers issues.
3. `docs/research/agents/claude-code-plugin-dependencies-and-updates.md` with the facts about fixing a version, turning off skills and the cost in context.
4. `docs/research/agents/quality-bar.md` with a correction: the sample check accepts any path that ends in `CONSTRAINTS.md`, not only the exact name.
5. `ROADMAP.md` with the notes for later steps, and without the notes for Step 2.3 that this work settles. Step 2.3 stays open for the licence and for what happens to a decision record that is replaced.

If option A or B is chosen instead, we also install a test plugin that depends on agent-skills, as the issue asks.

## Limits

- The comparison is one agent's reading. We checked the quoted lines behind the conflicts against the source, but not every statement about every skill.
- We did not test which text a model follows when both are installed. The harm in option A is therefore a risk that we inferred, not one that we saw.
- The facts about Claude Code come from its documentation and from reports by users, not from a test.
