# Subagents and advice from another model

When it helps that a coding agent hands work to subagents, builds with several agents in parallel, or asks another model for advice, and what each costs. How others take an agent through one task is in [agents/workflow.md](workflow.md), agents that review a pull request are in [pull-requests/code-review.md](../pull-requests/code-review.md), and starting a new agent for a problem that does not give way is in [agents/when-to-stop-trying.md](when-to-stop-trying.md).

## What the sources say

**One agent or several**

- Anthropic advises the simplest solution that works, and testing each part of a setup again when a new model arrives.
- It reports that, in its own data, multi-agent systems use about 15 times the tokens of a chat, and single agents about 4 times. The 15 is therefore not the cost compared with one agent. For that, another article gives 3 to 10 times the tokens for equivalent tasks, from Anthropic's own testing.
- It also says that most coding work has fewer parts that can run in parallel than research has.
- In a controlled comparison from December 2026, an optimised single agent matched or beat every multi-agent setup on the newest models tested, usually at a lower cost. For fixing issues in existing repositories, its agents worked one after another, not in parallel. When Claude Code with Sonnet 5 was free to start subagents there, it started none in 300 runs.

**Several agents that build in parallel**

"Cost" compares the setup with one agent on the same tasks.

| Study | Who builds | One agent | Several agents | Cost |
|---|---|---|---|---|
| Parallel subagents, Opus 5.5 on Claude Code, ProgramBench | The main agent and subagents | 90.7 | 95.5 | 3.1 times |
| The same, NL2Repo | The main agent and subagents | 94.4 | 90.5 | 1.4 times |
| CAID, Sonnet 4.5, Commit0-Lite | Four agents, a worktree each | 53.1 | 59.1 | About 4.3 times |
| CAID, Sonnet 4.5, PaperBench | Two agents, a worktree each | 57.2 | 63.3 | About 2.8 times |
| STORM, Sonnet 4.6, Commit0-Lite, mean of all repositories | Four agents, a worktree each | 66.4 | 63.8 | Not compared here |
| The same, all tests counted together | Four agents, a worktree each | 20.7 | 24.6 | Not compared here |
| STORM, Sonnet 4.6, PaperBench | Two agents, a worktree each | 68.7 | 72.7 | Not compared here |
| ParallACT, Opus 4.8, two requirements that fit together | Two agents that do not know of each other | 86% | 57% | 1.14 times |
| The same, two requirements that contradict each other | Two agents that do not know of each other | 62% | 16% | 1.17 times |

- In the study of parallel subagents, the whole gain on ProgramBench came from three hard tasks, at 2.6 to 5.2 times the cost. The whole loss on NL2Repo came from one task.
- Its tests with three GPT models gained about 1 to 5 points at 2.6 to 3.8 times the cost on tasks drawn at random. In one of the two runs on ProgramBench with GPT-5.6 Sol, only 2 of 331 subagents wrote code of the product. At equal cost, a single agent matched or beat them.
- The authors say that the gain shrinks with newer models. In runs extended for many hours on three hard tasks, subagents ended clearly higher at equal cost on only one. With Opus 5.5 on two of these tasks, they ended higher on both, at about twice the cost. They helped when a single agent stopped checking too early or a long session stalled.
- Only runs with several agents ended with a program that did not build: 2 of 30, against 0 of 38 with one agent. In one of them, merging the worktree of a subagent had left conflict markers in a file.
- ParallACT also tried other ways to share the same work, with Opus 4.8:

  | Setup | Fit together | Contradict each other |
  |---|---|---|
  | One agent does both | 86% | 62% |
  | Two agents in turn | 77%, at 1.12 times the cost | 54%, at 1.18 times |
  | One agent that hands each requirement to a subagent and writes nothing itself | 77%, at 1.18 times | 58%, at 1.58 times |
  | Two parallel agents that do not know of each other | 57%, at 1.14 times | 16%, at 1.17 times |
  | Two parallel agents that send messages | 63%, at 1.43 times | 20%, at 1.42 times |
  | Two parallel agents that also synchronise their work | 71%, at 1.43 times | 22%, at 1.63 times |
  | The same, through the database Redis | 77%, at 1.39 times | 32%, at 2.23 times |

  The drop from one agent to two parallel agents is significant for both kinds of requirements. The step from two parallel agents to two in turn is significant for requirements that contradict each other, but not for those that fit together (p = 0.065).
