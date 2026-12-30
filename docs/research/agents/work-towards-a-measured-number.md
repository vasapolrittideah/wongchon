# Work towards a measured number

What tools for agents prescribe when a number is the goal of the work, such as a shorter loading time, and what studies found about agents that do such work: whether the gains they claim are real, what they break, whether a fixed loop or a history of attempts helps, and when they stop. How to compare measurements that vary is in [tooling/comparing-varying-measurements.md](../tooling/comparing-varying-measurements.md).

## What the sources say

**What tools prescribe**

These are conventions. We found no test of any of them.

| Tool | Fixed before the start | A change stays if | Log | Stop |
|---|---|---|---|---|
| pstack, Hillclimb | One metric, its direction, a target together with a minimum number of attempts, and a way of measuring that is then frozen. The first value and a passing run of the tests are recorded | The metric moves past the noise and the tests pass. A simplification that holds the number stays too | One row for each attempt in `decision.tsv`, which Git ignores. It is read before each attempt | The target and the minimum are reached, or the ideas that are left are not worth their cost. "Don't relax the predicate to meet it" |
| agent-skills, `performance-optimization` | The first value, with the same command, conditions and budget for later measurements | It is past a threshold and the tests pass. "'Neutral' is a revert, not a keep" | Every attempt, in the pull request or in `PERF.md` | We found no condition |
| Karpathy's autoresearch | An evaluation that the agent may not change, and five minutes for each run | The score is better. An equal score with simpler code is called a win in one place and reset in another | `results.tsv`, which is not committed | Never, until a person interrupts |
| pi-autoresearch | A limit on the number of experiments is optional | The tool keeps a change if its number is better than the best one so far, and undoes the others. After three runs it also shows the best gain divided by the noise, and calls at least 2.0 likely real, but that is only advice. In one place, the README says that the agent decides | `.auto/log.jsonl`, which Git ignores | The limit, if there is one |
| OpenAI, "Iterate on difficult problems" | Scores that have to be reached | Do not go back unless the result is clearly worse | Each iteration, with its scores | The scores are reached |

- Hillclimb and agent-skills both ask for one change at a time. Hillclimb gives "at least 50% better than baseline and at least 10 iterations" as an example of a condition for stopping. Its 10 is a minimum, and we found no maximum there.
- None of the five says in a section of its own what to do when the target is not reached. Hillclimb says to report it when the agent is stuck.

**Whether a claimed gain is real**

- In 1,343 pull requests by agents about running time in Python projects, 57.3% supported the claim only by reasoning or gave no evidence, and 16.5% cited a benchmark ("Below", section III-A).
- Of 82 of these that were built and measured, 32 were faster, 28 showed no clear change and 22 were slower ("Below", Table II). Faster meant that the median was at least 5% better and that every new run beat every old one ("Below", section III-B). Of the 22 by Claude Code among them, 9 were faster ("Below", Table III).
- Of 30 merged fixes by agents that were measured again, 18 met the criterion of the study, 3 fell short of the claimed gain, and 9 showed no significant gain or got worse ("Merged, Not Measured", section 7.3).
- In MicroPerf-Bench, 982 of 1,755 runs with three models, none of them from Anthropic, scored zero. In 48.7% of these 982, the change was correct but brought no gain (section 4.4).
- Of 18 research loops in use whose source code was read, 16 keep a change after a single run, and none enforces an estimate of the noise ("Measure First", section 4).

**What gets worse instead**

- In 14 of the same 30 merged fixes, the behaviour changed in a way that the description does not mention ("Merged, Not Measured", section 7.3).
- On SWE-fficiency, the changes failed tests of the repository in 9% of the tasks with Claude Opus 4.5 and in 19% with Claude Sonnet 4.5 (Table 3).
- WorkloadPro made new workloads for the tasks of two benchmarks and hid them from the agents. On SWE-fficiency Lite, Claude Code with Opus 4.7 cut the running time by 58.0% on the original workloads and by 37.8% on the hidden ones. On GSO, it was 38.5% and 34.3%. At least one hidden workload became 5% or more slower in 9 of 85 tasks and in 5 of 71 (the table with "Overfit").

**Whether a fixed loop helps**

- InferenceBench is the only direct test that we found. Agents had two hours to make a language model answer faster. One group got a prompt that asked for a first measurement, one changed variable for each experiment, a log, and the last 15 minutes for a final check. With it, Claude Opus 4.7 went from 2.25 to 8.61 times the speed at the start, and from 5 to 11 valid results in 12 runs. GPT-5.4 went from 5.08 to 5.51 times, and from 10 to 11 valid results (Table 6). Runs without a valid result count as no gain.
- Its authors conclude that the prompt improves reliability more than the best results (section 4.1). It named no rule about noise or about undoing a change, and its parts were not tested apart.
- Starting from a server that already worked also raised the valid results of Opus 4.7 from 5 to 11 of 12 (appendix G.4).

