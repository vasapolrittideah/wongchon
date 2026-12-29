# Spec: when an agent may build a prototype before the design is settled

For [issue #169](https://github.com/vasapolrittideah/wongchon/issues/169). This file is not finished: the choices under To confirm are still open, and the sections Requirements, Design and Risks follow when a person has settled them.

## To confirm

Where the result of a prototype is recorded, so that `spec.md` can rely on it.

## What a person decided

**May an agent build a prototype before the design is settled, and does it ask first?** @vasapolrittideah decided on 2026-12-29: the agent may build one by itself within narrow limits, and asks first for anything beyond them. All four limits must be met:

1. The work is medium or large. Small work has no Design stage.
2. The prototype answers one question. The answer would change the design, and reading, research or asking the person cannot give it.
3. It runs only on the computer where the agent works. It uses no real data, no secrets, no new account, no service that costs money, and no package that the project does not have yet.
4. The agent stops when it has the answer, and tells the person what it tried and what came out.

A prototype never replaces the yes to `spec.md`.

Not chosen: no prototypes at all, with such questions left to the person under To confirm. Also not chosen: a prototype only after a yes each time.

**Where is the code while it is being tried, and does it count towards the limit of three work branches?** @vasapolrittideah decided on 2026-12-29: on the work branch of the issue, committed, in the folder `prototype/` inside the folder of the work in `docs/active-work/`. It adds no branch, so nothing more counts towards the limit.

Not chosen: a branch of its own, and a temporary folder outside the repository.

**What happens to the code afterwards, and who deletes it?** @vasapolrittideah decided on 2026-12-29: the code is thrown away, and the real build is written anew from `spec.md`. A small part may move into the real build only if the accepted `spec.md` names it and it gets a test.

- A small part is something that works by itself, such as one function or one query. A screen is always written anew.
- The agent deletes the folder `prototype/` by itself, after the yes to `spec.md` and before the real build starts. Until then the person can open the prototype while reading the spec.
- In large work, the agent deletes it before the pull request with `spec.md` is ready for review, so that the code never reaches `main`.
- The rule in `AGENTS.md` to ask before deleting work that is not merged gets an exception for this folder.

Not chosen: throwing all of it away without exception, and building on the prototype.

The evidence for these three choices is in [agents/prototypes.md](../../research/agents/prototypes.md).

## What the agent filled in

- **A prototype that has to change a real file,** such as an existing page, does so in a commit of its own, so that it is easy to take out again.
- **A short script that needs nothing from the project** and is finished in the same session may be in a temporary folder outside the repository instead.
