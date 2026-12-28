# Plan: when an agent uses subagents

The requirements and the reasons are in [spec.md](spec.md).

## Order

1. **Research file.** Write `docs/research/agents/subagents-and-advice.md` and move the two sections from `workflow.md` into it. Compare every claim with the text of its original page, and leave out what cannot be confirmed.
2. **The rule.** Add the section, the link and the reasons to `conventions/agent-workflow.md`, and change the sentence in `conventions/branches.md`.
3. **Test the wording,** as described below. Correct what the test shows to be unclear, and repeat it for what changed.
4. **ADR-0001 and the roadmap.** Change the row in ADR-0001. Remove the note for Step 3.3, link to the new section and add the note for Step 6.2. Mark Step 3.3 as done, and Step 3.4 as the current step, only if #144 is closed by then.
5. **Finish.** Go through `spec.md` point by point, delete this folder, run `mise run check`, and open the pull request. Then run the agent's review and tick the acceptance criteria.

Each of the steps 1 to 4 ends with a commit.

## What proves it

| Claim | Proof |
|---|---|
| Two agents apply the rule alike | Two new agents get only the rule and the same ten invented situations. For each one they say: required, allowed or forbidden. Their answers are compared with each other and with the intended ones |
| It fits the rules that exist | Search for every mention of subagents, new agents and worktrees, and read each beside the new text |
| The facts are right | Each number in the research file is compared with its original page |
| Links and format | `mise run check` |

The ten situations include: two subagents that read, a subagent that writes while the main agent runs the formatter, a subagent in a worktree of its own, two subagents with different files, a part of the build handed over, a review during a fix, and a question to another model about the plan.

## What could go wrong

- **The two agents disagree.** Change the wording, not the situations.
- **#144 is merged first.** It changes the same files, so merge `main` into this branch and make the text fit. If that changes something that a person chose here, ask first.

Undoing all of this is a revert of one commit on `main`.
