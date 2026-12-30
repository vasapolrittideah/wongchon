# Principles and scope

These principles decide what becomes a rule in Wongchon, what adopters may adjust and what Wongchon leaves to others. Use them to judge a new rule, tool or option. [ADR-0002](decisions/0002-fix-the-rules-and-free-the-way-of-working.md) says why they were chosen and what was not.

## The principles

| | Principle | Supports, for example | Rules out, for example |
|---|---|---|---|
| 1 | [One rule for every project](#1-one-rule-for-every-project) | A higher limit for open branches in a larger team | A choice between merge methods |
| 2 | [Strict about results, free in the way of working](#2-strict-about-results-free-in-the-way-of-working) | Evidence under Verification in a pull request | A fixed order in which an agent reads the code |
| 3 | [A person decides where a mistake costs the most](#3-a-person-decides-where-a-mistake-costs-the-most) | A person deciding every merge for now | An agent merging because a change looks harmless |
| 4 | [Enforce with a tool before writing a rule](#4-enforce-with-a-tool-before-writing-a-rule) | The ruleset on `main` | A written reminder of something that the linter already finds |
| 5 | [One person can follow all of it](#5-one-person-can-follow-all-of-it) | No required approval on GitHub | Anything that only works with a Team or Enterprise plan of Claude |
| 6 | [Every rule earns its cost, and a guess is called a guess](#6-every-rule-earns-its-cost-and-a-guess-is-called-a-guess) | Calling 400 changed lines a starting value | Adding a rule only because other projects have it |

Principles 1 and 2 are about two different freedoms. A **project** gets little freedom to change the rules. An **agent** gets much freedom in how it meets them.

### 1. One rule for every project

Wongchon gives one decided rule instead of a list of options, and it is the same for every adopter. Only the values under [What adopters may adjust](#what-adopters-may-adjust) can differ.

**Why:** Wongchon exists to settle questions once, and every option opens one of them again.

### 2. Strict about results, free in the way of working

Rules say what must be true at the end, what proves it and where a person approves. How to get there is left to the agent. A rule may fix the way of working only if **at least one** of these is true:

- **It is an agreement that a model cannot guess,** such as the [format of a commit subject](../conventions/commits.md#subject).
- **It prevents harm that is hard to undo or that reaches the work of others,** such as [a worktree for each branch](../conventions/branches.md#one-worktree-for-each-branch).
- **The step is itself the evidence,** such as a [failing test before the fix of a bug](../conventions/commits.md#a-failing-test-for-a-bug).

**Why:** a result can be checked whatever the method was. Fixed steps can hold a strong model back and go out of date with the next one. The evidence is mixed.

### 3. A person decides where a mistake costs the most

A person makes the decisions that are hard to undo or that change the direction of the work. A decision moves to an agent only after it has been shown to be safe.

**Why:** a person has to answer for the result, and in the one test that we found, agents rarely stopped to hand a step to a person as the rules asked.

### 4. Enforce with a tool before writing a rule

If a tool can check something, use the tool. Do not also write a reminder of what the tool finds or fixes by itself. An agreement that an agent must know before it starts stays written down, even when a tool enforces it.

**Why:** a check works every time, while an agent can miss or forget a written rule. A rule also costs tokens in each session that reads it.

### 5. One person can follow all of it

Every rule must work for a person who works alone, on the plans that such a person has. Where a plan of GitHub lacks something, the rules say what to do instead.

**Why:** Wongchon is for solo developers and small teams. A rule that needs a second person or a large organisation would be broken from the first day.

### 6. Every rule earns its cost, and a guess is called a guess

Before adding a rule, compare what it costs, in tokens and in attention, with what it brings. Say which numbers were measured and which are a guess or a starting value.

If the trial project is to test a rule or a choice:

- Say so with exactly the words `the trial project will test`, as plain text without a link or bold inside them.
- In the same pull request, make sure that a note for Step 6.2 in [ROADMAP.md](../ROADMAP.md#notes-for-later-steps) links to the file and says what to count.

This applies to every Markdown file except those in `docs/research/` and `docs/active-work/`, and `ROADMAP.md` itself. `mise run check` [finds a file without a note](../COMMANDS.md#tools-for-each-kind-of-file), but only by these words.

**Why:** few rules for working with agents have been measured. Someone who knows that a number is a guess can test it and change it. Without a note, nobody is told to do the test, and the guess stays a rule for good. The words are fixed so that a sentence that only mentions the trial project does not stop a merge. The cost is that a promise in other words is missed.

## What adopters may adjust

A value in a rule can be adjusted only if **all three** are true:

1. It is a value, not the rule itself.
2. It has to differ because projects differ, not because tastes do.
3. If it were fixed, some projects could only break the rule.

So far, one value meets all three:

| Adjustable value | Default | Limits |
|---|---|---|
| [Work branches open at once](../conventions/branches.md) in a repository | 3 | Up to three for each person who works in the repository. One person keeps three |

- Write the reason next to a value that differs from the default.
- To add a value to the table, open an issue in Wongchon's own repository and answer the three questions there.
- There are no exceptions for a single project. An adopter who needs another rule can propose a change to Wongchon. Until it is accepted, the rule stays.

Other numbers do not pass. For example, a pull request of more than [400 changed lines](../conventions/pull-requests.md#size) is allowed if the author explains why it was not split, so nobody has to break that rule.

**Facts about a project are not adjustments.** Every project fills in things such as its commit scopes, the linters for its languages and the areas that are [sensitive](../conventions/issues.md#risk-level) in it. They do not change a rule. A sensitive area can only raise the risk level of a change.

**Why:** a team of five cannot work with three branches, so a fixed limit would make it break the rule. The list starts short because a value is easier to add than to take away. The limit of three for each person is a guess that extends the limit for one person.

## Scope

Wongchon covers Git and GitHub in full. In the other parts of the [six stages](../GLOSSARY.md) it covers only the [handoff](../conventions/handoffs.md): what one stage gives to the next, who approves it, and what proves that it is done.

| Wongchon decides | Wongchon does not decide |
|---|---|
| How issues, branches, commits, pull requests, reviews and merges work | What to build |
| Work that needs design has a `spec.md` that a person accepts | Which architecture is best |
| Every criterion about the behaviour of a feature has a [test](../conventions/tests.md) | The test framework, or how to design a test |
| What a [quality bar](../conventions/quality-bar.md) contains, and who allows an exception to it | The numbers in it |
| A person allows every release. The command that rolls a release back has worked once before the first one, unless the product [cannot be rolled back at all](../conventions/rollbacks.md#the-section-in-commandsmd) | Where the product is deployed |
| Where Wongchon's own files go | The [tech stack](../conventions/tech-stack.md) and the [structure of the code](../conventions/code-structure.md). The agent recommends them and a person chooses |

A rule may also reach inside another stage if it meets one of the [three tests in principle 2](#2-strict-about-results-free-in-the-way-of-working), such as running unattended agents in a sandbox. The choices in [ADR-0001](decisions/0001-adapt-the-two-ai-native-sdlc-articles.md) stay.

- **It is for** solo developers and small teams that use GitHub and Claude Code and accept all the rules.
- **It is not for** projects that want to mix it with another process, or for practices that need a large organisation.
- **Engineering knowledge is not its core.** How to design, write and test code well comes from the agent, the adopter or other tools.

**Why:** this follows from principle 2. Knowledge about engineering is large, changes quickly and exists in other tools. What gets lost between stages, and who decides, is what those tools can leave open.
