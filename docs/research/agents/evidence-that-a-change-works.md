# Evidence that a change works

What agents and tools count as evidence that a finished change works, what happens when the product cannot be started, whether a project needs instructions of its own for starting and using it, and what a shell of Claude Code keeps between two commands. It also holds our trial of a rule on trying the commands in a document. How to order the steps of a task is in [agents/workflow.md](workflow.md).

## What the sources say

**What counts and what does not**

- pstack's `principle-prove-it-works` counts running the feature, reading the actual value and looking at the change. It rejects the time a file was changed, the agent's own report, saved output and code that only compiles. It names no exception for any kind of change.
- pstack's `create-verification-skill` counts the action and its result, not only the last screen.
- superpowers' `verification-before-completion` counts only the full command, run again now, whose output the agent has read. It rejects an earlier run, a check of only a part and another agent's report of success. It says that passing tests do not show that the requirements are met. It does not ask to start the product.
- agent-skills' definition of done asks that behaviour is checked while the code runs, not only compiled or checked for types. Its skill for tests leaves out settings, documents and static content that do not change behaviour.
- OpenHands' `verify-openhands` asks for real actions in the interface with screenshots. A state that was set up through the API is no proof. A bug fix must fail twice on the old version and pass twice on the new one.
- An older copy of Claude Code's `/verify`, from version 2.1.246, counts only output from the running app, at the place where a user meets it. It rejects tests, type checks and calling a function directly. For instructions to an agent it runs the agent, and for a CI workflow it starts the workflow. It skips a change that touches only documents, types or tests, and says why.

**When the product cannot be started**

- OpenHands and the copy of `/verify` report the check as blocked, with the step where it stopped and what was missing. Neither counts it as a pass.
- pstack allows a stand-in only for an outside system that the product already keeps separate. What was seen only with a stand-in stays unverified. OpenHands allows a stand-in server for an outside service if the evidence says so.

**Claude Code's skills for running the product**

- `/run` starts and uses the app. `/verify` builds and runs it to confirm a change, without falling back on tests. Since version 2.1.215, Claude no longer runs `/verify` by itself, so a person has to start it.
- `/run-skill-generator` starts the app from a clean environment and saves what worked in `.claude/skills/run-<name>/`. `/run`, `/verify` and other agents then follow it. The documentation advises running it once, and again when the way to build or start the app changes.
- Without such a recipe, the skills guess from files such as the `README`. The documentation says that this gets unreliable when the start needs a database, a file with variables, a graphical session or several build steps.
- `/verify` can also save what worked, as a project skill named `verify`. At the root of the repository, that skill replaces the one that comes with Claude Code. From version 2.1.286, Claude is told to run it before each commit, except for changes to documents or tests. This does not apply to a skill in a plugin.

**How often agents are wrong about their own work**

- OverclaimBench ran 12 models on reviews of files. In 67.9% of the runs, the agent did not open every file that it was asked to read. In 80.4% of those, its final answer was misleading about that.
- In Spec2Repo, six models built programs from a description. Agents checked their code with tests that they wrote from the same reading of the description, so they stopped when those tests passed and not when the program was right. In 79.2% of the runs all of the agent's own tests passed at the end, but those runs delivered only 60% of the capabilities.
- Microsoft had two agents build a component without showing them the 222 browser tests that it would be judged by. The result was unfinished, and the agents did not check by themselves what a user would get.

**Whether running the product helps**

- Anthropic saw Claude mark features as complete that did not work from end to end. It says that tools for using a browser improved the results dramatically, but gives no number.
- In WatchPoint, agents that failed a first attempt at a web task got a second one. With observations from the running app, 57.6% of 66 tasks were then solved, against 45.1% with only the errors of the tests. Over all tasks of those kinds, the gain was 2.7 points. With a stronger model, the overall result fell from 44.5% to 37.7%. The authors say that this drop could be chance, and name scripts that opened the wrong port or address as one cause. The observations added less than 2% to the cost of the coding model.
- In one large build by Anthropic, three rounds in which another agent used the running app cost $10.39 of $124.70 and took about 25 minutes of almost 4 hours. The fixes after them cost more. Anthropic says that such a check is worth its cost for work at the edge of what the model can do, and is unnecessary for work that the model does well alone.
- In CATTest, models looked for known bugs in 102 web apps by using a browser. All did poorly, and the best scored 42.57 of 100. An agent that sees no problem is therefore weak evidence that there is none.

