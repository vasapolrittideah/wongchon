# Spec: how a new project proposes its tech stack and code structure

For [issue #163](https://github.com/vasapolrittideah/wongchon/issues/163). This file is not finished: the requirements and the design follow when the points under To confirm are settled.

## To confirm

These are settled one at a time in chat, in this order:

1. How does a person approve it, and is the yes to `spec.md` enough?
2. What applies to a project that already has code, and to a later change of the stack?

## What a person decided

| Question | Chosen | Not chosen | Who and when |
|---|---|---|---|
| Where is the proposal, and when is it made? | In the `spec.md` of the first work that writes code. If that work is large, the first sub-issue that writes code sets up the project | An issue of its own before the first feature, because the stack could then be chosen before the need is known, and every project would get one more issue, pull request and review. A new document only for the stack, because it adds a kind of document and overlaps with Step 4.5 of the roadmap | @vasapolrittideah, 2026-12-29 |
| What happens if the first work is small? | The first work that writes code is never small. It is at least medium, so it always has a `spec.md`, which can be short. Work that has only documents, settings or tools that check the repository does not count as the first work that writes code | The proposal in the issue with a yes in chat, because the proposal would then have two places and small work a new point to wait at. Building at once and naming the choices afterwards, because the person would not see them before there is code | @vasapolrittideah, 2026-12-29 |
| What must the proposal cover? | [A short list and one test](#what-the-proposal-covers) for everything else | A long fixed list with every library, test tool and folder, because it settles details before there is enough information. Leaving it to the agent, because a large choice could then be made without the person noticing | @vasapolrittideah, 2026-12-29 |
| What must the agent know before it proposes a stack? | [Four points about the project](#what-the-agent-has-to-know-first). The person raised this | Only the issue of the first work, because it does not describe the project as a whole | @vasapolrittideah, 2026-12-29 |

A person can still ask for an issue that only sets up the project. It is then the first work, and the same rules apply to it.

### What the agent has to know first

1. What the project is, which problem it solves and who uses it.
2. Where and how it is used, such as on a phone, without a connection or by many people at once.
3. What will probably follow the first work, as far as it matters for the stack.
4. The person's constraints, such as the budget, the languages they know, technologies that they want or do not want, and data that needs special care.

The agent asks only what the issue or the chat has not answered yet, and follows the rules for asking in `AGENTS.md`. The answers go in the issue of medium work or in `intent.md` of large work, and `spec.md` links to them.

### What the proposal covers

It always answers these six points. If the project does not need one of them, it says so:

1. The language.
2. The main framework.
3. Where data is stored.
4. Where the program runs, such as in a browser, on a phone or at a hosting service.
5. Outside services that are hard to leave, such as for sign-in or payments.
6. The main folders, and what each one is for.

- **The test for anything else:** it belongs in the proposal if it is hard to change later, or if later work will follow it.
- **Left to the build:** small libraries, single files, names of functions, and tools for tests or formatting for which the stack has a usual choice.
- **Each point has** a reason, and the other options if there is a real trade-off. Versions are checked at an official source, not taken from the memory of the model.
