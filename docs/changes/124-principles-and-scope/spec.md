# Spec: Wongchon's principles, scope and adjustable values

This is the spec of [issue #124](https://github.com/vasapolrittideah/wongchon/issues/124), which completes Step 2.2 of the [roadmap](../../../ROADMAP.md). It is deleted before the pull request is ready for review.

The maintainer settled four topics on 2026-12-28, one at a time: what adopters may adjust, how much freedom an agent gets, the scope, and the list of principles with its place. Three details have come up since then and are marked **To confirm**. They are listed together [at the end](#to-confirm).

## Requirements

1. One file holds the principles, each with its reason, one thing that it supports and one that it rules out.
2. The same file says what Wongchon covers and what it leaves to others.
3. Adopters can see which values they may adjust, within which limits, and how a new value gets onto the list.
4. A decision record says why these choices were made and which options were not taken.
5. Other documents link to the file instead of repeating it, and none of them contradicts it.

## The principles

This is the content of `docs/principles.md`. The final wording may differ, but not the meaning.

| | Principle | Reason | Supports | Rules out |
|---|---|---|---|---|
| 1 | **One rule for every project.** Only the values on a short list can be adjusted | Every option brings back a question that Wongchon exists to settle | Another limit for open branches in a larger team | A choice between merge methods |
| 2 | **Strict about results and approval points, free in the way of working,** except for [three kinds of rules](#when-a-rule-may-fix-the-way-of-working) | Fixed steps can hold a strong model back and go out of date, while results can be checked whatever the method | Evidence under Verification in a pull request | A fixed order in which an agent reads the code |
| 3 | **A person decides where a mistake costs the most.** A decision moves to an agent only after it has been shown to be safe | An agent cannot answer for the harm, and rarely stops by itself | A person deciding every merge for now | An agent merging because a change looks harmless |
| 4 | **Enforce with a tool before writing a rule** | A check works every time and costs an agent no tokens to remember | The ruleset on `main` | A written reminder of something that the linter already finds |
| 5 | **One person can follow all of it** | Wongchon is for solo developers and small teams | No required approval on GitHub, because authors cannot approve their own pull request | Anything that only works with a Team or Enterprise plan of Claude |
| 6 | **Every rule earns its cost, and a guess is called a guess** | Rules cost tokens and attention, and few of them have been measured | Calling 400 changed lines a starting value | Adding a rule only because other projects have it |

### When a rule may fix the way of working

Principle 2 leaves the way of working to the agent. A rule may still fix it if **at least one** of these is true:

1. **It is an agreement that a model cannot guess,** such as the format of a commit subject.
2. **It prevents harm that is hard to undo or that reaches the work of others,** such as a worktree for each branch.
3. **The step is itself the evidence,** such as a failing test before the fix of a bug.

Step 3.3 still decides how detailed the agent workflow is. It starts from this principle.

### Two kinds of freedom

Principles 1 and 2 seem to disagree but are about different things. A **project** gets little freedom to change the rules. An **agent** gets much freedom in how it meets them. `docs/principles.md` says so directly.

## What adopters may adjust

The rules themselves are fixed. A value in a rule can be adjusted only if **all three** are true:

1. It is a value, not the rule itself.
2. It has to differ because the projects differ, not because tastes do.
3. If it were fixed, some projects could only break the rule.

This is how the numbers in our rules come out:

| Value | 1 | 2 | 3 | Adjustable |
|---|---|---|---|---|
| [Three open work branches](../../../conventions/branches.md) in a repository | Yes | Yes: it depends on how many people work at once | Yes: five people cannot each have a branch | **Yes** |
| [400 changed lines](../../../conventions/pull-requests.md#size) in a pull request | Yes | Not shown | No: the author can explain why the work was not split | No |
| [Two days](../../../conventions/branches.md) for a branch | Yes | Not shown | No: the work can be split | No |
| [Three rounds](../../../conventions/pull-requests.md#rounds) of agent review | Yes | Not shown | No: a person decides what is left | No |
| [72 characters](../../../conventions/commits.md#subject) in a commit subject | Yes | No | No | No |

So the list starts with one value. Step 6.2 tests the numbers that stay fixed, and can change them for everyone.

- **Limits of the value (to confirm):** the default is three. A project where several people work may set up to three for each of them. A project of one person keeps three.
- **The reason for a change** is written next to the value.
- **A new value** gets onto the list through an issue in Wongchon's own repository, with an answer to the three questions.
- **Exceptions for one project are not possible.** A project that needs another rule either proposes a change to Wongchon or does not use it, as the [README](../../../README.md#which-projects-it-fits) says.

### Facts about a project are not adjustments

Some things have to be filled in by every project, such as its commit scopes and the linters for its languages. They do not change a rule, so they are not on the list. Step 4.5 decides what each project fills in.

### Where the value is stored

This is left to Steps 4.5 and 5.4. The option of a Claude Code plugin called `userConfig` is not enough by itself, because Claude Code [ignores values from a project's settings](https://code.claude.com/docs/en/settings-reference#pluginconfigs). The value has to be in a file in the adopter's repository. Until the plugin exists there are no adopters, so nothing is missing in the meantime.

## Scope

Wongchon covers Git and GitHub in full. For the other stages it covers only the **handoff**: which document or result one stage gives to the next, who approves it, and what proves that it is done.

| Wongchon decides | Wongchon does not decide |
|---|---|
| Issues, branches, commits, pull requests, review and merging | What to build |
| Work that needs design has a `spec.md` that a person accepts | Which architecture is best |
| Every criterion about behaviour has a test | The test framework, or how to design a test |
| A person allows every release, and the rollback command has worked once | Where the product is deployed |
| Where Wongchon's own files go | The tech stack and the structure of the code, which the agent proposes and a person approves |

- **It fits** solo developers and small teams that use GitHub and Claude Code and accept all the rules.
- **It does not fit** a project that wants to mix it with another process, or practices that need a large organisation.
- **Engineering knowledge is not the core of Wongchon.** This does not settle Step 2.3, which chooses between depending on agent-skills, adapting it and writing our own.

## Options that were not taken

| Question | Chosen | Not taken |
|---|---|---|
| What may adopters adjust? | Only values on a list | Nothing · Every rule, with a recorded reason |
| How much freedom does an agent get? | Strict results, with three kinds of exceptions | Detailed steps · Full freedom |
| How far does the scope reach? | Git and GitHub in full, handoffs elsewhere | Only Git and GitHub · Every stage, with engineering knowledge |
| Where do the principles live? | `docs/principles.md` and a decision record | In the README · Only in a decision record |

The reasons against them:

- **Nothing can be adjusted:** a team of five would have to break the limit of three branches.
- **Every rule can be adjusted:** this is the mix of processes that the README rules out.
- **Detailed steps:** they may help weaker models, but can hold back stronger ones.
- **Full freedom:** rules that prevent harm, such as one worktree for each branch, would go too.
- **Only Git and GitHub:** this contradicts the six stages in ADR-0001.
- **Every stage with engineering knowledge:** it would be large, go out of date quickly and repeat other tools.

## Evidence

The choices rest on judgement, supported by these sources. We found no comparison of fixed and adjustable rules, and no study of rule sets for agents that measures it.

- [Prettier](https://prettier.io/docs/option-philosophy) is sorry for some of its options, which made teams argue and are hard to remove. It has stopped accepting requests for more.
- [StandardJS](https://standardjs.com/) does not change a rule on request, but lets a project name the files to ignore.
- [BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/toolsmith/make-a-skill-customizable.md) calls every setting a promise to stay compatible. It asks whether the setting differs between users, is an input, and would otherwise force a fork. Our three questions are adapted from these.
- [The Scrum Guide](https://scrumguides.org/scrum-guide.html) allows using only parts of Scrum, but says that the result is not Scrum.
- A user of agent-skills [asked for settings for each project](https://github.com/addyosmani/agent-skills/issues/18), with a limit of 400 lines for a pull request as an example, because forks drift away. This speaks against fixing everything.
- The mixed evidence on the freedom of agents is in [agents/rules-and-strong-models.md](../../research/agents/rules-and-strong-models.md).

## Changes to the repository

| File | Change |
|---|---|
| `docs/principles.md` | New: the principles, what adopters may adjust, and the scope |
| `docs/decisions/0002-*.md` | New: ADR-0002, one record for the first three topics, because they depend on each other **(to confirm)** |
| `docs/research/tooling/` | New file on how other tools let projects adjust their rules |
| `docs/research/agents/` | New file on the settings of a Claude Code plugin and where their values are stored |
| `README.md` | Keep why Wongchon exists and which projects it fits, shortened, with a link to the principles. Say that a listed value is not a mix of processes. Add the new file to the table of documents |
| `AGENTS.md` | Under "Read before you start", say to read `docs/principles.md` before proposing or changing a rule |
| `conventions/branches.md` | Say that adopters may adjust the limit of three branches, with a link. The limit in this repository stays three |
| `docs/decisions/0001-*.md` | Where it leaves to Step 2.2 what adopters may adjust, link to ADR-0002 |
| `GLOSSARY.md` | Add **Adjustable value** and **Handoff** |
| `ROADMAP.md` | Mark Step 2.2 as done, make 2.3 the current step and remove the notes for 2.2. Add the notes below |
| Research files that name a note for Step 2.2 | Correct their "Used by" section |

**Cost in tokens, as a guess and not measured:** `AGENTS.md` grows by one line in every session. An agent that changes a rule also reads `docs/principles.md`, at one to two thousand tokens.

### New notes in the roadmap

- **3.3:** the agent workflow starts from principle 2.
- **4.5:** choose the file for the adjustable value, and list the facts that each project fills in.
- **4.6:** compare every rule with the principles. Two rules in `AGENTS.md` and `conventions/issues.md` fix the way of working and may fit none of the three kinds: doing research with a subagent, and working on only one issue in each session **(to confirm)**. Both stay in force until then.
- **5.4:** a value that cannot be read must stop with an error, not fall back to the default in silence.

## Out of scope

- Changing any existing rule, apart from the sentence in `conventions/branches.md` on who may adjust the limit.
- What the [issue](https://github.com/vasapolrittideah/wongchon/issues/124) lists as out of scope.

## To confirm

1. **The limits of the one adjustable value:** up to three open branches for each person who works in the repository, and three for one person. This number is a guess that extends the current limit.
2. **One decision record** for what adopters may adjust, the freedom of agents and the scope, instead of three.
3. **Two rules named in the note for Step 4.6** as possible conflicts: research with a subagent, and one issue in each session.
