# Plan: what an agent records while it works on an issue

The requirements and the reasons are in [spec.md](spec.md).

## Order

1. **Rules.** Change `commits.md`, `agent-workflow.md`, `work-documents.md`, `pull-requests.md`, `issues.md` and `vulnerability-reports.md` in `conventions/`, then `REVIEW.md` and `AGENTS.md`.
2. **Handover test,** as described below, at this point because the work is then really unfinished. The new agent does step 3.
3. **Glossary and roadmap.** Add the two terms to `GLOSSARY.md`. Remove the three notes for Step 3.3 from `ROADMAP.md`, add one for Step 6.2, and correct the lines under "Used by" in `docs/research/` that name the notes.
4. **Research file.** Write `docs/research/agents/progress-notes-and-lasting-lessons.md`, move the part on notes there from `workflow.md`, and compare every number with its original page.
5. **Finish.** Correct the rules where the test shows a gap. Mark Step 3.3 as done only if issues #143 and #145 are closed. Go through `spec.md` point by point, delete this folder, run `mise run check` and open the pull request. Then run the agent's review and tick the acceptance criteria.

Each of the steps 1, 3 and 4 ends with a commit.

## What proves it

| Claim | Proof |
|---|---|
| A new session can continue from the notes | A new agent gets a fresh clone from GitHub and one sentence: continue issue #144. It says what it believes is done, what comes next and what it could not find out, then does step 3 in the clone without pushing. Its answer is compared with the real state, and its result with the spec |
| The rules agree with each other | Search for every mention of `wip:`, drafts, pushing and unfinished work, and read each beside the new text |
| No fact is in two places | Read the diff for a rule that another file also states, and replace it with a link |
| The facts are right | Each number in the research file is compared with its original page |
| Links and format | `mise run check` |

The test covers work with a `plan.md` and without a pull request. The other cases are not tested, and the pull request says so.

## What could go wrong

- **The new agent cannot continue.** Correct the rule and not only the note, then test once more with another new agent.
- **#143 or #145 is merged first.** Merge `main` into this branch and make the text fit. If that changes something that a person chose here, ask first.

Undoing all of this is a revert of one commit on `main`. Notes in old commits stay as they are.
