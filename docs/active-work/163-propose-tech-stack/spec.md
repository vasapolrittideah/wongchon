# Spec: how a new project proposes its tech stack and code structure

For [issue #163](https://github.com/vasapolrittideah/wongchon/issues/163). This file is not finished: the requirements and the design follow when the points under To confirm are settled.

## To confirm

These are settled one at a time in chat, in this order:

1. What must the proposal cover, and what is left to the build?
2. How does a person approve it, and is the yes to `spec.md` enough?
3. What applies to a project that already has code, and to a later change of the stack?

## What a person decided

| Question | Chosen | Not chosen | Who and when |
|---|---|---|---|
| Where is the proposal, and when is it made? | In the `spec.md` of the first work that writes code. If that work is large, the first sub-issue that writes code sets up the project | An issue of its own before the first feature, because the stack could then be chosen before the need is known, and every project would get one more issue, pull request and review. A new document only for the stack, because it adds a kind of document and overlaps with Step 4.5 of the roadmap | @vasapolrittideah, 2026-12-29 |
| What happens if the first work is small? | The first work that writes code is never small. It is at least medium, so it always has a `spec.md`, which can be short. Work that has only documents, settings or tools that check the repository does not count as the first work that writes code | The proposal in the issue with a yes in chat, because the proposal would then have two places and small work a new point to wait at. Building at once and naming the choices afterwards, because the person would not see them before there is code | @vasapolrittideah, 2026-12-29 |

A person can still ask for an issue that only sets up the project. It is then the first work, and the same rules apply to it.
