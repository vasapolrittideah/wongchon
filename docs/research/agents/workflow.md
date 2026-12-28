# Agent workflow

How others take an agent through one task, and what is known about using several agents, sessions, notes and improvement loops. See the [glossary](../../../GLOSSARY.md) for what "agent workflow" means here. Memory that an agent keeps between sessions is in [agents/memory.md](memory.md).

## What the sources say

**Steps for one task**

- agent-skills works through one task in this order: read the acceptance criteria, load the context, write a failing test, write the least code that passes, run all tests, build, commit, then mark the task as done.
- Its automatic mode asks for one approval at the start. After that it stops only for a failure it cannot fix, something unclear or a risky step.
- pstack's order for a feature is to trace the existing code, design, check whether to split the work, delegate the code, verify, make small commits, challenge a design that is in dispute, and open a pull request. The lead agent keeps the design and the review.
- Anthropic's setup for long-running agents starts every session by reading the progress notes and the Git log and running a basic test. The session then does one feature, commits and updates the notes.

**Checking and stopping**

- Claude Code's best practices advise giving the agent a check with a clear result, such as a test, and asking for the command and its output as evidence.
- pstack's `principle-prove-it-works` skill tells the agent to check the real result: run the feature, read the actual value or look at the change. Code that compiles, the agent's own report and saved output do not count.
- pstack's `create-verification-skill` studies a project and writes a skill that starts the product, checks that it is ready, uses it as a person would, and cleans up. The evidence is the action and its result, not only the last screen. The new skill must be run once from start to end before it counts as finished. A third skill, `maintain-verification-skill`, keeps it up to date.
- Boris Cherny, who created Claude Code, says that it is very important for Claude to be able to test its work from end to end, such as in a phone simulator, in a browser or in a container that runs the service. Cherny's advice is to write a skill named `verify` with the instructions, in the project's `.claude/skills/`. A project can have several, in different folders.
- Claude Code comes with a `/verify` skill that builds and runs the app and looks at the result, without falling back on tests. A person has to start it, because Claude cannot run it by itself. It works without setup, but the documentation says that guessing how to start the app is unreliable when a project needs more than a standard start, such as a database. When it had to find out by itself, it saves what worked as a `verify` skill in the project.
- A project's own `verify` skill at the root replaces the one that comes with Claude Code. From version 2.1.286, Claude is also told to run it before each commit, except for changes to documents or tests. A skill inside a plugin does not replace it and does not have this effect.
- Anthropic found that agents tend to praise their own work. A separate, sceptical evaluator helped, but it took several rounds of tuning. The two agents agreed on what "done" means before any code was written.
- A study compared 17 ways to make an agent check its work, with seven models, none of them from Anthropic or OpenAI. An instruction in the system prompt to run the code gained 3.3 and 3.9 percentage points on two benchmarks. Telling the agent at the end to look at its changes again gained 0.7 and 0.5. A separate critic gained 5.9 to 9.5 and 3.9 to 6.6. The results differed much between models.
- MergeReady-Bench tried 13 setups of Claude Code with Opus 5.5 and compared three of them with no setup at all, with 70 runs each. A run was ready to merge in 23% of the cases with no rules, in 31% with written rules and a review by the author itself, and in 44% and 49% with two kinds of separate reviewer. The step from 23% to 31% was not significant. The reports were trustworthy in 77%, 96%, 91% and 96%. Almost all of the first gain in trust came from more accurate reports. The rules asked the agent to name the command behind each claim and to say what it had not checked. An earlier version of the written rules alone reached 49% in 35 runs, but only 69% of its reports were trustworthy. Later versions repaired the reports and lost most of that gain.
- In FeatureArc, 367 pieces of work ended with a failing test. In 321 of them the agent said that the failure had nothing to do with its work or was there before. It had run the same test on the code it started from in only 23 of the 321.
- Anthropic advises stop conditions, such as a maximum number of rounds.
- Claude Code's `/goal` keeps a session working until a small model judges that a condition is met or impossible. It also ends on an error that the person must fix, and pauses after several turns without any tool use. The small model runs no tools and sees only what the conversation shows.

**One agent or several**

