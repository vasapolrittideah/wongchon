# Spec: the format of `plan.md` and when a plan is ready

For [issue #167](https://github.com/vasapolrittideah/wongchon/issues/167), which holds the problem, the acceptance criteria and what is out of scope. The evidence is in [documents/plan-formats.md](../../research/documents/plan-formats.md) and [documents/what-helps-in-a-plan.md](../../research/documents/what-helps-in-a-plan.md). This is a draft: the requirements and the design follow when nothing is left under To confirm.

## To confirm

1. What does a plan name as proof when the work has no tests?
2. When is a plan ready, and how does an agent check this?
3. Where is the yes to the plan of High work recorded, for small, medium and large work?

## What a person decided

| Question | Chosen | Not chosen | Who and when |
|---|---|---|---|
| Which sections does `plan.md` have? | Two, Order and Proof, always. Risks are only in `spec.md` | The four of the playbook (files that change, order of work, risks, proof), because risks would be in two places and the steps already name the files. A detailed list of tasks with commands and expected results, because it is long and fixes more of the way of working than needed | @vasapolrittideah, 2026-12-29 |

## What the agent filled in

- **The plan starts with links** to `spec.md` and the issue, above the two sections.
- **Each step in Order** says what is done, to which files or parts, and which requirements of `spec.md` it meets.
- **No code in the plan.** An interface that has to be fixed before the build belongs in `spec.md`.
