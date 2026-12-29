# Tech stack

Wongchon does not choose the tech stack of a project, and neither does the agent. The agent recommends what fits the project and a person chooses, before any code depends on it. The proposal includes the [code structure](code-structure.md).

## When there is a proposal

| Work | Proposal |
|---|---|
| The first work that writes code in a project | All [six points](#what-the-proposal-covers) |
| Later work that adds or changes one of the six points | [Only those points](#a-project-that-already-has-code) |
| Any other work | None |

- **Code** means the code of the product. Documents, settings and tools that check the repository do not count.
- **The proposal is a part of `spec.md`,** so this work is medium or large, [never small](issues.md#work-size). A short `spec.md` is fine.
- **If the first work is large,** the first sub-issue that writes code sets up the project.
- **All other work that writes code** in the project [waits](issues.md#work-that-waits-for-other-work) until the first work is merged. If the first work is large, it waits only for the sub-issue that sets up the project. If you are asked to start on work that has to wait, record what blocks it and tell the person.

## What to know first

Before you propose a stack, you need to know:

1. what the project is, which problem it solves and who uses it
2. where and how it is used, such as on a phone, without a connection or by many people at once
3. what will probably follow the first work, as far as it matters for the stack
4. the person's constraints, such as the budget, the languages they know, technologies that they want or do not want, and data that needs special care

[Ask](../AGENTS.md#when-to-ask) only for what the issue, the chat and the repository do not answer. Write the answers in the issue of medium work or in the `intent.md` of large work, [not in `spec.md`](work-documents.md#what-they-contain). Only a technology that the person names for one of the six points below is a decision, and [goes in `spec.md`](#how-it-is-approved).

## What the proposal covers

Answer these six points. If the project does not need one, such as a database, say so:

1. The language.
2. The main framework.
3. Where data is stored.
4. Where the program runs, such as in a browser, on a phone or at a hosting service.
5. Outside services that are hard to leave, such as for sign-in or payments.
6. The [code structure](code-structure.md).

- **Add anything else** that is hard to change later, or that later work will follow.
- **Leave the rest to the build,** such as small libraries, names of functions, and tools for tests or formatting for which the stack has a usual choice.
- **Recommend an answer for each point,** with the other options and why yours fits the project best. If you see no other sensible option, say why.
- **Check each version at an official source,** such as the package registry. Do not take it from memory.

## How it is approved

**The person chooses every point.** Never settle one by yourself, even if you see only one sensible answer or the options are equally good. Each point goes in one of two [sections of `spec.md`](work-documents.md#specmd):

| The point | Section |
|---|---|
| Was already named by the person, such as in "use this framework" | What a person decided. Do not ask again |
| Any other | To confirm, with your recommendation. The person chooses before you ask for the yes to `spec.md` |

[When to ask](../AGENTS.md#when-to-ask) says which questions can go together.

Build nothing before the person has [accepted `spec.md`](work-documents.md#writing-them). Setting up the project and installing the packages of the stack count as building. The one exception is a [prototype](prototypes.md). In a project without packages, a prototype with a framework needs a yes first, and it settles none of the six points.

## A project that already has code

- **If your work adds or changes none of the six points,** there is no proposal. [Follow what the code does](agent-workflow.md#reading-before-a-change).
- **If your work adds or changes one of the six points,** such as another database or a mobile app beside a website, propose only those points. What you have to know first, what the proposal says about each point and how it is approved stay the same. Other work does not have to wait.
- **If it replaces something,** `spec.md` also says how the move happens, under Design, and how it can be undone, under Risks.
- **A newer version** of something that the project already uses needs no proposal. It can still need design, which the [work size](issues.md#work-size) decides.

A project that starts to use Wongchon does not write a proposal for the stack that it already has.

**Why:** the first code decides much of what follows, and an agent that just starts can settle it without the person noticing. In one study, models used Python in 58% of the cases where it was a poor fit, and what they recommended seldom matched what they then used. The proposal is in the `spec.md` of real work, because the stack should fit what will be built, and because the person already reads and accepts that file. The person chooses each point, because the stack is hard to change later and a choice inside a long file is easy to miss. The cost is more questions at the start of a project. Other work waits for the setup, because two sessions could otherwise choose different stacks. The list is short, because details that are fixed early and turn out wrong spread to everything built on them. Versions are checked, because models often name old ones with known vulnerabilities. Another cost is that even a small first program needs a `spec.md` and a `plan.md`, once for each project. No study that we found compares ways to approve a stack, or says which choices are the hardest to change. The six points and the four things to know first are therefore guesses, and the trial project will test them. See [documents/tech-stack-and-structure-proposals.md](../docs/research/documents/tech-stack-and-structure-proposals.md) and [agents/technology-choices-and-later-changes.md](../docs/research/agents/technology-choices-and-later-changes.md).
