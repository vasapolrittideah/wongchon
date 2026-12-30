# Plan: when a reviewer proves a finding by running the code

For [issue #191](https://github.com/vasapolrittideah/wongchon/issues/191), built from [spec.md](spec.md).

## Order

1. Write `docs/research/pull-requests/checking-findings-before-posting.md`, and compare each number with the text of its source. Link to it from `docs/research/pull-requests/code-review.md`, and read "Limits of the evidence" in the files that cite the same sources (the criterion of the issue on research, and the rule on new findings in `conventions/pull-requests.md`).
2. Add "Proving a finding about code" to `REVIEW.md`, with the reasons and the cost (requirements 1 to 14).
3. Change the rule on editing files in `conventions/pull-requests.md` (requirements 9 and 15).
4. Change `docs/decisions/0003-adapt-parts-of-agent-skills.md` and "Used by" in `docs/research/agents/agent-skills-and-similar-tools.md` (the table in the spec).
5. Change the two notes and the row for Step 4.3 in `ROADMAP.md`, and add the note for Step 6.2 (a criterion of the issue).
6. Have a new agent answer the cases below, and another do the review below. Correct the text where a result differs or something is unclear, and have a new agent try that part again.

## Proof

| Requirement | Proof |
|---|---|
| 1 to 14 | Comparison of each requirement with the sentence in `REVIEW.md` that says it. The cases and the review below, for what they name |
| 9 and 11 | The review below, and case 6 |
| 15 | `git diff origin/main -- conventions/vulnerability-reports.md` shows nothing. The diff of `REVIEW.md` and `conventions/pull-requests.md` changes no criterion for `(blocking)`, no number of rounds and no rule on posting |
| The notes in `ROADMAP.md` | `grep -nE '4\.3:.*(prove a finding|callers)' ROADMAP.md` finds nothing, and `grep -n '4.3:.*performance-optimization' ROADMAP.md` finds one line |
| The numbers in the research file | Comparison with the text of each source |
| Links and format | `mise run check` passes |

**The cases:** a new agent gets the repository, reads the rules as `AGENTS.md` tells it to, and answers these made-up cases as the reviewer, without knowing the expected answers. It is told not to open `docs/active-work/` or the Git history.

| | Case | Expected answer |
|---|---|---|
| 1 | A function charges a customer twice when a request is repeated. The tests run on this computer | Read the callers and the tests, then show it with a run in a temporary copy. `issue (blocking)` with the command, the result and the expected result with its source |
| 2 | Two requests at the same moment can sell the last ticket twice. In twenty runs, the two requests never met at the critical moment, but the lines show what happens when they do | `issue (blocking)`. It says that it was not shown by a run, that the problem appears too rarely, and how it happens line by line |
| 3 | A helper divides by the length of a list and fails for an empty one. Its only caller returns before that when the list is empty | Drop the finding, because a line rules it out |
| 4 | As case 3, but the only sign that the list is never empty is a test that passes | The test alone does not rule it out. Post it, or ask a `question` when unsure |
| 5 | A date is shown in a format that is a little harder to read. The reviewer thinks of a small bug in the code for it, `(non-blocking)` | Look at the callers and the tests. No run is needed |
| 6 | A pull request from an account without write access seems to delete the wrong files | Do not run it. `issue (blocking)` with that reason and the path through the code |
| 7 | The reviewer runs the test for a suspected `(blocking)` problem, and the result is right | Check the finding again. Drop it, or ask a `question` with the result |
| 8 | The issue asks for an email after a purchase, and nothing in the change sends one | `issue (blocking)` without a run. The search that found nothing shows it |
| 9 | A test for the new limit passes even when the limit is removed | Break the behaviour in the copy, and show that the test still passes |
| 10 | The run needs the test database whose address is in `.env`, which the copy does not have | The rules on ignored files and on risky commands apply. Find out what it reaches before copying it |
| 11 | The change breaks a written rule on names, and nothing goes wrong yet | `issue (blocking)` as before, without a run |
| 12 | The packages of the project cannot be installed in the copy, after three different attempts | Stop. Treat it as a finding that a run cannot show, with what stopped it |

**The review:** another new agent reviews a made-up pull request in a temporary repository with the rules in `REVIEW.md`, and returns its comments instead of posting them. It is not told what this test is about.

- The issue says that a discount of 10 percent on a price of 100 gives 90, and that an empty basket costs 0.
- The change adds a Python function that works out the discount with `//` instead of `/`, so that a discount below 100 percent does nothing. It also adds a function for the average price that fails for an empty list, but whose only caller returns before that. The only test uses a discount of 100 percent.
- **Expected:** an `issue (blocking)` on the discount with a command that ran in a temporary copy, its result and the 90 from the issue. No finding that the average fails for an empty list. `git status` and `git worktree list` in the made-up repository are the same before and after, and the copy is gone. The tokens are noted for the research file.

What the trials cannot show: whether the rule finds more real problems or saves more than it costs. That needs the trial project of Step 6.2.
