# When agents stop trying

When an agent that cannot solve a problem should give up trying, how tools count attempts and progress, whether a new agent helps, and what a stuck agent should tell a person. Which actions need a yes first, and how questions are asked, is in [agents/when-to-ask.md](when-to-ask.md).

## What the sources say

**More attempts bring less and less**

- In a study of repair loops with three low-cost models, the first three to four repairs brought most of the gain. After five to seven, it was close to zero.
- In another, with seven models and short Python problems, two repairs brought 76% to 95% of the gain. Wrong results were repaired about 45% of the time in one of its two sets of problems, HumanEval, and about 63% in the other, MBPP.

**A long run is not a sign of failure by itself**

- In 9,374 runs by 19 agents, the agents that solved a task took 10% more steps on average than those that failed the same task.
- In 147,002 runs, the first 20,000 tokens of an attempt did not show whether it would do better than another attempt at the same task.
- In a third study, tasks of 12 hours showed long periods without improvement and then sudden jumps.
- A limit on turns that three of every four normal runs would stay within cut the cost by 24% to 68%, with little effect on the share of solved tasks. A limit that only one in four would stay within lowered that share clearly.

**Agents go on after they could know that they are blocked**

- One study put obstacles in 19,371 runs with eight models. On the obstacles that only outside help could remove, the agents had enough evidence after 7.5 steps on average. They then made 38.9 more tool calls, and 34.0% used up their whole budget of 80 steps.
- Every unsafe request that the study found came after that point.
- With a tool for handing the problem to a person, 6.7% used up the budget, and runs with an unsafe request fell from 3.89% to 0.68%.
- The tool also made one model give up on faults that would have gone away. Its success on those fell from 70.1% to 63.7%.
- Anthropic says that Claude Fable 5.2 sometimes stops too early, at ordinary obstacles such as a timeout. It suggests a text that tells the model to diagnose them first, and to wait and try again. With a version of it, about half as many sessions ended with work that could have gone on, and the output tokens rose by about 30%.

**How tools count**

These numbers are defaults and conventions. We found no measurement behind them.

| Tool | Number | What it counts |
|---|---|---|
| superpowers, debugging | 3 | Fixes that did not work. After the third, the agent stops, questions the design and talks to the person. A new problem in another place after each fix is a sign of a wrong design |
| superpowers, fixes after a review | 5 | Rounds of one fix and one new review. A new agent on a stronger model does the last two |
| agent-skills, `/build auto` | None | Stops when a test cannot be made to pass, or the build breaks "without an obvious fix" |
| pstack, autonomous run | None | "A plateau is not a stop". The agent changes its approach and reports only a real dead end |
| pstack, Hillclimb | None | Progress is a number that gets better by more than chance while the tests pass |
| Gemini CLI | 5 | Identical tool calls. A model also looks for loops, and counts changing other code or getting another error as progress |
| OpenHands | 4, 3, 3 and 6 | The same action with the same result, the same action with an error, messages in a row, and two actions that alternate |
| Claude Code, best practices | 2 | Corrections by the person that did not work. Then `/clear` and a better prompt |

- Newer models do not always loop less. At one company, 2.18% of the runs with Sonnet 4.5 and 3.59% with Opus 4.5 had a loop.

**Whether a new start helps**

The studies do not agree on what the next agent should get.

- In one study, a run that looked likely to fail was replaced by a new one. With the earlier edits passed on, Qwen3.6-27B solved 71.8% of the tasks instead of 66.6%, and used about 44% more tokens. Without them, it reached 66.8%.
- Another handed the work of Haiku 4.5 to Opus 4.7. With the whole conversation, this brought 47% of the advantage that Opus has when it works alone. With only the changed code, it brought 64%. From GPT-5.6 Luna to Sol, the figures were 36% and 84%. Starting again without either was best: it brings the whole advantage, because the stronger model then works alone. For Claude, it cost $0.90 for each task, against $1.61 with the conversation and $0.81 with only the changed code. The authors did not run this restart. They calculated it from other runs.
- In long runs on three hard tasks, a new session on the same code was faster at first than one that was resumed. Later the two usually ended close to each other.
- With the same model, going on tends to beat throwing everything away. It beat two ways of starting again in 216 of 224 settings of one study. In the study with tasks of 12 hours, Opus 4.8 scored 43.0 with its experience and 36.1 with independent restarts.

**What a person or the next agent needs**

