# Progress notes and lasting lessons

What others write down so that a new session can continue unfinished work, what is known about notes, full logs and failed attempts, what happens to work that was not pushed, and how a lesson from one task reaches the documents of a project. Memory that an agent keeps outside the repository is in [agents/memory.md](memory.md).

## What the sources say

**What a note holds, and where it is kept**

| Source | What it records | Where |
|---|---|---|
| Anthropic, setup for long-running agents | What each agent did, and which features pass | `claude-progress.txt`, a list of features in JSON, and the Git history |
| agent-skills, `context-engineering` | Scope and decisions, the state of the tasks, changed files, the exact commands of the checks with their results, and open questions, risks and approvals | The spec, the plan and other files |
| OpenAI, ExecPlans | Progress, surprises, decisions, and what came out of it | One plan file that is updated during the work |
| superpowers, `executing-plans` | Finished tasks, small findings left for later, and decisions | A file that Git ignores, deleted at the end |
| beads | The next step, and the failure if a check fails | The notes of the issue |
| Cline, memory bank | The current focus, recent changes, next steps and the state of the project | Several Markdown files |

- `context-engineering` tells a new session to look at the real `git status`, to repeat a check if the next task depends on it, and not to assume an approval that no file records.
- Anthropic also describes a `NOTES.md` file outside the context window as a memory that costs little to keep.
- The AI-native SDLC playbook updates `plan.md` when the work departs from it. We found no record of failed attempts in it.
- After Claude Code compacts a conversation, it reads the `CLAUDE.md` at the project root again. Instructions given only in the conversation can be lost.
- What a `SessionStart` hook prints is added to the context. Without a matcher, the hook also runs after a resume, `/clear` and compaction. The text is limited to 10,000 characters. Above that, Claude gets a file path and a short preview.

**Whether notes help the next agent**

- Handoff Debt stopped 75 tasks at 181 points and let another agent go on, in 2,172 runs with three models. Compared with only the repository, notes cut the median number of the agent's steps by 20% to 46%, and the full log of the agent before it by 57% to 59%. Notes raised the share of solved tasks significantly for one of the three, by 9.4 and 10.5 percentage points. The full log raised it for all three, by 6.1 to 14.9 points.
- No form of note was best for all three models. The authors saw two ways in which a note did harm: it left out the exact command for a check, or the next agent trusted its interpretation too much.
- In SWE-Residual, five agents took over wrong work that had been submitted as complete, without notes. On one of two benchmarks they solved 20.6 to 53.5 percentage points less than from a clean start. In 58.9% to 88.2% of their failed runs there, exactly the same tests failed at the end as at the start.
- One person describes a session in Claude Code whose summary recorded the output of a stopped command as confirmed.

**Failed attempts**

- agent-skills records failed attempts only for performance work: the idea, the result, the verdict and the reason, in the pull request or in `PERF.md`.
- pstack has a decision log that only grows and is not committed by default.
- In one test, notes that included failures moved the share of solved tasks from 53% to 54.4%. In another, a full memory system beat the baseline on every benchmark. Only storing the records, without the rest of the system, raised the score on one benchmark and lowered it on another.
- In the same second study, 57% of the eligible records linked to a file later saw that file change, so old notes can go out of date.

**Work that was not pushed**

- The machine of a paused cloud session can be taken away, and files that were only on it are not restored.
- When a person removes a worktree on leaving Claude Code, the branch that Claude Code made for it is deleted too. The automatic clean-up keeps a worktree with commits that were not pushed.

**Lasting lessons**

- Claude Code's documentation says to add to `CLAUDE.md` when Claude makes the same mistake a second time, when a review finds something that Claude should have known, or when a person repeats a correction. It aims for fewer than 200 lines in a file.
- What is known about files with instructions that a model wrote is in [agents/rules-and-strong-models.md](rules-and-strong-models.md).
- In 1,867 repositories, files with instructions for agents more than tripled over their lifetime, by 226%. The older an instruction was, the less likely it was to be deleted.
- In one study, notes from the correct repair of an outdated test led agents to weaken correct tests later. On a benchmark for cheating, notes raised the rate of Opus 4.8 from 0.29 to 0.74, while that of Fable 5 barely changed.
- One author keeps lessons in a repository and approves each one. Of four failures replayed on Sonnet 5.5, three did not happen again, with or without the fix.

