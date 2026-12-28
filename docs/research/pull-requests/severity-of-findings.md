# Severity of review findings

How guides and tools decide which review findings are serious enough to block a merge, how well people and models agree on how serious a problem is, and how agents applied our own criteria. What a review finds and costs is in [pull-requests/code-review.md](code-review.md), and the risk of a whole change is in [pull-requests/risk-levels.md](risk-levels.md).

## What the sources say

**How a serious finding is defined**

| Source | What makes a finding serious | What it does |
|---|---|---|
| Cloudflare's AI review | The consequence: a critical finding will cause an outage or can be exploited, and a warning is a measurable regression or a concrete risk | A critical finding or a risk to production blocks the merge. One warning in a change that is otherwise clean does not |
| Codex | Urgency, from P0 to P3 | It also gives a verdict on the whole change, which ignores style, typos and documentation |
| Claude Code Review | A bug that should be fixed before the merge | The example `REVIEW.md` in its documentation names consequences, such as leaked data, and also kinds of finding. Style is never more than a small remark |
| Google | Left to the reviewer, who approves a change that improves the code as a whole | A remark marked `Nit` is minor |
| Conventional Comments | Not defined. It says only what `(blocking)` does | A blocking comment is resolved before the change is accepted |

- The documentation of Claude Code Review says that its default fits production code, and that a repository of documents might want a much narrower definition. It also allows treating every broken rule in `CLAUDE.md` as serious.

**How well people agree**

- In three open-source projects, people often gave duplicate reports of the same bug different severities. This was so in 28.9% of the groups of duplicates in OpenOffice, 36.6% in Mozilla and 50.8% in Eclipse. The authors checked 437 of these groups by hand, and 95% were about the same problem.
- People who rate vulnerabilities also change their own rating later. See [how well raters agree](risk-levels.md#what-the-sources-say).

**How well a model agrees with itself**

- In a study of models as judges, three runs of one model answered a yes-or-no question about summaries. The agreement, where 1 is perfect and 0.8 counts as good, was 0.33 for Llama 3.1, 0.63 for DeepSeek-R1 and 0.79 for Qwen 3.
- Ten examples in the prompt, reasoning step by step, or both did not raise it.

## What we observed

**Where the agents disagreed**

In [our test of 2026-12-26](code-review.md#what-we-observed), three agents reviewed each of three pull requests. An agent or the original review marked eight problems `(blocking)`. On 2026-12-28 we compared them with the five cases in the `REVIEW.md` of that time. B is blocking, n is non-blocking, and – is not found. The last column is our own reading, except where it says that an agent wrote it:

| Problem | Pull request | Original review | Three agents | Where the case left doubt |
|---|---|---|---|---|
| An agent takes over an issue that is in review or closed | 10 | B | B B B | None |
| The name of a research file does not cover its content | 24 | B | B B B | None |
| An agent sets `In review` for a draft | 10 | B | B B n | Unclear |
| A study is summarised wrongly | 24 | B | B B n | Is it wrong if it is partly right? |
| "We found no evidence", but there is some | 24 | B | – B n | Is it wrong or only incomplete? |
| A file says that all claims were checked, but some were not | 24 | – | B n B | Unclear |
| A command stops when an agent runs it | 25 | – | – – B | Is it wrong if the error message says what to do? An agent wrote this |
| The same rule is written in two files | 25 | B | n n – | Does a broken rule block if nothing goes wrong yet? An agent wrote this |

The cases named kinds of problem, but not how bad one has to be. At least one agent added a limit of its own. It wrote that the repeated rule breaks a written rule and could block, but that it did not mark it so because the copies agreed. Another called its `(blocking)` label for the command a judgement, because the error message names the fix. For the other four problems, the agents gave no reason for the label that differed.

**Sorting the problems with other criteria**

On 2026-12-28, nine new agents with Claude Opus 5.6 sorted 18 problems from the same test: these eight, and ten that nobody had marked `(blocking)`. They read a short description of each problem, not the pull requests. Three agents used each set of criteria:

- **Old:** the five cases of that time.
- **Clarified:** the same five cases, with the wording that is now in [REVIEW.md](../../../REVIEW.md#comments), but without "unless it fits a case above", which was added after the test.
- **Consequence only:** the acceptance criteria are not met, someone would do, get or decide something wrong, or an answer is needed before the merge. A broken rule alone does not block.

| Criteria | Problems on which all three agreed | Blocking, of 18 | Blocking, of the eight |
|---|---|---|---|
| Old | 18 | 14 | 8 |
| Clarified | 18 | 11 | 8 |
| Consequence only | 17 | 7 or 8 | 4 or 5 |

- Agents that only sorted already agreed with the old criteria. The test therefore does not show that the clarified ones make agents agree more.
- Read literally, the old criteria blocked six of the ten smaller problems, such as an old entry in a "Used by" list. The clarified ones block three of them.
- Each agent used about 65,000 tokens, most of them probably for the instructions that every agent loads.

**What the label changed**

Up to 2026-12-28, 55 pull requests here had 270 labelled review comments on a line or a file, 83 of them blocking and 187 non-blocking. The author agent fixed or answered almost all of both. Of the non-blocking ones, two led to no change, two were left for later and one had no reply. A wrong label has therefore probably cost little so far.

## Limits of the evidence

- We found no study of whether people or models agree on `(blocking)` and `(non-blocking)` in code review, and none that shows that other wording makes several runs of one model agree on severity.
- The study of models as judges is about summaries, not code review, and used other models than ours.
- The companies describe their own tools. None says how consistent its severity labels are.
- Our sorting is small: 18 problems, almost all in documents, and one model. The agent that wrote the criteria also wrote the descriptions, so they can favour an answer. Agents that sort a list may behave differently from agents in a whole review.
- We compared the labels only with each other, not with the decision of a person.
- We counted the replies to comments by the words they start with, and read only the ones that did not say `Fixed`.

## Sources

Read on 2026-12-28. A research subagent found the pages, and the agent that wrote this file checked each claim against the text of the original pages.

- Tools: [Cloudflare](https://blog.cloudflare.com/ai-code-review/), [the review prompt of Codex](https://github.com/openai/codex/blob/main/codex-rs/prompts/templates/review/rubric.md), and Claude Code Review on [severity levels](https://code.claude.com/docs/en/code-review-pull-requests) and [customising reviews](https://code.claude.com/docs/en/code-review-customize)
- Guides: Google on [the standard of code review](https://google.github.io/eng-practices/review/reviewer/standard.html) and [review comments](https://google.github.io/eng-practices/review/reviewer/comments.html), and [Conventional Comments](https://conventionalcomments.org/)
- Studies: [severity in duplicate bug reports](https://sail.cs.queensu.ca/data/pdfs/EMSE2015_OnTheUnreliabilityOfBugSeverityData.pdf) and [models that judge the same text several times](https://arxiv.org/html/2510.27106)

## Used by

- The [criteria for blocking comments](../../../REVIEW.md#comments) in `REVIEW.md`
- The note for step 6.2 in [ROADMAP.md](../../../ROADMAP.md)
