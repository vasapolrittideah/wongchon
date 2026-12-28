# Spec: when an agent stops trying and asks

For [issue #143](https://github.com/vasapolrittideah/wongchon/issues/143). Work size: medium. Risk: high, because it adds a rule that agents follow in all later work.

## What a person decided

[@vasapolrittideah](https://github.com/vasapolrittideah) chose these in chat on 2026-12-28, one topic at a time.

| Question | Chosen | Not chosen |
|---|---|---|
| What makes an agent stop? | A mix of two cases: at once when someone else has to solve the problem, and after three failed attempts without progress | Only a number of attempts. A limit on time, tokens or steps. Only a lack of progress |
| What is one attempt? | A change meant to solve the problem, after which the same check still fails. Finding the cause does not count | |
| What is progress? | The result of the check gets better | A different error is enough. Learning more about the cause is enough |
| What if the obstacle may be temporary? | Try again once, then stop | |
| What happens after three attempts? | A new agent tries once, with the changed code kept. Without progress, ask a person | Ask at once. Throw the changes away and start again. The same agent goes on in another way |
| What does the person get? | A message in four parts | Only what the problem is |
| What happens while nobody answers? | Only that problem stops. Work that does not depend on it goes on | After a set time, the agent chooses by itself if the choice can be undone |

## Requirements

### Two reasons to stop

1. **Someone else has to solve it.** There is evidence that the agent cannot remove the obstacle within what it is allowed to do, such as a missing permission, a missing secret or a service that is down. It stops at once and asks. If the obstacle may be temporary, such as a lost connection, it tries the same thing once more first, and asks if it fails again.
2. **Three attempts in a row failed without progress.** This covers every problem that the agent could solve itself.

### Counting

- **The problem** is one check that does not pass, whatever error it shows. One command is one check, however many tests it runs, and running a part of it is the same problem. A check is anything that can be repeated with a clear result, such as a test, a command or a look at a page.
- **One attempt** is one or more changes meant to solve the problem, followed by the same check. Reading code, adding a log, going back to an earlier state, or running the check again without a new change is not an attempt. Neither is the change after which the check failed for the first time.
- **Progress** means that the check gives a better result than the best one so far, starting from the one before the first attempt: it gets further, or as far with fewer failures. Everything that passed at the best result must still pass. A different error by itself is not progress, and neither is a new idea about the cause.
- After progress, the count starts again at zero.
- The count belongs to the problem. It goes on in a new session or a subagent.

### At three attempts

1. Start one new agent that has not seen the conversation, in the same worktree, with the changed code kept. Give it the goal, the check, and one line for each attempt: what was changed and what the check showed. Do not give it a theory about the cause. It may undo the earlier changes.
2. It gets one attempt. If the check passes or there is progress, the work goes on.
3. Otherwise, ask the person.

A problem gets a new agent only once. If the count reaches three again, or if no new agent can be started, ask the person at once.

### What the agent tells the person

1. **The problem:** the goal, the check and the error.
2. **What was tried:** one line for each attempt with its result. Causes that were proven are kept apart from guesses.
3. **Where the work is:** what is done and checked, and what is left.
4. **What is needed:** the options, the risk, and the recommendation last. If the person has to solve it, how the agent will know that it can go on.

### While nobody answers

- The agent makes no further attempt at that problem.
- It goes on with work that does not depend on the answer, as `AGENTS.md` already says. When there is none left, it commits the work as `wip:` and waits.
- Silence is not a yes, and neither is an answer that decides nothing.
- It does not get around the problem, such as by turning off a test or making a check weaker.

## Details that the agent filled in

A person has not chosen these yet. A yes to this spec accepts them.

- Progress is compared with the **best** result so far, not the last one. Otherwise a check that goes from five failures to three, back to five and to three again would never reach the limit.
- The new agent is used only **once for each problem**, so that it cannot put off the question again and again.
- After the person says how to go on, the count starts at zero, and the next result is the one to compare with. The new agent stays used up.
- The issue keeps the status `In progress` while the agent waits.
- A round of the agent's review is not an attempt, and this rule never adds a round. If a check fails for the first time after the fix for a finding, that is a new problem with a count of zero.
- Work with a number as its goal, such as making something faster, is not covered. It belongs to Step 4.3.

## Design

| Place | Change |
|---|---|
| `conventions/agent-workflow.md` | A new section with the rules above, one row in the table of steps, and the reasons in the "Why" paragraph |
| `AGENTS.md` | A link from the sentence that says to ask when something blocks the work. The list under When to ask stays as it is |
| `GLOSSARY.md` | The term "Attempt" |
| `docs/research/agents/when-to-stop-trying.md` | A new file with the outside facts |
| `ROADMAP.md` | The note for Step 3.3 on this choice goes away. A note for Step 6.2 tests the guesses |

**Why `conventions/agent-workflow.md`:** an agent reads it before it starts on an issue. In `AGENTS.md`, every session would pay for the text, including those that only answer a question.

**Principle 2:** the rule fixes a part of the way of working. It is an agreement that a model cannot guess: when a person wants to be asked.

**No decision record:** the choice involved a real trade-off, but it is easy to reverse by changing text, so it does not meet the test in `ROADMAP.md`. The reasons and the options not chosen go in the pull request.

## Numbers

| Number | Measured or a guess |
|---|---|
| Three attempts | A guess. Studies of small tasks with cheap models found that three to four repairs bring most of the gain, and superpowers also uses three, without a measurement that we found |
| One more try for a temporary obstacle | A guess |
| One attempt by a new agent | A guess. Two studies favour a new conversation with the changed code kept, but neither tested this case |

## Risks

- **The rule is only text.** In one study, agents rarely handed a step to a person as the rules asked. Hooks that enforce it belong to Step 5.3.
- **It can ask too early** for a bug with a single test, because the result stays "failed" until it passes.
- **It can stop too easily.** In one study, a way to hand over a problem made one model give up on faults that would have gone away. The second try is there for this.
- **It costs tokens.** About 400 words are read once for each issue, and the new agent reads the code again. Both are guesses until they are measured.
- **Two other issues are being worked on at the same time.** Issue #144 decides what is written down before a session ends, which includes where the count is kept. Issue #145 decides when an agent uses subagents, and this rule uses one. The pull request that is merged last makes them fit.
