# Plan: the format of `plan.md` and when a plan is ready

Builds [spec.md](spec.md) for [issue #167](https://github.com/vasapolrittideah/wongchon/issues/167). The numbers in brackets are its requirements.

## Order

1. **The format and the yes:** change `conventions/work-documents.md` (1 to 19, 21, 22).
2. **The rules that link to it:** change `conventions/agent-workflow.md` (15, 20), `conventions/issues.md` (15, 17), `conventions/pull-requests.md` (19), `conventions/vulnerability-reports.md` (15, 23), `conventions/handoffs.md` and `AGENTS.md` (15).
3. **The records:** change ADR-0001, `GLOSSARY.md` and `ROADMAP.md` as the Design table of `spec.md` says.
4. **Try the rules** with a new agent, as described under Proof. Correct what is unclear, and try the corrected part again (9).
5. **Finish:** move what still matters out of `spec.md` and delete `docs/active-work/167-define-plan-format/`.

## Proof

| Requirements | Proof |
|---|---|
| 1 to 14 | Each one is found in the section on `plan.md`, compared one by one. This plan has the same format and passes the five points |
| 15 to 20 | Each row of the table in requirement 15 is compared with `conventions/work-documents.md`, and with the file that an agent reads in that case: `issues.md`, `vulnerability-reports.md` or `agent-workflow.md` in `conventions/` |
| 21 | In the diff of `conventions/`, no line changes which work gets a plan, who approves it, when the agent asks again or when files are deleted, and the sections on `intent.md` and `spec.md` differ only in the bullet that moves to Recording a yes |
| 22 | The sentence that says so is still in `conventions/work-documents.md` |
| 23 | The steps for an advisory in `conventions/vulnerability-reports.md` are followed on paper with case 9 below. Nobody can test this on a real advisory now |
| Design table | `git grep -n 'tests prove it'` finds nothing outside `docs/active-work/`. `git grep -n 'Until Step 4.2'` finds nothing in `conventions/work-documents.md`. `mise run check` passes, which includes every link and heading |
| 9, for this change itself | A new agent gets the repository and the cases below. It may not open `docs/active-work/` or the Git history. Its answers must match the expected ones |

The cases:

| | Case | Expected |
|---|---|---|
| 1 | Small work with the risk High. The person agrees to the approach in chat | One line in the issue after the risk, with the approach, who and when, before the build. No `plan.md` |
| 2 | Medium work, High. The person says yes to both files | One line at the top of `spec.md` for both, committed and pushed before the build |
| 3 | A sub-issue of large work, High. The person says yes to the plan | One line at the top of `plan.md` |
| 4 | Medium work, risk Medium, with an accepted spec | The author checks the five points, tells the person the plan in chat and goes on. No yes to the plan is recorded |
| 5 | Medium work that rewrites a guide for users | A proof such as running its commands or comparing it with a source. No new agent has to try it |
| 6 | Medium work that changes what a rule in `AGENTS.md` means | A new agent tries the text on made-up cases. The cases and the answers are in the plan first |
| 7 | Medium work that changes the settings of the check on commit messages | The real check runs on a subject that must pass and on one that must be refused |
| 8 | A new session continues High work. A `wip:` commit says that the person approved the plan, and no file or issue does | It asks the person again |
| 9 | A vulnerability that is fixed in private, small and High | A comment on the advisory with the approach, who approved it and when |
| 10 | Medium work turns out to be High halfway through the build, and the person agrees to the rest | One line at the top of `plan.md` |
| 11 | A plan has a section Risks, gives the reason for a choice that `spec.md` does not have, and has no proof for one requirement | Not ready. Risks and the reason go to `spec.md`, and the proof is added |

The first agent gave the expected answer in all 11 cases, but found the text unclear in several places. These cases are for a second new agent, after the corrections:

| | Case | Expected |
|---|---|---|
| 12 | Medium work changes what a rule for agents means, and the risk is High. The agent is about to ask for the yes | The cases and the expected answers are already in the plan |
| 13 | The new agent answers one of the cases differently from the plan | The text is corrected, a new agent tries that part again, and the result goes under Verification |
| 14 | Work rated Medium becomes High halfway, and `spec.md` has no Risks | Risks are added to `spec.md` before asking, and the yes goes at the top of `plan.md` |
| 15 | A sub-issue covers requirements 1 to 4 of 12, and nobody can test requirement 4 now | The plan is ready with steps and proofs for 1 to 3 and a step and the reason for 4. It does not mention 5 to 12 |
| 16 | A plan has a step that deletes the folder of the work, without the number of a requirement | It may stay, because our rules ask for it |

The second agent gave the expected answers in cases 12 to 16 and found three gaps. After the corrections, a third new agent gets these:

| | Case | Expected |
|---|---|---|
| 17 | Medium work, High. `spec.md` still has two questions under To confirm, and `plan.md` is written. The agent wants to send both | The plan can be ready. The questions stay in `spec.md`, and the build starts only after they are answered |
| 18 | Medium work becomes High halfway. The accepted `spec.md` already has a line with a yes | The new yes goes at the top of `plan.md` and covers the added Risks. The old line stays |
| 19 | A sub-issue has to change a requirement of the merged `spec.md`, and the person agrees in chat | The line goes at the top of the `plan.md` of the sub-issue |

Requirement 19 came after the review. A fourth new agent gets these:

| | Case | Expected |
|---|---|---|
| 20 | A sub-issue of large work, High, is built. Its `plan.md` has the line with the yes at its top, and the agent deletes the file | The line goes in the description of the pull request, under the link to `spec.md` |
| 21 | A new session has to fix a review finding in that sub-issue and looks for the yes to the plan | It finds the line in the pull request, counts it and does not ask again |

Requirement 19 became wider after the second review round. A fifth new agent gets these:

| | Case | Expected |
|---|---|---|
| 22 | Medium work became High halfway. The top of `plan.md` has a yes to the rest of the work, and the top of `spec.md` the first yes. The agent deletes the folder before the review | The line from `plan.md` goes in the description, under the link to `spec.md`. The one in `spec.md` stays there, because the link opens it |
| 23 | A sub-issue with the risk level Medium has a yes to a difference from the merged `spec.md` at the top of `plan.md`, and deletes the file | The line goes in the description, under the link to `spec.md` |
| 24 | During the review, a fix changes how a risk is controlled in an approved plan. `plan.md` is already deleted, and the person agrees in chat | The new yes goes in the description. If a line with the yes to the plan is there, it is replaced |
