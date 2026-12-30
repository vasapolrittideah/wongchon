# Rules and strong models

Whether rules, skills and fixed workflows still help an agent as models get stronger, and which kinds help or get in the way.

In short, it depends on the kind of rule. Advice on how to work is the most likely to become unnecessary. Facts and agreements that a model cannot guess still help. In one study of older models, agents ignored rules that told them to stop, so such a rule may need a control outside the agent.

## What the sources say

**Rules can hold a strong model back**

- Anthropic says that skills written for earlier models are often too prescriptive for Claude Fable 5 and can make its output worse.
- It removed over 80% of Claude Code's system prompt for models such as Opus 5 and Fable 5, and reports no measurable loss in its coding evaluations.
- Freehand is a minimal setup that leaves the way of working to the model. With GPT-6-astra, Opus 5.5 and Gemini 4 Carbon it beat each vendor's own tool in all 11 comparisons, by 5.1 points on average and at 45% lower cost.
- With three weaker models the order was reversed. This was tested on only one of the five benchmarks, Terminal-Bench 4, where Sonnet 5.5 scored 6.7 points higher in Claude Code than in Freehand.
- In a study of machine learning tasks, elaborate setups had no advantage over one session of a simple coding agent with the same strong model.
- Context files such as `AGENTS.md` [brought no general gain in success](../documents/locations-names-and-agent-reading.md#what-the-sources-say). In that study, files written by a model changed success by -0.5% and -2% on two benchmarks and raised the cost by 20% and 23%. Files written by developers changed it by +2.4%, at up to 19% more cost. None of the changes in success was statistically significant.
- In a test of 98 public skills for software work, 92 had no detectable effect. The average result went from 76.6% to 76.9%.

**Stating the outcome instead of the steps**

- Boris Cherny, who created Claude Code, wrote in December 2026 that older models had to be told exactly what to do, step by step, and watched closely. Cherny now gives a high-level request, as to a coworker.
- The example is about unreliable tests. The prompt that Cherny calls bad lists each step: which folder to check, how many times to run the tests and where to write the results. The one that Cherny calls good names the goal, where to find the data, how thorough to be and how often to do it, and leaves the method open.

**Rules and skills can still help**

- In another benchmark, selected skills raised the average pass rate from 33.9% to 50.5%. For software engineering tasks the gain was 11.6 points. Strong models gained too: Opus 4.7 by 18.2 points in Claude Code, and Opus 4.8 by 8.4 points in OpenHands.
- In the same benchmark, skills that the agent wrote for itself lowered the result by 8.1 to 11.5 points.
- Claude Code's documentation says that a more capable model knows more about engineering, but not how a particular team makes a release. It recommends a skill for that.
- The guide for Opus 5.6 says to keep prompts that work on Opus 5.5 and change them only where a problem appears. The guide for Sonnet 5.6 also says to run existing prompts first.

**Agents do not follow process rules by themselves**

- In a test of contribution rules in open source projects, four agents opened the file with the rule in 3.5% of the runs in which nobody pointed to it.
- One message that named the broken rule raised running the required checks to between 90% and 100%.
- Rules that ask the agent to stop were different. No agent handed a step to a human as the rules required, unless it was told that it had broken the rule. Even then, only one of the four did, in 3 of 9 runs. The authors conclude that such a rule needs a control outside the agent, such as a CI check that blocks the merge or a required human review.
- In a study of real commits by agents, instructions about the development process, such as commit format and branches, were followed 34.0% of the time on average. The average for all instructions was 59.8%.

**Kinds of rules that tend to help**

- What the agent cannot learn from the code: conventions that differ from the usual ones, known pitfalls and the reasons behind them.
- Exact steps where an operation is fragile or must always be done the same way, and freedom where many ways work. Anthropic also advises giving one default instead of many options.
- Limits on the result, with freedom inside them. OpenAI's team describes enforcing boundaries with linters and tests while leaving the implementation to the agent.
- Short, focused text. Compact and standard skills gained 19.0 and 21.5 points, and the longest ones 0.7.
- Direct wording. Opus 5 followed a direct rule 78.0% of the time and the same rule written as "if you" 64.2%.
- The weaker model depended more on the wording. Sonnet 5 followed the direct rule 71.6% of the time, 49.4% when a reason was added and 17.3% when it was written as a prohibition. For Opus 5 the figures were 78.0%, 77.2% and 70.7%, and these differences were not significant.

**Kinds of rules that tend to get in the way**

- Emphasis such as capitals or "IMPORTANT". Claude Code's documentation says that current models then apply the rule too widely.
- Absolute rules and old warnings that pile up. Fable 5.2 treats "never" as absolute and can ask for approvals that nobody needs. Anthropic advises giving such a rule its scope and reason, and keeping a confirmation for risky actions. In its simulated test, a rule that listed messages to other people among the steps that need approval made the model hold back about half of its routine requests to colleagues.
- Telling a model to check its own work again. Anthropic advises removing this for Opus 5, which already does it, but advises stating it for long runs on Fable 5.
- Descriptions of the code structure, which agents can find themselves.
- Templates that override what the task asks for.
- Lines that are out of date. In one study agents followed them when the task needed them, and none corrected the file. In one of three cases this cost Sonnet 5.5 about two extra tool calls for each run, but the bugs were still fixed.

**A second agent as reviewer**

- The guide for Opus 5 advises against using subagents to check its own work.
- Claude Code's documentation says that a fresh reviewer does help, because it has not seen the author's reasoning. The guide for Fable 5 also says that checkers with a fresh context tend to do better than self-criticism.
- Anthropic found that a separate evaluator is worth its cost when the task is beyond what the model does reliably alone, and unnecessary below that.

**Finding out which rules to remove**

- Anthropic first cut one of its setups back radically, and could not match the earlier results or tell which parts mattered. Removing one part at a time worked better.
- `/doctor prompt-audit` in Claude Code reports instructions written for older models, references to missing files and rules that contradict each other. It changes nothing by itself.

What Claude Code can enforce is in [agents/claude-code-rule-enforcement.md](claude-code-rule-enforcement.md).

## Limits of the evidence

- We found no study of Opus 5.6 or Sonnet 5.6. What we know about them comes only from Anthropic's guides. The one for Opus 5.6 is written for applications that call the API directly, not for Claude Code.
- We found no study of whether Git and GitHub rules make an agent's code better or worse. The benchmarks measure whether a task succeeds, not whether the work is easy to review or consistent, which is what our rules are for. No gain in success does not show that such rules are useless.
- Most of the studies are preprints on arXiv, and we did not confirm that any was peer reviewed.
- Anthropic's results are its own, given without details of the tests. The OpenAI article is one team's experience.
- Cherny's advice is one person's experience with their own work, given without a measurement. Cherny works on Claude Code at Anthropic, so it is not an independent view. It is about how to write a request, not about the rules that a project keeps.
- Freehand compares whole setups, with their prompts, tools and handling of memory, not project rules. The order reversed clearly for the Claude models. For the GPT-6 models alone, the result was borderline (p = 0.053).
- The study of `AGENTS.md` files used Sonnet 4.5, GPT-5.2, GPT-5.1 mini and Qwen3. The test of 98 skills used small or mid-range models, such as Haiku 4.5.
- The two skill benchmarks disagree. They used different skills, tasks and models. The group of longest skills had only five tasks.
- The test of contribution rules used models up to GPT-5.5 and Sonnet 4.6. Its result for handing a step to a human rests on 9 or 10 runs for each agent, and the authors call it exploratory. For that kind of rule, the paper's table gives no result for agents that were shown the rule or a reminder before they started. The result for running the checks counts only runs that had broken the rule, which for GPT-5.5 were two.
- The 34.0% for development process rules comes from 50 instructions. The difference from other kinds was not significant when the authors kept only the instructions with more evidence.
- The test of wording used one rule, a comment to add to functions, with one text for each style.
- The evidence on length conflicts. Claude Code's documentation says that files over 200 lines reduce how well rules are followed. A study of 1,650 sessions, mostly with Sonnet 4.6, found no detectable effect of file size. It compared files of 25, 100, 250 and 500 lines, so it covers the range in dispute, but it measured only one simple rule, a comment to add to functions.
- A test from July 2025 found that the best model followed 68% of 500 instructions given at once. The models are old, and the instructions only asked for certain words to be included.

## Sources

Found on 2026-12-26 by a research subagent. We then checked every number and claim above against the text of the original pages, on the same day. Boris Cherny's thread was read on X on 2026-12-27, without signing in, so we did not see the replies from other people.

- Anthropic's guides: [Fable 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5), [Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2), [Opus 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5), [Opus 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6), [Sonnet 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6) and [writing skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- Anthropic's articles: [the new rules of context engineering](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/) and [harness design for long-running apps](https://www.anthropic.com/engineering/harness-design-long-running-apps)
- Claude Code: [best practices](https://code.claude.com/docs/en/best-practices) and [memory](https://code.claude.com/docs/en/memory)
- OpenAI: [harness engineering](https://openai.com/index/harness-engineering/)
- Boris Cherny: [how I use Claude Code today](https://x.com/bcherny/status/2135821781680509089), a thread on X from December 24, 2026, post 6
- Research on setups: [Freehand](https://arxiv.org/html/2612.02442v2) and [machine learning tasks](https://arxiv.org/html/2609.40303v1)
- Research on context files and skills: [Evaluating AGENTS.md](https://arxiv.org/html/2602.11988v3), [SWE-Skills-Bench](https://arxiv.org/html/2603.15401v2), the test of 98 skills, and [SkillsBench](https://arxiv.org/html/2602.12670v4), the benchmark of selected skills
- Research on following rules: [contribution rules](https://arxiv.org/html/2607.26819), [real commits](https://arxiv.org/html/2611.13709), [wording](https://arxiv.org/html/2611.04367v1), [out-of-date lines](https://arxiv.org/html/2611.09802v1), [file structure](https://arxiv.org/abs/2605.10039) and [many instructions at once](https://arxiv.org/abs/2507.11538)

## Used by

- [ADR-0002](../../decisions/0002-fix-the-rules-and-free-the-way-of-working.md)
- The notes for steps 4.6 and 6.2 in [ROADMAP.md](../../../ROADMAP.md)
- The row on the length of `CLAUDE.md` in [ADR-0001](../../decisions/0001-adapt-the-two-ai-native-sdlc-articles.md#build)
