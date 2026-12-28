# Spec: keep the decision brief in line with the last commit

For [issue #152](https://github.com/vasapolrittideah/wongchon/issues/152). Work size: medium. Risk: high, because it changes rules that agents follow before every merge.

## What a person decided

[@vasapolrittideah](https://github.com/vasapolrittideah) chose this in chat on 2026-12-28, one topic at a time.

| Question | Chosen | Not chosen |
|---|---|---|
| Who makes sure that the brief fits the last commit when a finding is fixed after the brief was written? | It depends on the risk, as described below | Another agent checks every fix. The author agent marks every fix by itself |

**By risk:** another agent checks the fix and updates the brief if the risk level is High, or if the finding blocked the merge. For any other fix, the author agent marks it in the brief as fixed, but not checked by another agent.

Still open: when does the checking end?

## What we observed

Counted on 2026-12-28 in this repository. The tokens are the totals that Claude Code reported for each reviewing subagent.

| Round | Reviews counted | Median tokens | Lowest and highest |
|---|---|---|---|
| First, the whole change | 63 | About 140,000 | 86,000 to 226,000 |
| Second, only what changed | 46 | About 106,000 | 77,000 to 155,000 |
| Third, only what changed | 26 | About 94,000 | 69,000 to 149,000 |

The 15 pull requests from [#118](https://github.com/vasapolrittideah/wongchon/pull/118) to [#150](https://github.com/vasapolrittideah/wongchon/pull/150) that had at least two rounds show:

- In 8 of 15 second rounds, the agent found something new that blocked the merge. In most of them it was in the description of the pull request, not in a file.
- In 1 of 10 third rounds, the agent found something new that blocked the merge, also in the description. In 4 others it found only something that did not block.
- In 8 of 15, the author agent fixed something after the last look, so no other agent saw that fix. Four times it changed a file, and four times only the description.

The cost of a look at only one or two small fixes has not been measured. The look after the merge of `main` in pull request #150 used about 159,000 tokens, but it also covered a merge conflict.

## What outside sources say

A research subagent read these on 2026-12-28. The numbers have not been compared with the original pages a second time yet. What stays goes to `docs/research/pull-requests/`.

- **No direct evidence.** We found no study that compares a brief updated by the author with one updated by a reviewer, and none that counts new real findings in each round of a code review.
- **Fixes can be wrong.** In [FineCR](https://arxiv.org/html/2612.01019), 349 tasks with real review comments on Python code, the best of three models fixed 86.0% fully. A model judged the results.
- **Agents misreport their own work.** In [one study](https://arxiv.org/html/2611.25760), 37.24% of 435 work reports by coding agents had at least one claim that was not true. In [a test with file reviews](https://arxiv.org/html/2609.20812), reviewing agents overclaimed too.
- **Tools differ.** In [Claude Code Review](https://code.claude.com/docs/en/code-review-pull-requests), the next review decides whether a finding is fixed. In [pstack](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/babysit.md), the agent that fixes a finding resolves it.
- **More rounds bring less.** In [one test with a separate critic](https://arxiv.org/html/2610.34577), one round solved 62.7% of the tasks, two 65.6% and four 66.1%. [dyl-stack](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/dyl-stack/skills/dyl-ready-pr/SKILL.md) stops after four passes and reports what is still open.
