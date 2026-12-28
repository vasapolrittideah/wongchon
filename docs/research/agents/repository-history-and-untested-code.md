# Repository history and untested code

Whether an agent does better when it knows the history of the code that it changes, how to get from a line of code to its pull request and issue, and what to do before changing code that has no tests. Which tests to run after a change is in [agents/tests-and-regressions.md](tests-and-regressions.md).

## What the sources say

**History that fits the change can help**

- HAFixAgent puts information from the commit that `git blame` names into the prompt of an agent that fixes bugs. With DeepSeek-V3.2-Exp, it fixed 522 of 854 Java bugs without history, and 530, 536 and 545 with three ways of adding it. On 501 Python bugs it fixed 272 without and 374 to 377 with history.
- RepoMem gives an agent past commits, their linked issues and summaries of files. The right file was among its first five in 76.5% of the cases, against 71.6% for the best earlier method. With patches by GPT-4o, 40.4% of the problems were solved, against 37.0%.
- FixedBench has 200 tasks in which the code is already right. Five models still made changes that nobody needed in 35% to 65% of the cases. Among the runs that rightly changed nothing, 63.8% had looked at the Git history, against 31.4% of the others.

**An agent that chooses the history by itself may gain nothing**

- SWE-ContextBench gave an agent records of earlier tasks. On 99 tasks it solved 26.3% with no record. With the right record it solved 27.3%, and with a summary of it 34.3%. When it chose by itself, it solved 26.3% with full records and 22.2% with summaries, which is four tasks fewer than with none. A task cost $0.79 on average without records, and $0.98 and $0.91 when the agent chose.

**What published workflows advise**

| Source | Before a change | On history |
|---|---|---|
| agent-skills | Read the files to change and their tests | `git blame` belongs to the checks before simplifying code. Whoever cannot answer them is "not ready to simplify" |
| pstack | Trace the affected part of the system | A skill named `why` reads the commits and pull requests behind the code. The steps for fixing a bug use it. Those for a feature do not mention it |
| superpowers | | Look at recent commits when debugging |

**From a line to its issue**

- `git blame` follows a file that was renamed. It needs `-C` to follow lines that were moved from another file. It says nothing about lines that were deleted.
- GitHub's API lists the merged pull request that brought a commit into the default branch: `repos/{owner}/{repo}/commits/{sha}/pulls`.
- A keyword such as `Closes #42` in the description links a pull request to an issue only if the pull request targets the default branch. A keyword in a commit message closes the issue but does not link the pull request.
- `gh search issues` shows at most 30 results unless told otherwise, and can show only closed issues.

**Code without tests**

- Michael Feathers calls a test that records what the code does now a characterization test: run it with a made-up expected value, then put the real result in its place. It documents what the system does, not what someone wishes it did. If nobody has found out that a behaviour is a bug, Feathers often finds it good to keep its test.
- The adoption guide of agent-skills wants such tests before any change to untested old code, only where a change is planned. pstack wants one before the structure of untested code changes, and does not accept a type check or a linter instead.
- Such a test can protect a fault. Claude Haiku 4.5 wrote tests for 145 pull requests of three Python projects, into which researchers had put faults. Depending on the project, 8% to 17% of the tests confirmed the fault as right, and 2.4% to 4.8% revealed it. After several later commits, 83% to 91% of the tests that confirmed a fault still did.

## What we observed

On 2026-12-28 we followed lines of this repository to their issues with `git blame -w -C` and the API.

- It worked for lines that came from a pull request with an issue, and took three commands for each.
- For a block that had moved from `conventions/merging.md` to `conventions/repository-settings.md`, `git blame` without `-C` stopped at the move. With `-C` it named the commit that wrote the block.
- The first pull request here has no issue, so the search ended at its description.
- An agent that had not seen our conversation followed the same rules for one line of a script. It had to go past a commit that rewrote the script in another language, and then found the issue behind the original. The reason for that line was not in the issue, but in a comment above it.

## Limits of the evidence

- We found no study with the Claude 5 family on history, and none that measures reading the existing tests before a change.
- We found no study that compares agents that write characterization tests before a change with agents that do not. The advice is experience.
- The lines that HAFixAgent looked up came from the known fix. An agent at work does not have that.
- The records in SWE-ContextBench are what an agent did in earlier tasks, not issues or pull requests.
- The number for history in FixedBench shows only that the two occur together. The last commit there was the fix itself, which makes history more useful than usual.
- The study of faults used artificial faults and one small model. Its authors say that stronger models may find more of them, but expect the effect to stay.
- Most tasks are bug fixes in open source projects, not changes to a feature. The studies are on arXiv, and we did not check whether any was peer reviewed.
- We did not try `gh search issues` in a Claude Code cloud session.

## Sources

Read on 2026-12-28 by a research subagent. The author agent checked the claims above against the text of the original pages.

- Studies: [HAFixAgent](https://arxiv.org/html/2511.01047v3), [RepoMem](https://arxiv.org/html/2510.01003), [FixedBench](https://arxiv.org/html/2605.07769), [SWE-ContextBench](https://arxiv.org/html/2602.08316v3) and [the risks of generated regression tests](https://arxiv.org/html/2610.11835)
- [Characterization testing](https://michaelfeathers.silvrback.com/characterization-testing), by Michael Feathers
- agent-skills at commit `702dac3`: [`context-engineering`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/context-engineering/SKILL.md), [`code-simplification`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/code-simplification/SKILL.md) and the [adoption guide](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/docs/adoption-guide.md)
- pstack: [`why`](https://github.com/cursor/plugins/blob/main/pstack/skills/why/SKILL.md) and the steps for [a feature](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/feature.md), [a bug](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/bug-fix.md) and [refactoring](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/refactoring.md)
- superpowers: [`systematic-debugging`](https://github.com/obra/superpowers/blob/main/skills/systematic-debugging/SKILL.md)
- Documentation: [`git blame`](https://git-scm.com/docs/git-blame), [pull requests of a commit](https://docs.github.com/en/rest/commits/commits#list-pull-requests-associated-with-a-commit), [linking a pull request to an issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue) and [`gh search issues`](https://cli.github.com/manual/gh_search_issues)

## Used by

- [Reading before a change](../../../conventions/agent-workflow.md#reading-before-a-change) and [behaviour that no test covers](../../../conventions/agent-workflow.md#behaviour-that-no-test-covers) in `conventions/agent-workflow.md`
- The notes for step 6.2 in [ROADMAP.md](../../../ROADMAP.md)