- In CooperBench, two agents that built two features together succeeded about 30% less often than one agent that built both.
- In STORM, a shared folder with a tool that rejects an edit based on an old version of a file did better than one agent and than worktrees on all three measures: 82.5, 46.2 and 74.1.
- In a study from October 2026, turning on Claude Code's `ultracode` mode with Opus 5 lowered the share of solved tasks on SWE-bench Verified from 83% to 59%, at 2.1 times the tokens. Each of those tasks is one issue in an existing repository. Claude Code started about 12 subagents for each of them on average. Codex started about 1.5 and stayed at 71%, at 2.5 times the tokens. Kimi Code started about one and fell from 77% to 59%, at about the same tokens. We read the numbers of subagents from a bar chart. On long tasks in LoopsBench, `ultracode` raised the share from 7.1% to 21.4%, at 1.4 times the tokens. Each run had a time limit, and some main agents were still waiting for subagents when it ended.
- Cognition, the company behind the agent Devin, wrote in 2025 that parallel agents make choices that conflict without anyone noticing. In 2026 it wrote that several agents work best when only one of them writes and the others add knowledge, such as a reviewer.

**What Claude Code's documentation says**

- A subagent suits work that would fill the conversation with output that nobody needs again. It works in a context of its own and returns only its result.
- Claude Code's best practices now list "use subagents to protect your context window" as old advice, because the context rarely runs out any more. They still recommend subagents for parallel work, long output and an independent review, but say that each costs extra tokens. Handing over the same task does not make the answer better.
- Anthropic advises against subagents for steps that depend on each other, for two edits of the same file and for small tasks.
- A subagent starts in the folder of the main conversation. The page on agent teams warns that two agents that edit the same file overwrite each other's work.
- With `isolation: worktree`, a subagent gets a worktree that starts from the default branch, not from the branch of the main agent, unless the setting `worktree.baseRef` is `"head"`.
- Agent teams use about 7 times the tokens of a standard session when their members run in plan mode.

**Subagents that explore the code**

- In a test by Microsoft with GPT-5.4 in both roles, a subagent that searched the code raised the score by 1.6 and 5.5 points on two benchmarks. The main agent used 17.1% and 14.1% fewer tokens, but this leaves out the tokens of the subagent.

**An agent that only advises**

- Anthropic describes an advisor as a stronger model that guides the agent doing the work. It uses no tools and writes nothing for the person.
- Claude Code has this built in as `/advisor`. It is deprecated and turns off on January 5, 2027 for Claude subscriptions and Console accounts, and on January 20, 2027 for some others. Setting `CLAUDE_CODE_ENABLE_DEPRECATED_ADVISOR` to `1` keeps it on, but a project's settings cannot do this. The documentation says that Claude Code is now tuned to run without it, and recommends one strong model instead.
- The page of the advisor tool in Anthropic's API does not call that tool deprecated. It is in beta.
- Anthropic measured these effects of an advisor on coding:

| Main model | Advisor | Alone | With the advisor | Cost |
|---|---|---|---|---|
| Opus 5.5 | Fable 5.1 | 88.4% | 90.1% | About 2.1 times |
| Sonnet 5, low effort | A stronger model | | 23 points higher | Not compared here |
| Sonnet 4.6 | Opus 4.6 | | 2.7 points higher | 11.9% lower |

- Anthropic says that the gain of Opus 5.5 is close to chance, and about what more effort of the same model brings. The benefit shrinks as the main model gets closer to the advisor.
- An instruction to ask the advisor early raised the results of Opus by 7 to 10 points on tasks where it asked too rarely. On a mix of tasks the effect was about zero, because it then also asked when there was nothing to plan. Anthropic advises against it as a default.
- Without such an instruction, the main model tends to ask too rarely on coding tasks, but Opus usually asks about as often as it should.
- Cognition describes the same difficulty: a weaker model has to know when it has reached its limits.

