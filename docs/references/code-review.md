# Code review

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

## Limits of the evidence

- We read most pages through a tool that summarises them, and some papers only in part.
- No source sets a number of rounds for code review. Two is our own number.
- We found no study of the least a human must read, and none that compares comment labels.
- Conventional Comments does not say how long the first line may be. Keeping it to one sentence, and the rest short, is our own rule.
- We found no source on merging a pull request with failed or missing checks. That rule is our own design, and so are the two lines that end a comment.
- The documentation does not say whether `/code-review` sees the conversation in the desktop app, or whether it reads the linked issue.

## Sources

Read on 2026-12-25 by research subagents.

- GitHub: [approving a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/approving-a-pull-request-with-required-reviews), [protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches), [Copilot's limits](https://docs.github.com/en/copilot/concepts/agents/cloud-agent/risks-and-mitigations), [Copilot code review](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/request-a-code-review/use-code-review)
- Anthropic: [best practices for Claude Code](https://code.claude.com/docs/en/best-practices), [local review](https://code.claude.com/docs/en/code-review-local), [customising reviews](https://code.claude.com/docs/en/code-review-customize.md), [securing source code](https://claude.com/resources/articles/using-llms-to-secure-source-code), [the AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook)
- Practice: [Google on what to look for](https://google.github.io/eng-practices/review/reviewer/looking-for.html) and [in what order](https://google.github.io/eng-practices/review/reviewer/navigate.html), [Conventional Comments](https://conventionalcomments.org/), [GitLab](https://docs.gitlab.com/development/code_review/), [OpenAI](https://openai.com/index/harness-engineering/), [pstack](https://github.com/cursor/plugins)
- Research: [judging one's own output](https://arxiv.org/html/2603.04582v1), [humans and agents finding defects](https://arxiv.org/html/2610.13668v1), [AI comments acted on](https://arxiv.org/html/2508.18771v2), [the experiment with 29 people](https://arxiv.org/html/2411.11401v3), [one developer reviewing and merging](https://arxiv.org/abs/2607.14037)

## Used by

- The [review rules](../../conventions/pull-requests.md#review) in `conventions/pull-requests.md`
- [REVIEW.md](../../REVIEW.md)
- [Who merges](../../conventions/merging.md#who-merges) in `conventions/merging.md`