- Anthropic advises the simplest solution that works, and testing each part of a setup again when a new model arrives.
- It reports that, in its own data, multi-agent systems use about 15 times the tokens of a chat. It also says that most coding work has fewer parts that can run in parallel than research has.
- In a controlled comparison from December 2026, an optimised single agent matched or beat every multi-agent setup on the newest models tested, usually at a lower cost.
- In a study of parallel subagents for coding from November 2026, they scored 1 to 5 points higher at up to 3.8 times the cost on tasks drawn at random. At equal cost, a single agent matched or beat them on those tasks. The gain was larger on hard tasks, but the authors say that it shrinks with newer models. In runs extended for many hours on three hard tasks, subagents ended clearly higher at equal cost on only one. They helped when a single agent stopped checking too early or a long session stalled.

**An agent that only advises**

- Anthropic describes an advisor as a stronger model that guides the agent doing the work. It uses no tools and writes nothing for the person.
- Anthropic reports that Sonnet with Opus 4.6 as its advisor scored 2.7 percentage points higher than Sonnet alone on a coding benchmark, SWE-bench Multilingual, at 11.9% lower cost per task.
- Claude Code has this built in as `/advisor`. It is deprecated and turns off in January 2027, unless `CLAUDE_CODE_ENABLE_DEPRECATED_ADVISOR` is set to `1`. The documentation says that Claude Code is now tuned to run without it, and recommends one strong model instead.

**When to start a new session**

- Claude Code sends the whole conversation with every request. Its documentation gives the example of a session with three unrelated tasks, which reads all three again on every turn of the fourth. The history costs less while it is cached, and the full price once the cache expires.
- The documentation advises running `/clear` between unrelated tasks, because a focused context gives better answers and costs less. It also says that running out of context is now rare, because most current models have a window of 1 million tokens and Claude Code replaces the history with a summary before the window fills.
- It advises `/clear` and a better prompt after two failed corrections of the same problem, and a fresh session to build from a finished spec.
- For an application too large for one session, Anthropic had each session do one feature, then commit and write a progress update for the next session. This is the setup under "Steps for one task" above.
- Anthropic says that models recall information less accurately as the context grows. The effect is stronger in some models than in others, but appears in all of them.
- A new session does not see the earlier conversation. Claude Code loads `CLAUDE.md` and its own saved memory again when a session starts and after `/clear`.
- Two other sources size a task by what fits in one session or context window. See [work-tracking/issue-content.md](../work-tracking/issue-content.md).

**Notes and failed attempts**

- Anthropic describes a `NOTES.md` file outside the context window as a memory that costs little to keep.
- The AI-native SDLC playbook updates `plan.md` when the work departs from it. We found no record of failed attempts in the playbook.
- agent-skills records failed attempts only for performance work: the idea, the result, the verdict and the reason, in the pull request or in `PERF.md`.
- pstack has a decision log that only grows and is not committed by default.
- In one test, notes that included failures moved the share of solved tasks from 53% to 54.4%. In another, a full memory system beat the baseline on every benchmark. Only storing the records, without the rest of the system, raised the score on one benchmark and lowered it on another.
- In the same second study, 57% of the eligible records linked to a file later saw that file change, so old notes can go out of date.
- After Claude Code compacts a conversation, it reads the `CLAUDE.md` at the project root again. Instructions given only in the conversation can be lost.
- What a `SessionStart` hook prints is added to the context. Without a matcher, the hook also runs after a resume, `/clear` and compaction. The text is limited to 10,000 characters. Above that, Claude gets a file path and a short preview.

**Improvement loops with a number as the goal**

- pstack's Hillclimb playbook uses one metric and a fixed way of measuring it. It makes one change at a time, keeps or reverts it, and stops on a set condition after a minimum number of attempts. Every attempt is logged, and the log is read before the next one.
- agent-skills reverts a performance change that makes no difference.

## Limits of the evidence