**Instructions of its own for each project**

- pstack's `create-verification-skill` studies a project and writes a skill that starts the product, checks that it is ready, uses it as a person would, and cleans up. The new skill must be run once from start to end before it counts as finished. Another skill, `maintain-verification-skill`, keeps it up to date.
- Boris Cherny, who created Claude Code, and the team that builds it advise a project skill named `verify` that says how to start and use the app, as close to the code as possible. A project can have several.
- In BootstrapAgent, a tested recipe for setting up a repository lowered the tokens that Claude Code used later by 25.9%. Making one took about 43,800 tokens, the median of 212 repositories. It covers the setup, not the use of the product.
- In SkillsBench, skills written by people raised the share of solved tasks by 16.6 points. Skills that the agent wrote by itself lowered it by 8.1 to 11.5 points. The agent wrote those before it solved the task, not from a run that had worked. Short skills did better than exhaustive ones.
- In a study of `AGENTS.md` files, the files did not raise success in general. Agents followed the instructions in them well, but overviews of the repository did not help. Files written by a model raised the cost by 20% to 23%.
- In a study of outdated files, agents followed the file and not the code in 90.1% of 320 runs. One sentence that puts the code first raised the share of choices that follow the code from 4.2% to 91.4%. It tested conventions, not commands that start a product.
- Anthropic says that skills for verifying had the most measurable effect on the quality of its own results, but gives no numbers.

**What a shell keeps between two commands**

- Claude Code runs each command of its Bash tool in a process of its own. The documentation says that environment variables do not persist, so one that is set in one call is missing in the next. In the main session, a change of the folder carries over if the command succeeds and ends inside the project. In a subagent it never does.

## What we observed

**Four commands that failed in one case.** Reviews in this repository found commands in documents that worked in one case and failed in another:

