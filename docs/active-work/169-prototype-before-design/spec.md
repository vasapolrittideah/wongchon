# Spec: when an agent may build a prototype before the design is settled

For [issue #169](https://github.com/vasapolrittideah/wongchon/issues/169). This file is not finished: the choices under To confirm are still open, and the sections Requirements, Design and Risks follow when a person has settled them.

## To confirm

One topic at a time, in this order:

1. What happens to the code after the prototype has given its answer, and who deletes it.
2. Where the result is recorded, so that `spec.md` can rely on it.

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

The evidence for both choices is in [agents/prototypes.md](../../research/agents/prototypes.md).

## What the agent filled in

- **A prototype that has to change a real file,** such as an existing page, does so in a commit of its own, so that it is easy to take out again.
- **A short script that needs nothing from the project** and is finished in the same session may be in a temporary folder outside the repository instead.
