# Recurring mistakes

How tools and teams notice that the same kind of mistake comes back in several sessions or pull requests, how many times it must happen before they act, what is known about rules made from review comments, and how to search old review comments on GitHub. How a single lesson reaches the documents of a project is in [agents/progress-notes-and-lasting-lessons.md](progress-notes-and-lasting-lessons.md).

## What the sources say

**How it is noticed**

| Source | What it looks at | When | Who approves the result |
|---|---|---|---|
| pstack, `/correct` | Recent commits, reverts, review comments and files with instructions, sorted into kinds of mistakes | When a person starts it | Only an exception to a check needs a person. Each new check must fail on a real mistake from the past |
| BMAD-METHOD, retrospective | Session logs, reviews, history and existing checks. Every item names its source | When a person starts it | The person, who sees each change first |
| Qodo, Rule Miner | Old pull requests, with the comments that led to a change | By itself | An admin, or nobody, which is the default for new customers |
| Cursor, Bugbot | Reactions, replies and comments by people | On each merged pull request | Nobody. A rule is first tried on new pull requests |

- Anthropic's playbook puts a correction into `CLAUDE.md` when a review flags a mistake for the second time. It does not say how the reviewer knows that it is the second time.
- pstack changes the architecture first, then types or a lint rule, then a test. Text for agents comes last.
- We found nothing on mistakes that come back across pull requests in superpowers and agent-skills.

**How many times**

- Claude Code's documentation, the playbook and pstack act when something has happened twice.
- We found no study that compares two with any other number.

**Rules made from review comments**

- In one company, 464 rules made from review comments were in use while an agent reviewed. 44.2% were never named by a review comment, and 20.3% led to a recorded change in the code. In 12 of the rules, 38 of 56 parts had conditions that the source comment did not have, and 16 had no source that could be found.
- In one project, no mistake came back after a rule against it was added, in 74 chances for nine kinds of mistakes. There was no group for comparison.
- GitHub reports that pull requests by its agent were merged in 90% of the cases with stored memories and in 83% without.
- In one study, random rules helped an agent as much as chosen ones, and up to 50 rules did no visible harm.

**Searching review comments on GitHub**

- The REST API lists the comments on lines of all pull requests of a repository, at most 100 for each request. It has no filter for text. `since` looks at the last update.
- GitHub's search has `in:comments`. The documentation does not say whether that covers comments on lines.

## What we observed

On 2026-12-29 we looked for repeated findings in this repository, which then had 348 comments on lines that started a thread, in 69 pull requests:

- **One kind had come back five times without a proposal for a check.** In pull requests #24, #104, #131, #140, #165 and #175, a review found that "Used by" in a research file was incomplete or wrong. No issue proposes a check for it.
- **Reading everything is expensive.** The first lines alone are about 71,000 characters, which we guess is 18,000 tokens.
- **A list filtered by a word was exact.** One command found those six and nothing else, in about six seconds and with little text.
- **GitHub's search was less exact.** It does find comments on lines, but `"used by"` returned 11 pull requests with `gh search prs`, because it also matches replies and ordinary sentences.
- 34 other findings are comments on the main page of a pull request, which the list of comments on lines leaves out.

## Limits of the evidence

- We found no study in which an agent searches old review comments during each task, or that compares this with a schedule or a person who starts it.
- A search by word misses the same kind of mistake in other words. We did not measure how often.
- The numbers of GitHub and Cursor are their own. The study of 464 rules and the one with 74 chances each cover one organisation, and their authors built the system.
- The study of random rules used one model on bugs in Python. Its difference from no rules was not significant for any single set.
- What we observed is one repository, almost all documents, on one day.

## Sources

Read on 2026-12-29 by a research subagent. The author agent then compared the claims above with the pages.

- Tools: [pstack `/correct`](https://github.com/cursor/plugins/blob/21a2ea88a5d73022a8f8079f6a710399e343113b/pstack/skills/correct/SKILL.md), [BMAD-METHOD retrospective](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/method/bmad-retrospective/workflow.md), [Qodo Rule Miner](https://docs.qodo.ai/governance/rule-enforcement/rule-miner) and [Cursor Bugbot](https://cursor.com/blog/bugbot-learning)
- Anthropic: [the AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook) and [Claude Code: memory](https://code.claude.com/docs/en/memory)
- Research: [464 rules from review comments](https://arxiv.org/html/2611.25918), [rules after corrections in one project](https://arxiv.org/html/2607.13091) and [random and chosen rules](https://arxiv.org/html/2604.11088)
- [GitHub on memory for its agent](https://blog.github.com/ai-and-ml/github-copilot/building-an-agentic-memory-system-for-github-copilot/)
- GitHub: [REST API for review comments](https://docs.github.com/en/rest/pulls/comments) and [searching issues and pull requests](https://docs.github.com/en/search-github/searching-on-github/searching-issues-and-pull-requests)

## Used by

- [Finding out whether a problem has come back](../../../REVIEW.md#finding-out-whether-a-problem-has-come-back) in `REVIEW.md`
- The notes on "Used by" for Step 5.2 and on the search for Step 6.2 in [ROADMAP.md](../../../ROADMAP.md)