- The first ideas came from the notes of [@vasapolrittideah](https://github.com/vasapolrittideah) on a talk. We did not find the original, so nothing here relies on it.
- Advice from Anthropic, agent-skills and pstack is experience, not a measured comparison.
- Cherny's advice is one person's experience, without a measurement, and Cherny works on Claude Code. We did not try `/verify` or a project skill with that name.
- pstack's authors report that `create-verification-skill` worked in four real repositories. We found no comparison with work done without the skill.
- We found no test with Opus 5.6, Sonnet 5.6 or Fable 5.2 of whether an instruction to check its own work helps an agent. We also found none of whether running the tests before the first change leads to better work.
- MergeReady-Bench used seven tasks from one project for the four setups, and improved the setups on the same tasks. Its written rules changed more than one thing at a time.
- The studies are on arXiv, and we did not confirm that any was peer reviewed. Most comparisons in the study of parallel subagents had only one to three runs, on projects built from nothing.
- Both studies of notes test the authors' own tool. The first ran the same tasks a second time, which favours notes.
- We found no study of notes kept by hand.
- None of the pages we read about sessions says to use one session for each issue. The closest is Anthropic's setup with one feature for each session. The Claude Code pages separate unrelated tasks, and do not say when related issues should share a session.
- The advice on sessions comes from Anthropic and gives no measured comparison. We did not measure the tokens that each choice uses.
- The result for the advisor is Anthropic's own test on older models, averaged over five trials of 300 problems. We found no independent test, and none of an advisor that reads the project's notes.

## Sources

Read on 2026-12-25 and 2026-12-26 by research subagents. Another subagent checked these claims against the sources, except those on when to start a new session and on pstack's skills for proving that work is done. The agents that wrote those two parts checked them against the text of the original pages. The parts on `verify` were read on 2026-12-27 and checked in the same way, and so were the three studies of how agents check their work, on 2026-12-28. Boris Cherny's thread was read on X without signing in, so we did not see the replies from other people.

- Anthropic: [building effective agents](https://www.anthropic.com/engineering/building-effective-agents), [harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents), [harness design for long-running apps](https://www.anthropic.com/engineering/harness-design-long-running-apps), [the multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system), [context engineering for agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), [the advisor strategy](https://claude.com/blog/the-advisor-strategy) and [the AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook)
- Claude Code: [best practices](https://code.claude.com/docs/en/best-practices), [`/goal`](https://code.claude.com/docs/en/goal), [memory](https://code.claude.com/docs/en/memory), [hooks](https://code.claude.com/docs/en/hooks), [context window](https://code.claude.com/docs/en/context-window), [costs](https://code.claude.com/docs/en/costs), [prompt caching](https://code.claude.com/docs/en/prompt-caching), [advisor](https://code.claude.com/docs/en/advisor), [skills](https://code.claude.com/docs/en/skills) and [the skills that a scheduled prompt cannot start](https://code.claude.com/docs/en/scheduled-tasks)
- Boris Cherny: [how I use Claude Code today](https://x.com/bcherny/status/2135821781680509089), a thread on X from December 24, 2026, post 4
- agent-skills: [the build command](https://github.com/addyosmani/agent-skills/blob/main/.claude/commands/build.md) and [performance optimization](https://github.com/addyosmani/agent-skills/blob/main/skills/performance-optimization/SKILL.md)
- pstack: [feature playbook](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/feature.md), [Hillclimb](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/hillclimb.md), [the decision log](https://github.com/cursor/plugins/blob/main/pstack/skills/show-me-your-work/SKILL.md), [prove it works](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-prove-it-works/SKILL.md), [creating](https://github.com/cursor/plugins/blob/main/pstack/skills/create-verification-skill/SKILL.md) and [maintaining](https://github.com/cursor/plugins/blob/main/pstack/skills/maintain-verification-skill/SKILL.md) a verification skill, and [the authors' test of it](https://github.com/cursor/plugins/pull/150)
- Research: [single agent against multi-agent](https://arxiv.org/abs/2612.28759), [parallel subagents for coding](https://arxiv.org/abs/2611.33893), [Confucius](https://arxiv.org/abs/2512.10398) and [MemTrace](https://arxiv.org/abs/2610.04838), the two studies of notes
- Research on checking: [ways to make an agent check its work](https://arxiv.org/html/2610.34577), [MergeReady-Bench](https://arxiv.org/html/2612.02506) and [FeatureArc](https://arxiv.org/html/2610.37434)

## Used by

- The rule for [one issue in each session](../../../conventions/issues.md#one-issue-in-each-session)
- [A failure that was there before](../../../conventions/agent-workflow.md#a-failure-that-was-there-before) in `conventions/agent-workflow.md`
- Step 3.3 and the notes for steps 3.3, 4.3 and 4.5 in [ROADMAP.md](../../../ROADMAP.md)
