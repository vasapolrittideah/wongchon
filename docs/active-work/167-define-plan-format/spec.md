# Spec: the format of `plan.md` and when a plan is ready

For [issue #167](https://github.com/vasapolrittideah/wongchon/issues/167), which holds the problem, the acceptance criteria and what is out of scope. The evidence is in [documents/plan-formats.md](../../research/documents/plan-formats.md) and [documents/what-helps-in-a-plan.md](../../research/documents/what-helps-in-a-plan.md). This is a draft: the requirements and the design follow when nothing is left under To confirm.

## To confirm

1. Where is the yes to the plan of High work recorded, for small, medium and large work?

## What a person decided

| Question | Chosen | Not chosen | Who and when |
|---|---|---|---|
| Which sections does `plan.md` have? | Two, Order and Proof, always. Risks are only in `spec.md` | The four of the playbook (files that change, order of work, risks, proof), because risks would be in two places and the steps already name the files. A detailed list of tasks with commands and expected results, because it is long and fixes more of the way of working than needed | @vasapolrittideah, 2026-12-29 |
| What does a plan name as proof when the work has no tests? | One rule for all work: every requirement has a proof that someone else can repeat and that gives a clear result. When the work changes the meaning of a rule that agents follow, a new agent must also try the new text on made-up cases | Only the general rule, because an agent could choose weak proof for an important rule. A fixed table for each kind of work, because it is long, cannot cover all work and goes out of date | @vasapolrittideah, 2026-12-29 |
| Does work without tests need an eval, which is a kept set of cases that is run again after each change? | No. The one trial by a new agent is enough for now | A full eval, because [ADR-0001](../../decisions/0001-adapt-the-two-ai-native-sdlc-articles.md#verify-and-evals) leaves evals of the agent's setup to Phase 8, when there is enough work on code. The cost: one trial does not show whether a new rule makes other work worse | @vasapolrittideah, 2026-12-29 |
| When is a plan ready, and who checks it? | When someone who never saw the conversation could build from the repository, the issue, `spec.md` and `plan.md`. The author agent checks every plan against the five points below | A new agent that also reads the plans of High work, or all plans, because the evidence that it finds more is weak, a person reads the plans of High work, and a new agent reviews the finished change anyway. The cost: a gap that the author does not see is found only in the build or the review | @vasapolrittideah, 2026-12-29 |

The five points for every plan:

1. Every requirement in `spec.md` has a step and a proof.
2. Every step leads back to a requirement, or is one that our rules ask for.
3. No requirement, design choice or reason is written only in the plan.
4. The files and commands that it names exist, or the plan says that it creates them.
5. No question is open, and nothing needs the conversation to be understood.

## What the agent filled in

- **The plan starts with links** to `spec.md` and the issue, above the two sections.
- **Each step in Order** says what is done, to which files or parts, and which requirements of `spec.md` it meets.
- **No code in the plan.** An interface that has to be fixed before the build belongs in `spec.md`.
- **What counts as proof besides a test:** a command with its expected result, a search for text that must be gone, a comparison with a named source, or something that must be seen when it is opened. "Read it again" does not count unless the plan says what is compared with what.
- **For a settings file,** the proof runs the real tool on a case that must pass and on one that must be refused, such as a right and a wrong commit subject for a check on commit messages. @vasapolrittideah agreed to this example on 2026-12-29.
- **The trial by a new agent:** the plan holds the cases and the expected answers before the trial. The new agent sees neither the plan nor the answers.
- **What cannot be proven** is named in the plan, with the reason.
- **The check of the five points** comes before the build, and before the request for a yes if the risk is High. Its result is not written down.
