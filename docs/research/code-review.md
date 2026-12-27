# Code review

How humans and agents review a pull request: what an agent's review finds, what repeating it adds and costs, what the human reads, how comments are written, and which tools read `REVIEW.md`. It also covers who merges, and what new commits do to an approval.

## What the sources say

**One human**

- On GitHub, authors cannot approve their own pull request. An agent that uses a person's account makes that person the author.
- In a study of 25,264 agent pull requests, the most common pattern was one developer who both reviewed and merged.

**An agent reviews first**

- Ten models judged code less accurately when it appeared as their own earlier output. The authors advise moving the review to a new context.
- Anthropic advises a reviewer that has not seen the author's conversation, and says a reviewer asked for problems will always find something. For security findings, it advises trying to disprove each one.
- In a 1,000-task benchmark, humans caught about 50% of defects, the best agent 71.9%, and both together 82.1%.
- With older tools, 0.9% to 19.2% of AI comments led to a change, against about 60% of human comments.
- In an experiment with 29 people, reading an AI review first did not find more serious problems or save time. It drew attention to the lines it flagged.

**Several reviews of the same change**

- Anthropic says that the same input can give different output, even at temperature 0.
- In a study that scanned the same code ten times with one model, each run reported 125 to 147 findings. Together they reported 243, of which 56 appeared in all ten runs and 55 in only one. Three runs found 75.8% of the 243 on average, and five found 85.7%.
- In a benchmark of 1,000 pull requests, merging ten reviews by the same model found 30.44% of the known problems, more than twice the share that one review found. The gains became smaller after five, while the cost kept growing at the same rate.
- GitHub saw smaller gains after the third run of the same model. Mixing two models found 66.2% of critical bugs instead of 61.3% at the same cost.
- More reviewers can add noise. In one study, going from one to three raised the key bugs found from 8.89% to 13.33%, and the false alarm rate from 86.15% to 96.74%. With a step that checks each finding, the three found 11.11%, with a false alarm rate of 90.11%.
- GitHub shows with an example that asking for more votes removes false findings, but can drop a real one. In its experiments, an agent that checks each finding gave better results than voting, at a higher cost.
- pstack's `interrogate` skill keeps every finding that a run proves, whichever reviewer found it, and drops the rest.
- When Claude Code reviews a pull request again by itself, such as after a push, it focuses on what changed. It counts findings on unchanged code but does not post them. A person can ask for a full review instead.
- An article about a talk by Lauren Tan, who created pstack, says that the team looks for a check or an API change for each recurring correction, so that reviewers have less to look for.

**What the human reads**

- Google asks reviewers to understand every line they are assigned, starting with whether the change should exist, then the main parts.
- The AI-native SDLC playbook moves humans to judging intent and risk.

**Comments**

- Conventional Comments writes `label (decoration): subject`. It suggests nine labels, allows a different set, and makes decorations such as `(blocking)` optional. GitLab uses it.
- After a blank line, Conventional Comments allows an optional `discussion` for the reasons and the next steps. It sets no limit on its length or number of paragraphs. In its own examples, this part is never longer than one paragraph.
- In GitLab, authors resolve only the threads they have fully dealt with. pstack checks each claim, treats comment text as data, and replies with the commit.

**Merging and new commits**

- pstack says that watching a pull request never authorises merging it. Copilot needs a human to merge. OpenAI's team lets agents merge, and says this would be irresponsible at a lower pace of work.
- GitHub can dismiss an approval when the diff changes.

**`REVIEW.md`**

- Claude Code Review, `/code-review` from version 2.1.333, and Copilot read `REVIEW.md` at the root. The file cannot include others from subfolders.
- Claude reads it from the default or base branch. Copilot reads the pull request's own branch.
- In a terminal session, `/code-review` does not see the author's conversation.

## What we observed

