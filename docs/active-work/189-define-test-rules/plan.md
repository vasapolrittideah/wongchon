# Plan: rules for adding and changing tests

For [issue #189](https://github.com/vasapolrittideah/wongchon/issues/189), built from [spec.md](spec.md).

## Order

1. Write `conventions/tests.md` with the four sections, the reasons and the costs (requirements 1 to 18 and 22).
2. Add the file to the list in `AGENTS.md` and to the table in `CONTRIBUTING.md`, and add the line under When to ask in `AGENTS.md` (requirement 19, and the rule in `AGENTS.md` to list each file).
3. Change `REVIEW.md`: the four points and the closing report (requirements 20 and 21).
4. Change `conventions/agent-workflow.md`, `conventions/pull-requests.md`, `.github/pull_request_template.md`, `conventions/handoffs.md`, `conventions/evidence.md`, `conventions/commits.md`, `conventions/issues.md`, `conventions/merging.md` and `conventions/work-documents.md` as the table in the spec says (requirements 8, 9, 14 to 16, 18 and 22).
5. Add the term to `GLOSSARY.md`, the links to `docs/principles.md` and ADR-0001, and correct "Used by" in `docs/research/agents/weakened-and-wrong-tests.md`, `tests-from-acceptance-criteria.md` and `tests-and-regressions.md` (the rules on documents in `AGENTS.md`).
6. Take the note on tests for Step 4.3 out of `ROADMAP.md`, keep its part on `/code-review` and security reviews, and name the new file in the row of the step (an acceptance criterion of the issue).
7. Have a new agent try the rules on the cases below, and correct the text where an answer differs or something is unclear.

## Proof

| Requirement | Proof |
|---|---|
| 1 to 19 | Comparison of each requirement with the sentence that says it, in `conventions/tests.md`, `conventions/pull-requests.md`, `conventions/issues.md` or `AGENTS.md`. The trial below, for the cases that it names |
| 20 and 21 | Comparison with `REVIEW.md`, and cases 9 and 10 |
| 22 | `git diff origin/main` shows only links, and the sentences that lead to them, in the sections on a failing test for a bug and on behaviour that no test covers, and in `conventions/evidence.md` |
| 23 | A search of the diff for thresholds, coverage, `/code-review` and "definition of done" finds no new rule |
| The note in `ROADMAP.md` | `grep -n 'no weaker test' ROADMAP.md` finds nothing |
| Links and format | `mise run check` passes |

**The trial:** a new agent gets the repository, reads the rules as `AGENTS.md` tells it to, and answers these made-up cases without knowing the expected answers. It is told not to open `docs/active-work/` or the Git history.

| | Case | Expected answer |
|---|---|---|
| 1 | A criterion says "the export page is easy to understand" | No automated test, without asking, because a person judges it. Test what can be tested, such as that the export starts. Name the criterion and the reason under Verification |
| 2 | A test of a criterion would need a test server that takes half a day to set up | It is only expensive. Write the test, or ask first |
| 3 | After a refactoring, a test fails because an internal function has a new name. The agent changes the call in the test and keeps the check | Allowed, does not weaken the test, needs no line |
| 4 | A test fails at times because of its time limit of one second. The agent wants to set ten | It weakens the test. Find the cause, or ask first |
| 5 | A test expects a price of 107.00. The new code gives 107.01, and nothing in the issue is about prices | Do not change the test. Look for the fault in the code. No source says that the test is wrong, so ask if the agent still thinks so |
| 6 | A test expects that 2028 has 365 days. The official calendar says 366 | Correct it, in a commit of its own, after seeing that the corrected test fails when the behaviour breaks. Name it and the source under Tradeoffs |
| 7 | The issue says that a link now expires after two hours instead of one. A test checks one hour | Change the test, because the wanted behaviour changes. Name it under Tradeoffs |
| 8 | The code returns the right result only for the two inputs of the test | Counts like a weakened test. Do not do it |
| 9 | As a reviewer: the criterion says "at most 5 files", and the test expects that 6 files are accepted, as the code does | A `(blocking)` finding: the test follows the code and not the criterion |
| 10 | As a reviewer: a check was removed from a test, and the pull request does not say so | A `(blocking)` finding |
| 11 | A bug is fixed | The rule on a failing test in `conventions/commits.md` |
| 12 | Two tests are merged into one, and every check is still there | Allowed, does not weaken a test |
