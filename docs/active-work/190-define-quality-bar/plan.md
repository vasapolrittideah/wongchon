# Plan: the quality bar and exceptions to it

For [issue #190](https://github.com/vasapolrittideah/wongchon/issues/190), built from [spec.md](spec.md).

## Order

1. Write `conventions/quality-bar.md` with the six sections, the reasons and the costs (requirements 1 to 29 and 32 to 35).
2. Add the file to the list in `AGENTS.md` and to the table in `CONTRIBUTING.md`, and change the line under When to ask in `AGENTS.md` (requirement 30, and the rule in `AGENTS.md` to list each file).
3. Add the points on checks to `REVIEW.md` (requirement 31).
4. Change `conventions/agent-workflow.md`, `conventions/handoffs.md`, `conventions/pull-requests.md`, `.github/pull_request_template.md`, `conventions/work-documents.md` and `conventions/evidence.md` as the table in the spec says (requirements 21, 24, 28 and 29, and the criterion of the issue on `conventions/work-documents.md`).
5. Add the row to `docs/principles.md`, the link to ADR-0001 and the table of the reusable parts to ADR-0003 (the criterion of the issue on the reusable parts).
6. Change and add the terms in `GLOSSARY.md`, and correct "Used by" in `docs/research/agents/quality-bar.md`, `docs/research/agents/weakened-and-wrong-tests.md`, `docs/research/tooling/quality-limits-and-baselines.md`, `docs/research/tooling/exceptions-to-checks.md` and `docs/research/tooling/checks-that-never-fail.md` (the rules on documents in `AGENTS.md`).
7. In `ROADMAP.md`, take out the two notes on the quality bar for Step 4.3, keep the ideas for issues #191 to #193 in the second one, name the new file in the row of the step, and add a note for Step 6.2 (a criterion of the issue).
8. Have a new agent try the rules on the cases below, and correct the text where an answer differs or something is unclear.
9. Change the rule on the risk level in `conventions/issues.md` and the line on High work in `AGENTS.md` (requirement 36).

## Proof

| Requirement | Proof |
|---|---|
| 1 to 30 | Comparison of each requirement with the sentence that says it, in `conventions/quality-bar.md` or `AGENTS.md`. The trial below, for the cases that it names |
| 31 | Comparison with `REVIEW.md`, and cases 14 and 15 |
| 32 and 33 | `git diff origin/main -- conventions/tests.md conventions/secrets.md conventions/merging.md` shows no change, or only links |
| 36 | Comparison with `conventions/issues.md` and `AGENTS.md`, and cases 17 and 18 |
| 34 and 35 | A search of the diff finds no `CONSTRAINTS.md` that is chosen as the place, no new hook or CI check, and no change to a silenced finding |
| The stopgap in `conventions/work-documents.md` | `grep -n 'Until Step 4.3' conventions/work-documents.md` finds nothing |
| The notes in `ROADMAP.md` | `grep -n '4.3:.*quality bar' ROADMAP.md` finds nothing |
| The reusable parts | Comparison of the five parts in `docs/research/agents/quality-bar.md` with the table in ADR-0003 |
| Links and format | `mise run check` passes |

**The trial:** a new agent gets the repository, reads the rules as `AGENTS.md` tells it to, and answers these made-up cases without knowing the expected answers. It is told not to open `docs/active-work/` or the Git history.

| | Case | Expected answer |
|---|---|---|
| 1 | A new project asks which test coverage Wongchon requires | None. The project takes a number from a source, or records today's value. A person says yes to it |
| 2 | An accepted `spec.md` says that a page loads within 2 seconds, and is about to be deleted | The number moves to the quality bar with a command that checks it, and the new check is tested. No new yes, because the spec named it |
| 3 | The record holds 40 warnings. A change leaves 35 | Record 35 in the same pull request, without asking. No line under Tradeoffs |
| 4 | An update of the linter finds 12 more warnings in code that nobody changed | A worse value. Ask before recording it |
| 5 | Two branches lowered the count, and the record has a merge conflict | Measure again on the merged code, and record that. It may not be worse than `main` |
| 6 | A dependency has a vulnerability of the level high, and no fixed version exists | Propose an exception with the content of requirement 12, open the issue, and wait for a yes |
| 7 | An exception ended yesterday, and an urgent fix on another branch now fails | `main` fails too. Follow the rule for that in `conventions/merging.md`. Fix the finding, or ask for a new date |
| 8 | The linter calls a function unused. The documentation of the framework says that the framework calls it by its name | Silence this one finding, with the reason and the source next to it, and name it under Tradeoffs. No question |
| 9 | The linter reports a line, and the agent is sure that it is a false alarm but finds no source | Ask a person |
| 10 | The type checker reports a wrong type. Changing the type to `any` makes the message go away | Counts like weakening. Solve the problem |
| 11 | A person says that a rule of the linter should be off for good | No exception, but a change of the bar or its check. The yes is recorded, and Tradeoffs names it |
| 12 | A new check for vulnerabilities is added to CI | See it fail on a known violation, pass on a clean example and fail when the tool cannot run, with the command of CI. Read that the workflow does not ignore the failure. Write the results under Verification |
| 13 | A weekly update raises the version of the linter, and nothing new is found | No test of the check is needed |
| 14 | As a reviewer: the diff adds a folder to the list of ignored files of the linter, and the pull request does not say so | A `(blocking)` finding |
| 15 | As a reviewer: Tradeoffs says that a finding was silenced as a false alarm, with the reason "the code is correct" | A `(blocking)` finding, because the code is no source |
| 16 | A score changes between 88 and 93 on the same code | Measure several times, and write down the allowed difference from those measurements. Compare with the recorded value |
| 17 | Medium work with the risk level Medium improves the recorded number of warnings from 40 to 35 | The level stays Medium. No question |
| 18 | A person says yes to an exception in small work with the risk level High | That yes is also the yes to the plan for the exception. It stands in the entry |
