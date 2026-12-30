# What helps in a plan

Whether a written plan improves the work of a coding agent, whether checking the plan before the build helps and who should check it, what gets lost when an agent goes on from a text without the conversation, and how a change to rules or documents can be tested, with what we saw when we tried it.

## What the sources say

**Whether a plan helps**

- In 21,120 runs of SWE-agent with four models, a standard plan improved the results. A poor plan did more harm than no plan, and extra phases early in the plan could make the results worse. Repeating the plan every five steps helped. This plan is the same general list for every task: find the place, reproduce, fix, validate.
- In another study, a list of tasks that the agent keeps up to date raised the success of the weakest model on SWE-bench by 11.6 percentage points. Two stronger models lost 2.0 and 0.4 points and cost about 30% and 32% less.
- In a pilot with 50 tasks, Claude Code with Claude Opus 4.6 solved 35 without a plan and 35 in plan mode. The author ran it to test a plugin of their own, Planman.

**Wrong or missing content**

- In 84 runs, two agents used the documents of a made-up API. When a value was documented the wrong way round, all 12 runs gave a wrong result and reported success. A missing step cost Claude Code twice to nearly ten times as much. A dead link cost almost nothing.
- In a test by Microsoft with about 140 runs, agents often noticed that two pages contradicted each other and still followed the wrong one first. Claude Sonnet 5.5 used the outdated address in 10 of 15 runs of one case.

**Checking a plan before the build**

- Planman adds a step in which the agent criticises its own plan. In the pilot it solved 37 of 50 tasks for $1.23 each, against 35 for $0.70 in plan mode. The full test compared Planman with Claude Code without a plan, not with plan mode. On the 422 tasks where both gave a result, the gain was 3.3 percentage points, with a 95% interval from −0.24 to 6.40. It is the effect of the plan and the check together.
- With Claude Sonnet 4.5, a reviewer and a critic raised the share of solved tasks from 71.6% to 75.2% for about 4.5 times the tokens. We found no separate result for the plan.
- One author first found that a review in a new session finds planted errors better than one in the same session (F1 of 28.6% against 24.6%). The second version of that paper and a later one by the same author left out a doubtful run. The difference was then 28.6% against 27.1% and not significant (p = 0.26).
- In a study with 248 people and everyday tasks, plans that looked plausible led people to trust an agent that was wrong. The agent used GPT-3.5.

**Going on without the conversation**

- In 360 tasks, 16.8% of single handoffs between agents changed the status of a statement, such as a requirement that became a suggestion. Agents reversed 32.7% of the decisions that they had made with the full record.
- In an experiment with short notes in game worlds, other instructions to the writer did not help. Letting the writer read the original record again won back 44% to 83% of the loss for the two strongest models.
- Claude Code's documentation says to test a skill in a fresh session, because context that is left over from writing it hides gaps in the text. It gives no numbers.

**Testing a change to rules or documents**

- Claude Code's documentation suggests a few realistic prompts, each run in a fresh session with and without the skill. The guide to writing skills suggests three scenarios and a first run without the skill.
- In nearly 6,000 runs, some tasks that agents solved without a skill failed with it. The authors advise counting these, and not only the average.

## What we observed

On 2026-12-29 five new agents, one after the other, applied the rules for `plan.md` in [conventions/work-documents.md](../../../conventions/work-documents.md#planmd) to 11, 5, 3, 2 and 3 made-up cases while the rules were being written. Each saw the rules but not the expected answers, and the text was corrected after the first two.

- All 24 answers matched the expected ones.
- The first two agents still found real gaps. One example: a plan could never count as ready while its spec had an open question for the person.
- The first try took about 105,000 tokens and 59 seconds, the second about 94,000 tokens and 44 seconds, the third about 71,000 tokens and 9 seconds, and the fourth about 71,000 tokens and 12 seconds.
- The author of the rules also wrote the cases and compared the answers, so this shows that the text can be understood, not that the rules are good.

## Limits of the evidence

- No study that we found tests the parts of a plan for one task, such as a list of files, its length or how detailed it is.
- None tests whether "someone who never saw the conversation could follow it" is a useful check.
- None compares a check by the author, a checklist, a new agent and a person on the same plans.
- None measures a comparison with criteria, or a search for text that no longer fits, as proof for a change to documents.
- The two studies on whether a plan helps test a general list and a live list of tasks, not a file that a person approves.
- Most of these papers are preprints. The tests of the documents of an API come from companies, and that of the plugin from its author.

## Sources

Read on 2026-12-29 by a research subagent. The author agent checked every number above against the text of the source.

- A plan: [plan compliance](https://arxiv.org/abs/2604.12147v3), version 3, [parts of an agent's setup](https://arxiv.org/abs/2609.20804) and [Planman](https://rusdyn.github.io/planman)
- Wrong content: [GitBook's experiment](https://www.gitbook.com/research/docs-defect-experiment) and [Microsoft's test](https://developer.microsoft.com/blog/do-inconsistent-docs-hurt-ai-coding-agents/)
- Checking: [a reviewer and a critic](https://arxiv.org/abs/2608.18167), review in a new session, in its [first](https://arxiv.org/abs/2603.12123v1) and [second version](https://arxiv.org/abs/2603.12123v2), [the later paper](https://arxiv.org/abs/2610.01471) and [people and plans](https://arxiv.org/abs/2502.01390)
- Without the conversation: [handoffs between agents](https://arxiv.org/abs/2612.40097) and [short notes](https://arxiv.org/abs/2611.18642)
- Testing rules: [Claude Code: skills](https://code.claude.com/docs/en/skills), [how to write skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) and [skills that make results worse](https://arxiv.org/abs/2607.22520)

The parts of published formats are in [documents/plan-formats.md](plan-formats.md). What helps in a spec, and how people review plans, is in [documents/what-helps-in-a-spec.md](what-helps-in-a-spec.md). Notes for the next session are in [agents/progress-notes-and-lasting-lessons.md](../agents/progress-notes-and-lasting-lessons.md).

## Used by

- [conventions/work-documents.md](../../../conventions/work-documents.md#planmd): what `plan.md` contains and when it is ready
- The reason why small work needs no trial by a new agent in [conventions/evidence.md](../../../conventions/evidence.md)
- The note on plans for Step 6.2 in [ROADMAP.md](../../../ROADMAP.md)
