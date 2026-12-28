# Plan: when an agent stops trying and asks

The requirements and the reasons are in [spec.md](spec.md).

## Order

1. **Research file.** Write `docs/research/agents/when-to-stop-trying.md`. Compare every claim with the text of its original page, and leave out what cannot be confirmed. Link to it from `workflow.md` and `when-to-ask.md` in the same folder where they touch the subject, without repeating it.
2. **The rule.** Add the section, the row in the table and the reasons to `conventions/agent-workflow.md`.
3. **Links to the rule.** Change the one sentence in `AGENTS.md`, and add "Attempt" to `GLOSSARY.md`.
4. **Test the wording,** as described below. Correct what the test shows to be unclear, and repeat the test on what changed.
5. **Roadmap.** Remove the note for Step 3.3 and add the one for Step 6.2. Mark Step 3.3 as done only if #144 and #145 are closed by then.
6. **Finish.** Go through `spec.md` point by point, delete this folder, run `mise run check`, and open the pull request. Then run the agent's review and tick the acceptance criteria.

Each of the steps 1 to 5 ends with a commit.

## What proves it

| Claim | Proof |
|---|---|
| Two agents apply the rule alike | Two new agents get only the rule and the same twelve invented situations, without seeing each other's answers. For each one they say: go on, start a new agent, or ask, and what the count is. Their answers are compared with each other and with the intended ones |
| It fits the rules that exist | Search for every mention of rounds, attempts, blocked work and `wip:`, and read each beside the new text |
| The facts are right | Each number in the research file is compared with its original page |
| Links and format | `mise run check` |

The twelve situations include: a result that goes back and forth, a new error with the same number of failures, several changes before one check, a rerun without a change, a lost connection, a missing permission, a second time at three attempts, a failed fix during the review, and a person who does not answer.

## What could go wrong

- **The two agents disagree.** Change the wording, not the situations.
- **#144 or #145 is merged first.** Merge `main` into this branch and make the text fit. If that changes something that a person chose here, ask first.

Undoing all of this is a revert of one commit on `main`. Work that an agent did under the rule stays as it is.
