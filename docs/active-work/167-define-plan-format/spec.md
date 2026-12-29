# Spec: the format of `plan.md` and when a plan is ready

@vasapolrittideah accepted this file and `plan.md` on 2026-12-29, as they were in [commit 34e3f83](https://github.com/vasapolrittideah/wongchon/blob/34e3f83a122feb225534c654b1fb1233f4563039/docs/active-work/167-define-plan-format/spec.md). On the same day they accepted the later changes in the last two rows of What a person decided, which are in this version.

For [issue #167](https://github.com/vasapolrittideah/wongchon/issues/167), which holds the problem, the acceptance criteria and what is out of scope. The evidence is in [documents/plan-formats.md](../../research/documents/plan-formats.md) and [documents/what-helps-in-a-plan.md](../../research/documents/what-helps-in-a-plan.md).

## What a person decided

| Question | Chosen | Not chosen | Who and when |
|---|---|---|---|
| Which sections does `plan.md` have? | Two, Order and Proof, always. Risks are only in `spec.md` | The four of the playbook (files that change, order of work, risks, proof), because risks would be in two places and the steps already name the files. A detailed list of tasks with commands and expected results, because it is long and fixes more of the way of working than needed | @vasapolrittideah, 2026-12-29 |
| What does a plan name as proof when the work has no tests? | One rule for all work: every requirement has a proof that someone else can repeat and that gives a clear result. When the work changes the meaning of a rule that agents follow, a new agent must also try the new text on made-up cases | Only the general rule, because an agent could choose weak proof for an important rule. A fixed table for each kind of work, because it is long, cannot cover all work and goes out of date | @vasapolrittideah, 2026-12-29 |
| Does work without tests need an eval, which is a kept set of cases that is run again after each change? | No. The one trial by a new agent is enough for now | A full eval, because [ADR-0001](../../decisions/0001-adapt-the-two-ai-native-sdlc-articles.md#verify-and-evals) leaves evals of the agent's setup to Phase 8, when there is enough work on code. The cost: one trial does not show whether a new rule makes other work worse | @vasapolrittideah, 2026-12-29 |
| When is a plan ready, and who checks it? | When someone who never saw the conversation could build from the repository, the issue, `spec.md` and `plan.md`. The author agent checks every plan against five points (requirement 12) | A new agent that also reads the plans of High work, or all plans, because the evidence that it finds more is weak, a person reads the plans of High work, and a new agent reviews the finished change anyway. The cost: a gap that the author does not see is found only in the build or the review | @vasapolrittideah, 2026-12-29 |
| Where is the yes to the plan of High work recorded? | At the top of the document that was approved, or in the issue if there is no document (requirements 15 to 20) | Always in the issue, because medium work would record it twice, and the issue does not show which version of the plan was approved. In a commit message, because it is hard to find and adds one more place to look | @vasapolrittideah, 2026-12-29 |
| Do six later changes stay? New agents that tried the rules, and the review, had found gaps | Yes, all six: another try after a corrected text (9), a reason in place of a proof (12, point 1), a plan that is ready although `spec.md` has questions under To confirm (12, point 5), the Risks of work that becomes High (17), the place of a yes to a difference from a merged `spec.md` (18), and the line that moves to the pull request (19) | Taking any of them out. The author agent had put the first five in the rules without asking first, which was a mistake | @vasapolrittideah, 2026-12-29 |
| Does the line with the yes move only in a sub-issue? The second review round found that medium work that became High, and a yes after `plan.md` was deleted, had no place | No, whenever a pull request deletes `plan.md`, and for each yes that only that file holds. A later yes to the plan goes to the same place (19) | A separate issue for the two cases | @vasapolrittideah, 2026-12-29 |

## What the agent filled in

- **The details of the two sections:** the links at the top, what a step says, and no code in the plan (requirements 2 to 4). The steps that every piece of work has, such as the review, need not be listed, because [conventions/agent-workflow.md](../../../conventions/agent-workflow.md#the-steps) has them.
- **What counts as proof, and what does not** (requirements 6 and 7), and how a new agent tries a rule (requirement 9).
- **A new agent tries a rule only in work that has a plan,** so medium and large work. Small work has no `plan.md`. The other option is to ask for it in all work, which costs more tokens and reaches beyond the format of the plan.
- **Two exceptions in the first of the five points:** a requirement that says what must stay the same needs a proof but no step, and a sub-issue of large work covers only its own part of `spec.md`.
- **Work that becomes High during the build** records the yes at the top of `plan.md`, or in the issue if there is no file (requirement 17).
- **`GLOSSARY.md` gets one term,** proof, because a proof in the plan is easy to confuse with a result under Verification in the pull request.
- **No decision record.** The rules are text that a later pull request can change, so they are not hard to reverse, which the [test for a record](../../../AGENTS.md#documents) asks for. The reasons go in the Why part of `conventions/work-documents.md`, and ADR-0001 gets the result in the row that left it open.
- **`ROADMAP.md`** marks Step 4.2 as In progress, because this is its first issue, and gets a note for Step 6.2 to test the guesses.

## Requirements

**The format**

1. `plan.md` always has two sections with fixed names and a fixed order: Order and Proof. It has no others. This is the same for medium work and for a sub-issue of large work.
2. Above the sections, it links to `spec.md` and to the issue.
3. **Order** is a numbered list of steps. Each step says what is done, to which files or parts, and which requirements of `spec.md` it meets, or which of our rules asks for it.
4. The plan holds no code. An interface that has to be fixed before the build belongs in `spec.md`. So do risks and the way to undo the work.

**The proof**

5. **Proof** names, for every requirement that the pull request covers, something that someone else can repeat and that gives a clear result. Behaviour of code is proven by a test, as the rules already ask.
6. Without a test, these count: a command with its expected result, a search for text that must be gone, a comparison with a named source, or something that must be seen when it is opened.
7. "Read it again" does not count unless the plan says what is compared with what.
8. For a settings file, the proof runs the real tool on a case that must pass and on one that must be refused.
9. If the work changes the meaning of a rule or instruction that agents follow, a new agent also tries the new text on made-up cases. The plan holds the cases and the expected answers when it is ready. That agent sees neither the plan nor the answers. If an answer differs, the text is corrected and a new agent tries that part again. The result goes under Verification in the pull request. New wording with the same meaning does not need this.
10. If something cannot be proven, the plan says so, with the reason. No kept set of evals is required.

**When a plan is ready**

11. A plan is ready when someone who never saw the conversation could build from the repository, the issue, `spec.md` and `plan.md`.
12. The author agent checks every plan against five points:
    1. Every requirement that the pull request covers has a step, and a proof or the reason why it cannot be proven. A requirement that something stays the same needs no step.
    2. Every step leads back to a requirement, or is one that our rules ask for.
    3. No requirement, design choice or reason is written only in the plan.
    4. The files and commands that it names exist, or the plan says that it creates them.
    5. No question is open, except under To confirm in a `spec.md` that goes to the person with the plan, and nothing needs the conversation to be understood.
13. It does this before the build, and before it asks for a yes if the [risk level](../../../conventions/issues.md#risk-level) is High. It corrects what it finds and does not write the result down.
14. No other agent has to read the plan before the build.

**Where a yes is recorded**

15. The yes to a plan is recorded as one line that says who approved it and when:

    | Work with the risk level High | Place |
    |---|---|
    | Small | The issue, on the line after the risk. It also sums up the approach that was approved |
    | Medium | The top of `spec.md`, in one line for `spec.md` and `plan.md` together |
    | A sub-issue of large work | The top of `plan.md` |
    | A vulnerability that is fixed in private | A comment on the advisory. For small work, it also sums up the approach |

16. The line is there before the build starts. In a file, it is committed and pushed.
17. If the work becomes High during the build, the agent adds the Risks to `spec.md`, which High work always has, before it asks. The yes to the rest goes at the top of `plan.md`, or in the issue if there is no file.
18. A yes to a difference from a merged `spec.md`, found in a sub-issue, goes at the top of the `plan.md` of that sub-issue. After a new yes to the same thing, the agent replaces the line.
19. When a pull request deletes `plan.md`, each line with a yes that only that file holds moves to the description of the pull request, under the link to `spec.md`. A later yes to the plan is recorded there too.
20. An agent that continues the work also counts a yes that `plan.md` records. A yes that only a progress note mentions still does not count, except on an advisory, where the note is a comment.

**What must stay the same**

21. These keep their meaning: which work gets a `plan.md`, which plans a person approves, when the agent asks again after a difference, when `plan.md` is deleted, and the sections of `intent.md` and `spec.md`.
22. `plan.md` never holds a requirement, a design choice or a reason that is only written there.
23. The format works as a comment on an advisory, which has no files.

What must not happen is in requirements 4, 7 and 22, and edge cases are in 10, 17 and 23.

## Design

| File | Change |
|---|---|
| `conventions/work-documents.md` | A section `plan.md` under What they contain (1 to 14), in place of the paragraph on Step 4.2. A section Recording a yes under Writing them (15 to 19), which also takes over the bullet on accepting the spec of medium work. The table says "what proves it" instead of "which tests prove it". The reasons and the guesses go in Why |
| `conventions/agent-workflow.md` | The rows on `plan.md` and on the yes link to the new sections. A row and a job for a subagent name the new agent that tries a changed rule (9). The rules for stopping and for continuing name the place of the yes (20) |
| `conventions/issues.md` | Under Risk level, a link to where the yes goes, and the Risks for work that becomes High (17) |
| `conventions/vulnerability-reports.md` | The plan has the same sections. The approach of small High work and the yes go in a comment |
| `conventions/pull-requests.md` | Under Link to `spec.md`, the lines with a yes that move there when `plan.md` is deleted (19) |
| `conventions/handoffs.md`, `AGENTS.md` | A link to where the yes is recorded, or to the format |
| `docs/decisions/0001-adapt-the-two-ai-native-sdlc-articles.md` | The row that left the readiness of a plan to Step 4.2, the line on small High work, and "what proves it" |
| `GLOSSARY.md` | Proof, and the wording of Plan |
| `ROADMAP.md` | The status and the outcome of Step 4.2, its note without the settled part, and a note for Step 6.2 |
| `docs/research/documents/` | The two new files, which are already on the branch |

## Risks

A revert puts all the text back. Work that was planned under the rules in the meantime stays as it is.

1. **An agent records a yes that nobody gave,** or for a plan that changed later. The line names a person and a date, Git shows which version it belongs to, and the person sees the pull request before the merge. No tool checks this before Phase 5.
2. **The author does not see a gap in its own plan.** It is then found in the build or in the review of the finished change, which costs time but reaches nobody else.
3. **A new agent that tries a rule costs tokens and passes too easily.** The first two took about 100,000 tokens each. One try shows whether the text is clear, not whether the rule makes other work worse. The note for Step 6.2 has both tested.
4. **The two sections and the five points are guesses.** No study that we found tests them.