| Finding | The case in which the command failed |
|---|---|
| [Pull request 85](https://github.com/vasapolrittideah/wongchon/pull/85#discussion_r5064493909) | A branch that was only on GitHub and had never been fetched |
| [Pull request 182](https://github.com/vasapolrittideah/wongchon/pull/182#discussion_r5085051594) | A new file in an untracked or ignored folder |
| [Pull request 240](https://github.com/vasapolrittideah/wongchon/pull/240#discussion_r5098912401) | A project of the type `node`, which the same file gave as an example |
| [Pull request 240](https://github.com/vasapolrittideah/wongchon/pull/240#discussion_r5098972778) | Commands that ran in separate calls, where a variable is lost |

On 2026-12-30 we ran the old commands of the first, second and fourth again in temporary repositories, and they failed as the reviews say. We did not run the third again. A variable that we set in one call of the Bash tool was missing in the next.

**A trial of the rule for them.** On the same day, new agents applied two versions of the rule on [commands in a text](../../../conventions/evidence.md#commands-in-a-text) to these four old texts. Two agents tried each version. They listed the cases, ran nothing, and were not told about the findings.

- With both versions, all four agents were led to `node` and to the lost variable. None was led to the branch that was only on GitHub, or to the new file in a folder. All four named the branch as a problem outside the rule.
- The first version counted every value in the file. For the third text, the two agents listed 12 and 8 points, and only some were the same.
- The second version counts only the two places that the rule names now. For the same text, the agents listed 4 and 3 points, and the only difference was one that the first agent was unsure about. For the second text, both listed the same 8 cases.
- The two agents used 194,061 tokens together for the first version and 186,398 for the second.
- We counted the points from lists that we wrote from the reports of the agents. After the second trial, we added two kinds of things that are not cases and a sentence on runs that cover several cases, because the agents had asked about them. After the review of the pull request, we added a sentence on which commands the rule covers. Nobody has tried the text again since.

## Limits of the evidence

- The skills are advice, not measurements. We ran none of them.
- The text of `/verify` comes from a copy that others made of an older version. The current text can differ.
- We found no controlled test of `/verify`, of a project skill for verifying, or of using the product compared with only running tests, with a current Claude model. None of the results covers Opus 5.6, Sonnet 5.6 or Fable 5.2.
- We found nothing measured about evidence for documents or settings, apart from our own trial.
- Our trial has four texts and two agents for each version. The author of the rule chose the texts and compared the lists, and the rule was written after the four findings. It shows that the rule can be understood, not how many mistakes it prevents. Why the authors missed the four cases is not known.
- The advice of Cherny and the Claude Code team is their own experience with their own product, without a measurement. pstack's authors report that `create-verification-skill` worked in four real repositories, but we found no comparison with work done without it.
- OverclaimBench was built to provoke wrong claims, and is about reviews. The Microsoft study has 18 runs of one task. WatchPoint has 66 tasks. Most of the studies build new apps and do not make a small change to an existing one.
- The papers are on arXiv, and we read them only in part.

## Sources

Read on 2026-12-29 by a research subagent. The documentation of the Bash tool was read on 2026-12-30 by another one. The parts on pstack's skills for verifying and on Cherny's thread were read on 2026-12-26 and 2026-12-27, the thread without signing in, so we did not see the replies from other people. The author agent checked the documentation and the changelog of Claude Code, the skills of pstack and superpowers, the definition of done of agent-skills, the numbers of WatchPoint and of Anthropic's build, and the abstracts of all the studies except the numbers that are not in them.

- Claude Code: [skills](https://code.claude.com/docs/en/skills#run-and-verify-your-app), [the skills that a scheduled prompt cannot start](https://code.claude.com/docs/en/scheduled-tasks), [how the team thinks about verification](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/), [changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md) and [a copy of the text of `/verify`](https://github.com/Piebald-AI/claude-code-system-prompts/blob/467bbfc%5E/system-prompts/skill-verify-skill.md)
- Claude Code: [what persists between commands](https://code.claude.com/docs/en/tools-reference#what-persists-between-commands) in the Bash tool
- pstack: [prove it works](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-prove-it-works/SKILL.md), [creating](https://github.com/cursor/plugins/blob/main/pstack/skills/create-verification-skill/SKILL.md) and [maintaining](https://github.com/cursor/plugins/blob/main/pstack/skills/maintain-verification-skill/SKILL.md) a verification skill, and [the authors' test of it](https://github.com/cursor/plugins/pull/150)
- Boris Cherny: [how I use Claude Code today](https://x.com/bcherny/status/2135821781680509089), a thread on X from December 24, 2026, post 4
- agent-skills: [definition of done](https://github.com/addyosmani/agent-skills/blob/main/references/definition-of-done.md) and [test-driven development](https://github.com/addyosmani/agent-skills/blob/main/skills/test-driven-development/SKILL.md)
- superpowers: [verification before completion](https://github.com/obra/superpowers/blob/main/skills/verification-before-completion/SKILL.md)
- OpenHands: [`verify-openhands`](https://github.com/OpenHands/OpenHands/blob/main/.agents/skills/verify-openhands/SKILL.md)
- Anthropic: [harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents), [harness design for long-running apps](https://www.anthropic.com/engineering/harness-design-long-running-apps) and [lessons from skills](https://claude.com/blog/lessons-from-building-claude-code-how-we-use-skills)
- Research: [OverclaimBench](https://arxiv.org/abs/2609.20812), [Spec2Repo](https://arxiv.org/abs/2612.13254), [Building to the Test](https://arxiv.org/abs/2606.28430) by Microsoft, [WatchPoint](https://arxiv.org/abs/2609.26204), [CATTest](https://arxiv.org/abs/2609.00081), [BootstrapAgent](https://arxiv.org/abs/2605.15815), [SkillsBench](https://arxiv.org/abs/2602.12670), [the study of `AGENTS.md` files](https://arxiv.org/abs/2602.11988) and [the study of outdated files](https://arxiv.org/abs/2610.30571)

## Used by

- The rules for [evidence](../../../conventions/evidence.md)
- The row on `/verify` in [ADR-0001](../../decisions/0001-adapt-the-two-ai-native-sdlc-articles.md#verify-and-evals)
- The notes for steps 4.5 and 6.2 in [ROADMAP.md](../../../ROADMAP.md)