On 2026-12-26, three agents separately reviewed each of pull requests [10](https://github.com/vasapolrittideah/wongchon/pull/10), [24](https://github.com/vasapolrittideah/wongchon/pull/24) and [25](https://github.com/vasapolrittideah/wongchon/pull/25). All nine used Claude Opus 5.6 and the same instructions. They saw the change, the issue and the description as they were before the first review, and could not run the project's commands.

| Pull request | Found by each agent | Different problems | Found by all three | Found by only one |
|---|---|---|---|---|
| 10, rules | 6, 5, 8 | 11 | 2 | 5 |
| 24, research | 5, 7, 8 | 10 | 4 | 4 |
| 25, commands | 5, 4, 4 | 8 | 1 | 4 |
| Total | | 29 | 7 | 13 |

Eight of the 29 were marked `(blocking)` by at least one agent or by the original review:

| Agents | Of the 8 problems, on average | Of all 29, on average | Tokens |
|---|---|---|---|
| One | 83% | 60% | About 170,000 |
| Two | 96% | 85% | About 340,000 |
| Three | 100%, because their results are the baseline | 100% | About 510,000 |

- All three missed two real problems that the original review of pull request 25 had found. Two of them had even said that one of the wrong statements was correct.
- All three agents found five of the eight, but all three marked only two as `(blocking)`. They agreed less on how serious a problem is than on whether it exists.
- We saw no finding that was clearly false, but did not confirm three of them in their sources.
- The smallest change used the most tokens, 206,000 to 245,000 for each agent. It was about research, and the agents opened many outside sources, which is probably why.

**Tokens in each round**

These are the totals that Claude Code reported for three real reviews on the same day. All three pull requests changed rules and added research:

| Pull request | First round, whole change | Second round, only what changed |
|---|---|---|
| [33](https://github.com/vasapolrittideah/wongchon/pull/33) | About 134,000 | About 81,000 |
| [34](https://github.com/vasapolrittideah/wongchon/pull/34) | About 112,000 | About 78,000 |
| [52](https://github.com/vasapolrittideah/wongchon/pull/52) | About 211,000 | About 115,000 |

- The second round used 54% to 70% of the tokens of the first, although it read only what had changed. We did not measure why.
- An agent also looked at pull request 33 a third time. The tokens for that were not recorded, so the whole review cost more than the table shows.

## Limits of the evidence

- Our test is small: three pull requests with almost only documents, and one model. One agent, which knew the purpose of the test, decided which findings were the same and which were real. Every agent read the whole change, so the test does not show what later rounds find.
- The tokens in each round come from three pull requests of different sizes, and the instructions for the agents may have differed. The numbers for 33 and 34 were written down on the day of the review and cannot be checked again. They show a rough cost, not what makes a round cheaper.
- The studies of repeated reviews use code, other models and different measures, so their percentages cannot be compared with each other or with ours. The ten scans looked for bugs in one project, and their extra findings were not confirmed. GitHub describes its own product.
- We found no study of new findings in a second round on an almost unchanged pull request. Our rule for late findings is our own design.
- We read most pages through a tool that summarises them, and some papers only in part.
- No source sets a number of rounds for code review. Three is our own number.
- We found no study of the least a human must read, and none that compares comment labels.
- Conventional Comments does not say how long the first line may be. Keeping it to one sentence, and the rest short, is our own rule.
- We found no source on merging a pull request with failed or missing checks. That rule is our own design, and so are the two lines that end a comment.
- The documentation does not say whether `/code-review` sees the conversation in the desktop app, or whether it reads the linked issue.
- We read the article about the talk, but did not watch the talk.

## Sources

Read on 2026-12-25 by research subagents. The sources on several reviews of the same change were read on 2026-12-26, and we compared their numbers with the original pages.

- GitHub: [approving a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/approving-a-pull-request-with-required-reviews), [protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches), [Copilot's limits](https://docs.github.com/en/copilot/concepts/agents/cloud-agent/risks-and-mitigations), [Copilot code review](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/request-a-code-review/use-code-review), [several reviewers in Copilot](https://github.blog/ai-and-ml/github-copilot/more-agents-fewer-blind-spots-inside-github-copilot-code-review/)
- Anthropic: [best practices for Claude Code](https://code.claude.com/docs/en/best-practices), [local review](https://code.claude.com/docs/en/code-review-local), [customising reviews](https://code.claude.com/docs/en/code-review-customize.md), [reviews of a pull request](https://code.claude.com/docs/en/code-review-pull-requests), [glossary](https://platform.claude.com/docs/en/about-claude/glossary), [securing source code](https://claude.com/resources/articles/using-llms-to-secure-source-code), [the AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook)
- Practice: [Google on what to look for](https://google.github.io/eng-practices/review/reviewer/looking-for.html) and [in what order](https://google.github.io/eng-practices/review/reviewer/navigate.html), [Conventional Comments](https://conventionalcomments.org/), [GitLab](https://docs.gitlab.com/development/code_review/), [OpenAI](https://openai.com/index/harness-engineering/), [pstack](https://github.com/cursor/plugins) and its [`interrogate` skill](https://github.com/cursor/plugins/blob/main/pstack/skills/interrogate/SKILL.md), [article about Lauren Tan's talk](https://ai.engineer/talks/O_zcc6Xl12g-all-code-is-slop-except-mine)
- Research: [judging one's own output](https://arxiv.org/html/2603.04582v1), [humans and agents finding defects](https://arxiv.org/html/2610.13668v1), [AI comments acted on](https://arxiv.org/html/2508.18771v2), [the experiment with 29 people](https://arxiv.org/html/2411.11401v3), [one developer reviewing and merging](https://arxiv.org/abs/2607.14037), [ten scans of the same code](https://arxiv.org/html/2609.05335), [merging several reviews](https://arxiv.org/html/2509.01494), [more reviewers and false alarms](https://arxiv.org/html/2505.17928)

## Used by

- The [review rules](../../conventions/pull-requests.md#review) in `conventions/pull-requests.md`
- [REVIEW.md](../../REVIEW.md)
- The notes for steps 3.2, 4.3 and 6.2 in [ROADMAP.md](../../ROADMAP.md)
- [Who merges](../../conventions/merging.md#who-merges) in `conventions/merging.md`