## What we observed

On 2026-12-28, two subagents with Claude Opus 5.6 did the research for this file. Claude Code reported these totals:

| Question | Tokens | Tool calls | Time |
|---|---|---|---|
| How to divide the work on one issue | About 269,000 | 50 | 3 minutes 48 seconds |
| An agent that only advises | About 162,000 | 21 | 1 minute 53 seconds |

Each returned a report of about two pages, so most of what they read never entered the main conversation. We did not measure what the same research would have cost without a subagent.

Four more subagents each read one file of 400 to 450 words, judged some situations by it and answered on less than a page. Two of the type `general-purpose` used about 64,000 tokens each, and two of the type `Explore` about 47,000 each. Most of a small job is therefore the cost of starting a subagent.

## Limits of the evidence

- We found no test with Opus 5.6. The only test that we found in which several agents worked at the same time on single issues in existing repositories is the study with `ultracode`. It does not say whether the one or two subagents of Codex and Kimi Code wrote files there.
- The study of parallel subagents used ten tasks for each benchmark with Opus 5.5 and ran each once. Its tasks build whole programs from nothing. Most of its other comparisons had one to three runs.
- CAID, STORM and ParallACT used older models. On the mean of all repositories in Commit0-Lite, worktrees did better than one agent in CAID and worse in STORM, with different models and tools. On PaperBench, they did better in both.
- The `ultracode` mode starts many subagents, so its results say little about using one or two. SWE-bench Verified had 100 tasks and LoopsBench 28, with one run each.
- The studies are on arXiv, and we did not check whether they were peer reviewed.
- The results for the advisor are Anthropic's own, on its own product and partly on tasks that it does not publish. We found no independent test. In the test with Sonnet 4.6, the two setups also differed in whether the main model used thinking.
- We found no test of a second model that criticises a plan before the build in an existing repository, and none of an advisor that reads the project's notes.
- What Cognition writes is its own experience, without numbers for these points.
- The advice in the documentation has no measured comparison beside it.

## Sources

Read on 2026-12-25, 2026-12-26 and 2026-12-28. Research subagents found the pages. The agent that wrote this file compared the numbers from 2026-12-28 with the text of the original pages.

- Anthropic: [building effective agents](https://www.anthropic.com/engineering/building-effective-agents), [the multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system), [when to use multi-agent systems](https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them), [subagents in Claude Code](https://claude.com/resources/articles/subagents-in-claude-code), [the advisor strategy](https://claude.com/blog/the-advisor-strategy), [the advisor tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/advisor-tool) and [optimizing for cost and intelligence](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)
- Claude Code: [subagents](https://code.claude.com/docs/en/sub-agents), [agent teams](https://code.claude.com/docs/en/agent-teams), [worktrees](https://code.claude.com/docs/en/worktrees), [costs](https://code.claude.com/docs/en/costs), [best practices](https://code.claude.com/docs/en/best-practices), [advisor](https://code.claude.com/docs/en/advisor) and [environment variables](https://code.claude.com/docs/en/env-vars)
- Cognition: [Don't Build Multi-Agents](https://cognition.com/blog/dont-build-multi-agents) and [its follow-up from 2026](https://cognition.com/blog/multi-agents-working)
- Research: [single agent against multi-agent](https://arxiv.org/html/2612.28759), [parallel subagents for coding](https://arxiv.org/html/2611.33893), [CAID](https://arxiv.org/html/2603.21489v1), [STORM](https://arxiv.org/html/2605.20563), [ParallACT](https://arxiv.org/html/2611.00314v1), [CooperBench](https://arxiv.org/html/2601.13295), [turning on concurrency in three coding agents](https://arxiv.org/html/2610.10263) and [a subagent that explores the code](https://arxiv.org/html/2606.14066v3)

## Used by

- [Working with subagents](../../../conventions/agent-workflow.md#working-with-subagents) in `conventions/agent-workflow.md`
- [One worktree for each branch](../../../conventions/branches.md#one-worktree-for-each-branch) in `conventions/branches.md`
- The note for Step 6.2 on subagents in [ROADMAP.md](../../../ROADMAP.md)