- In the study with obstacles, a model rated 3,149 messages from blocked agents. Nearly all named the obstacle, the help that was needed and the condition for going on. In 35.7%, the agent's own progress was incomplete: what was done, what was left and what had been checked.
- In 2,172 cases in which one agent took over from another, the full log cut the median number of its actions by 57% to 59%, and notes by 20% to 46%, compared with the repository alone. The full log raised the share of solved tasks with all three models, by 6.1 to 14.9 percentage points. The gain from notes was significant with only one of them.
- superpowers has a stuck agent say what it is stuck on, what it has tried and what help it needs.
- One team at Google declares an incident when a problem is still unsolved after an hour of concentrated work.

**While nobody answers**

- Claude Code waits for an answer to a question by default. A setting lets it go on by its own judgment after 60 seconds, 5 minutes or 10 minutes.
- pstack goes on with everything that can be undone, and asks only about the rest.

## Limits of the evidence

- We found no study that compares a number of attempts, a limit on time or cost, and a lack of progress with each other. We also found none that tests a written rule such as "stop after three attempts".
- We found no study of repeated fixes for one bug with Opus 5.6, Sonnet 5.6 or Fable 5.2, and none about people who work alone.
- We found no measured definition of progress in fixing a bug.
- The two studies of repairs used small tasks and mostly cheap or older models. The authors of the first say that the result may not hold for larger and newer ones.
- The obstacles in the study of blocked agents were faults that the researchers put into the environment, not hard bugs. A model rated the messages, not people.
- The studies of a new start did not start it after a number of failed attempts. In the first, a small model decided when. The second used one benchmark, and changed to a stronger model at the same time.
- The studies are on arXiv. The one on limits on turns names a conference, ICSE '26, on its page. We did not confirm that any of the others was peer reviewed.
- Anthropic tested its own product. The advice of superpowers, agent-skills, pstack and the team at Google is experience.

## Sources

Read on 2026-12-28. A research subagent found the pages, and the agent that wrote this file checked each claim against the text of the original pages.

- Studies of attempts and length: [repair loops](https://arxiv.org/html/2607.05197), [short Python problems](https://arxiv.org/html/2604.10508), [19 agents](https://arxiv.org/html/2604.02547), [stopping early](https://arxiv.org/html/2610.35971), [tasks of 12 hours](https://arxiv.org/html/2607.05155) and [limits on turns](https://arxiv.org/html/2510.16786)
- Studies of blocked agents and loops: [obstacles](https://arxiv.org/html/2610.31895) and [loops at one company](https://arxiv.org/html/2602.17037)
- Studies of a new start: [passing on the edits](https://arxiv.org/html/2608.03222), [handing over to a stronger model](https://arxiv.org/html/2608.24358), [parallel subagents, with new sessions](https://arxiv.org/html/2611.33893) and [taking over from another agent](https://arxiv.org/html/2606.02875)
- superpowers: [debugging](https://github.com/obra/superpowers/blob/main/skills/systematic-debugging/SKILL.md), [fixes after a review](https://github.com/obra/superpowers/blob/main/skills/subagent-driven-development/references/fix-loop.md) and [the instructions for a subagent](https://github.com/obra/superpowers/blob/main/skills/subagent-driven-development/implementer-prompt.md)
- agent-skills: [`/build`](https://github.com/addyosmani/agent-skills/blob/main/.claude/commands/build.md)
- pstack: [autonomous run](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/autonomous-run.md), [Hillclimb](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/hillclimb.md) and [never block on the human](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-never-block-on-the-human/SKILL.md)
- Other tools: [Gemini CLI](https://github.com/google-gemini/gemini-cli/blob/main/packages/core/src/services/loopDetectionService.ts) and [OpenHands](https://github.com/OpenHands/software-agent-sdk/blob/main/openhands-sdk/openhands/sdk/conversation/types.py)
- Anthropic: [the guide for Claude Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2), and for Claude Code the [best practices](https://code.claude.com/docs/en/best-practices) and the [tools](https://code.claude.com/docs/en/tools-reference)
- Google: [managing incidents](https://sre.google/sre-book/managing-incidents/)

## Used by

- [When a problem does not give way](../../../conventions/agent-workflow.md#when-a-problem-does-not-give-way) in `conventions/agent-workflow.md`
- A note for step 6.2 in [ROADMAP.md](../../../ROADMAP.md)