**Whether a history of attempts helps**

- Rehearse, with models that are not from Anthropic, improved a training metric by 10.7% with a store that finds similar earlier outcomes, by 8.4% without it, and by 7.1% with the plain loop (section 5.2). In a test of the predictions alone, a judge chose the better of two changes, and only the pairs on which it gave a verdict count. It was right in 82.3% of them with the store, 82.0% with the full history and 77.6% without a history. On the late ones, after three or more successful changes, it was 83.5%, 70.8% and 56.9% (Table 1). So a full history was better than none, and worse than the similar outcomes alone.
- In a study of forgetting, a single agent that had stopped improving on one task gained 1.6% by going on. It gained 4.5% if it dropped its history and kept only the best result, at about half the cost ("Scaling Discovery Requires Forgetting", Table 3).

**When agents stop**

- Sessions in MicroPerf-Bench used 6.4% to 15.0% of the two hours that they had, on average for each setup (appendix K).
- In three runs of one task in the study of forgetting, 532 of 763 turns brought no candidate, and in 531 of these the agent declared that it could get no further. One did so at 1,710 cycles, later reached 1,644, and a team of agents that forget reached 1,077. Fewer is better (section 5).
- In Infrathon, with up to 24 hours for each run, 135 of 150 runs with six models improved in the second half. Among the runs that already had a gain in the first half, the median further gain was 3.05% ("Performance Gains in the Second Half").
- More time does not always help. In InferenceBench, Claude Opus 4.5 reached 3.37 times the speed at the start after two hours and 3.24 times after eight (section 4.1).

## Limits of the evidence

- We found no study that compares undoing a change with keeping it, one change with several at a time, or a short log with none, each by itself in an ordinary repository.
- We found no test of Hillclimb, of `performance-optimization`, of a minimum or a maximum number of attempts, or of a rule against changes that help only the measured case.
- We found no results for Opus 5.6, Sonnet 5.6 or Fable 5.2, and no study with the size of a build or the speed of a page as the goal.
- The rejected and the merged fixes in "Merged, Not Measured" were measured in different ways, so we give only the merged ones. A model wrote the workloads for "Below", and only 82 of the 1,343 pull requests were analysed in this way.
- InferenceBench tried the prompt with two agents in 12 runs each, on one kind of task. The study of forgetting used one model, DeepSeek V4.1 Flash.
- For WorkloadPro, we read the project page and not the paper.
- The papers are on arXiv, and we did not confirm that any was peer reviewed.

## Sources

Read on 2026-12-30 by a research subagent. The author agent compared each result and each row of the table with the original text.

- Tools: [Hillclimb](https://github.com/cursor/plugins/blob/2f87c854fe3e2fcda44ca86b46ede35aad3c46b7/pstack/skills/poteto-mode/playbooks/hillclimb.md), [`performance-optimization`](https://github.com/addyosmani/agent-skills/blob/1a05fdc3e0504a6b17b63b26bdfecbe2e49f44d6/skills/performance-optimization/SKILL.md), [autoresearch](https://github.com/karpathy/autoresearch/blob/068d93da75aa45f72ba482046f108241aaaf1b8e/program.md), [pi-autoresearch](https://github.com/davebcn87/pi-autoresearch/blob/da4de3e3b1d68b5421494e521f681bfb6d83cee4/README.md) and [OpenAI's guide](https://learn.chatgpt.com/use-cases/iterate-on-difficult-problems.md)
- Claimed and real gains: ["Below"](https://arxiv.org/html/2611.31460v1), ["Merged, Not Measured"](https://arxiv.org/html/2609.37985v1), [MicroPerf-Bench](https://arxiv.org/html/2610.29695v1) and ["Measure First"](https://arxiv.org/html/2612.36359v1)
- What gets worse: [SWE-fficiency](https://arxiv.org/html/2511.06090v3) and [WorkloadPro](https://agentperfopt.github.io/)
- Loops, history and stopping: [InferenceBench](https://arxiv.org/html/2607.20468v1), [Rehearse](https://arxiv.org/html/2607.27687v1), ["Scaling Discovery Requires Forgetting"](https://arxiv.org/pdf/2610.20563v1) and [Infrathon](https://arxiv.org/html/2611.11995v2)

## Used by

- The rules for [work with a number as its goal](../../../conventions/measured-goals.md)
- [ADR-0003](../../decisions/0003-adapt-parts-of-agent-skills.md)
- A note for step 6.2 in [ROADMAP.md](../../../ROADMAP.md)
