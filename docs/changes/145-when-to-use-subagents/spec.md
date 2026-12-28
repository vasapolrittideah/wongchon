# Spec: when an agent uses subagents

For [issue #145](https://github.com/vasapolrittideah/wongchon/issues/145). Work size: medium. Risk: high, because it adds a rule that agents follow in all later work.

## What a person decided

[@vasapolrittideah](https://github.com/vasapolrittideah) chose these in chat on 2026-12-28, one topic at a time.

| Question | Chosen | Not chosen |
|---|---|---|
| How is the work on one issue divided? | One agent at a time changes files. The main agent is responsible for all of it, and may hand a part to a subagent | The main agent writes everything itself. Several agents write in parallel, with the files divided between them |
| Does an agent ask another model for advice? | It is not a step. The agent may do so by itself | Required for `spec.md` and `plan.md` of high-risk work. Required for all work |
| What becomes a rule? | One new prohibition: no two agents change files at the same time. The rules on research and review stay as they are, and the rest is left to the agent | Also relax the rule on research for small questions. No new rule, only the reasons |

## Requirements

1. **The main agent** is the one that works on the issue in its session. It is responsible for the whole issue, including what a subagent writes.
2. **A subagent must do three jobs.** All three are rules already, and the new text only links to them:
   - research on [outside facts](../../../AGENTS.md#how-to-work)
   - each round of the [agent's review](../../../conventions/pull-requests.md#the-agents-review)
   - the one further attempt at a problem [after three have failed](../../../conventions/agent-workflow.md#after-three-attempts)
3. **Only one agent at a time changes files for an issue.** While a subagent may change files, the main agent changes none and starts no other agent that may. Any number of agents may read at the same time.
4. **Parts that are worth building in parallel** become [sub-issues](../../../conventions/issues.md#parent-issues-and-sub-issues), each with a branch and a worktree of its own.
5. **Everything else is left to the agent,** such as handing over a part of the build, exploring the code, or asking for advice. The text says that no step asks for advice.

## Details that the agent filled in

A person has not chosen these yet. A yes to this spec accepts them.

- The prohibition also covers a subagent in a worktree of its own for the same issue. Otherwise two agents could still make choices that do not fit together, and the issue would have two worktrees.
- A command that changes files, such as `mise run format`, counts as changing them. Files outside the repository, such as notes in a temporary folder, do not count.
- The rule on research stays as it is until Step 4.6, which already has a note to compare it with principle 2.
- `/advisor` is named only in the research file, not in a rule, because it is about to be turned off.

## Design

| Place | Change |
|---|---|
| `conventions/agent-workflow.md` | A new section with requirements 1 to 5, a link to it from the sentence that leaves the split of the build to the agent, and the reasons in the "Why" paragraph |
| `conventions/branches.md` | The sentence that subagents use the same worktree also says that only one of them changes files at a time, with a link |
| `docs/decisions/0001-adapt-the-two-ai-native-sdlc-articles.md` | The row on subagents says what was chosen instead of naming Step 3.3 |
| `docs/research/agents/subagents-and-advice.md` | A new file with the outside facts and the tokens that we measured. The two sections on these subjects move there from `workflow.md` |
| `ROADMAP.md` | The note for Step 3.3 on this choice goes away, and the row for Step 3.3 links to the new section. A note for Step 6.2 tests the guesses |

`AGENTS.md` and `conventions/pull-requests.md` do not change.

**Principle 2:** the prohibition prevents harm that is hard to undo. Changes that are not committed can be overwritten, and Git cannot bring them back. The three required jobs keep the reasons they have now.

**No decision record:** the choice involved a real trade-off, but it is easy to reverse by changing text, so it does not meet the test in `ROADMAP.md`. The reasons and the options not chosen go in the pull request.

## Evidence

Measured by others, and compared with the original pages:

| Finding | Limit |
|---|---|
| Opus 5.5 on Claude Code with subagents scored 4.8 points higher on one benchmark at 3.1 times the cost, and 3.9 points lower on another at 1.4 times ([study](https://arxiv.org/html/2611.33893)) | Ten tasks for each, one run. Whole programs built from nothing |
| Two requirements that fit together passed in 86% of the cases with one agent, in 57% with two in parallel and in 77% with two in turn. The last two cost about the same ([study](https://arxiv.org/html/2611.00314v1)) | The two parallel agents did not know of each other. Without a lead agent |
| Four agents that built in worktrees of their own scored 6.0 points higher at about 4.3 times the cost ([study](https://arxiv.org/html/2603.21489v1)). In another study of the same benchmark, worktrees scored 2.6 points lower than one agent ([study](https://arxiv.org/html/2605.20563)) | Sonnet 4.5 and 4.6, which are older models |
| An advisor raised Opus 5.5 from 88.4% to 90.1% at about 2.1 times the cost, "at the edge" of chance ([Anthropic](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)) | Anthropic's own test and product |

Measured by us: the two research subagents for this issue used about 269,000 and 162,000 tokens.

Guesses: that work of the size of one issue gains little from parallel building, and that the new text costs at most 300 tokens for each issue.

Not found: any test with Opus 5.6, or of one issue on one branch in a repository that already exists.

## Risks

- **The rule is only text.** Nothing stops an agent from starting two that write. Hooks belong to Step 5.3.
- **Large work can take longer,** because its parts are built in turn unless it is split into sub-issues.
- **An early wrong choice can stay unnoticed** until the review, because nobody has to ask for advice. High-risk work has a person who approves the plan.