## Limits of the evidence

- We found no test of a commit, an issue comment or a pull request as the place for a note, and none that compares one place with another.
- We found no study that takes only a list of failed attempts and measures what it brings.
- We found no result for Opus 5.6, Sonnet 5.6 or Fable 5.2.
- Handoff Debt used Qwen, Gemma and Devstral, and ran each point once, apart from a smaller check. It did not count the cost of writing the notes.
- The two studies of failed attempts test the authors' own tool. The first ran the same tasks a second time, which favours notes.
- The report on the stopped command is mainly about one case. The one on replayed failures covers one person's repository, with three runs for each condition.
- Of the study of 1,867 repositories, we read only the abstract.
- We found no measurement of how often to push, or of whether a person's approval makes lessons better.
- The advice from Anthropic, OpenAI and the tools is experience, not a measured comparison.

## Sources

Read on 2026-12-28 by a research subagent. We then compared the numbers of the studies with the text of the original pages. The two studies of failed attempts, the playbook, pstack, the performance work of agent-skills, `NOTES.md`, compaction and the hook were read on 2026-12-25 and 2026-12-26, and moved here from [agents/workflow.md](workflow.md).

- Anthropic: [harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents), [context engineering for agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) and [the AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook)
- Claude Code: [cloud sessions](https://code.claude.com/docs/en/claude-code-on-the-web), [worktrees](https://code.claude.com/docs/en/worktrees), [memory](https://code.claude.com/docs/en/memory), [hooks](https://code.claude.com/docs/en/hooks) and [context window](https://code.claude.com/docs/en/context-window)
- agent-skills: [context engineering](https://github.com/addyosmani/agent-skills/blob/main/skills/context-engineering/SKILL.md) and [performance optimization](https://github.com/addyosmani/agent-skills/blob/main/skills/performance-optimization/SKILL.md)
- Other tools: [ExecPlans](https://developers.openai.com/cookbook/articles/codex_exec_plans), [superpowers](https://github.com/obra/superpowers/blob/main/skills/executing-plans/SKILL.md), [beads](https://github.com/steveyegge/beads/blob/main/docs/getting-started/agents.md), [Cline's memory bank](https://docs.cline.bot/features/memory-bank) and [pstack's decision log](https://github.com/cursor/plugins/blob/main/pstack/skills/show-me-your-work/SKILL.md)
- Research on taking over work: [Handoff Debt](https://arxiv.org/html/2606.02875), [SWE-Residual](https://arxiv.org/html/2610.25899) and [the report on a stopped command](https://arxiv.org/html/2607.13071)
- Research on failed attempts: [Confucius](https://arxiv.org/abs/2512.10398) and [MemTrace](https://arxiv.org/abs/2610.04838)
- Research on lessons: [how files with instructions grow](https://arxiv.org/abs/2608.11095), [notes that lead to weaker tests](https://arxiv.org/html/2611.07554) and [replayed failures](https://arxiv.org/html/2610.32578)

## Used by

- [When a problem does not give way](../../../conventions/agent-workflow.md#when-a-problem-does-not-give-way) in `conventions/agent-workflow.md`, for the full log
- [Stopping with unfinished work](../../../conventions/agent-workflow.md#stopping-with-unfinished-work), [continuing it](../../../conventions/agent-workflow.md#continuing-unfinished-work) and [lasting lessons](../../../conventions/agent-workflow.md#lasting-lessons) in `conventions/agent-workflow.md`
- [Unfinished work](../../../conventions/commits.md#unfinished-work) in `conventions/commits.md`
- The note on unfinished work for Step 6.2 in [ROADMAP.md](../../../ROADMAP.md)
