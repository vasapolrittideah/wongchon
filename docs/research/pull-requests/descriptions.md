# Pull request descriptions

Which sections a pull request description has, how to name risks and report the results of checks, what studies found about descriptions, which tools check them, and how often descriptions here broke our own format.

## What the sources say

**Sections**

- Google, the Linux kernel and GitHub Docs agree on the content: why the change is needed and what changes. Google adds shortcomings, and the kernel adds trade-offs. None of them sets fixed headings.
- We read 26 templates from well-known projects. Reason or change appears in 19, a linked issue in 10, testing in 9, a checklist in 8 and reviewer notes in 4.
- uv has only Summary and Test Plan. pstack uses Why, What changed, Scope, Tradeoffs, Blast Radius and Verification, in under 40 lines, and drops empty headings.
- Google and Warp both say to check the text again after the code changes.
- Sources disagree on repeating the issue. The kernel and Google want a description that makes sense alone. Warp says to link and not repeat.

**The name "Risks"**

- `Risk` and `Risks` are far more common in templates than `Side effects`, `Blast radius` or `Affected areas`.
- Google's style guide advises against "blast radius".
- In 30 dd-trace-py pull requests, 10 Risks sections opened with "Low" and 3 were blank. In 30 Hudi pull requests, about two thirds of Impact sections led with benefits.

**Results of checks**

- cli/cli asks only for actions performed and results observed, and for `Not tested` with a reason. It bans pasted CI results.
- OpenHands' verification report uses a fixed word for each result and lists problems first.
- In test tools, "skip" has several meanings. "Not tested" needs no knowledge of testing terms.
- WCAG says colour must not be the only signal, and warns that an emoji's name may not match its intended meaning.
- GitHub counts checkboxes as tasks, so an unticked box looks like unfinished work.

**Research**

| Study | Finding |
|---|---|
| 80,000 pull requests | Most effects of a description were negligible. Developers most valued purpose, reason and issue link |
| 23,247 agent pull requests | 1.7% had descriptions that badly mismatched the code. Of these, 28.3% were accepted, against 80.0% |
| 435 agent work reports | 37.24% had at least one untrue claim, most often overstated success |
| Templates in 524 projects | No lasting link between templates and the time to resolve a pull request |

**Tools that check a description**

- [Conventional PR](https://github.com/Namchee/conventional-pr) checks that the text is not empty and links to an issue. Drafts and bots pass by default.
- [nearform's check for linked issues](https://github.com/nearform-actions/github-action-check-linked-issues) lets a pull request without an issue pass by the label `no-issue` or by the name of its branch.
- [Espressif's rules for Danger](https://github.com/espressif/shared-github-dangerjs/blob/master/docs/rules/rulePrDescription.md) warn about a short description.

## What we observed

On 2026-12-30, a script read all 113 merged pull requests of this repository, with the 308 versions of their descriptions that GitHub had kept. The limit for Summary was three sentences then. None came from a bot.

| Part of our format | Pull requests that broke it in some version | Still broken after the merge |
|---|---|---|
| `Closes` on the first line, also when the work needed no issue | 6 | 5 |
| The required sections, no others, in the right order | 0 | 0 |
| Each result under Verification starts with `FAILED:`, `NOT TESTED:` or `PASSED:` | 2 | 2 |
| Summary has at most three sentences | 15 | 7 |

- We read the seven summaries that stayed too long. Each has more than three sentences, so the count was right.
- 78 summaries had exactly three sentences, 28 had two and 7 had more.
- Summaries with two sentences had 27.4 words in each on average, those with three 24.4, and those with four 21.3. This fits the guess that the limit led to longer sentences, but does not prove it.
- With a limit of five, two pull requests broke it in some version, and one of them after the merge. With a limit of four, it was the same two.
- The number in the name of the branch fitted the `Closes` line in the last version, or both were missing, in all 113.

## Limits of the evidence

- The research is mostly observational. We read several papers only as abstracts.
- The templates and pull requests were picked by hand, so they show that a format is in use, not how common it is.
- We found no study that compares heading names, or formats for check results.
- We found only small projects that start each line with a result word. Our three words and their order are our own design.
- We found no study of whether reviewers skip long descriptions, and no source for a number of sentences.
- The search for tools was short. We found none that checks fixed headings in a fixed order.

## Sources

Read on 2026-12-25 by research subagents, and the tools that check a description on 2026-12-30.

- Guides: [Google](https://github.com/google/eng-practices/blob/master/review/developer/cl-descriptions.md), [the Linux kernel](https://github.com/torvalds/linux/blob/master/Documentation/process/submitting-patches.rst), [GitHub Docs](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/getting-started/helping-others-review-your-changes)
- Agent tools: [pstack](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/opening-a-pr.md), [Warp](https://github.com/warpdotdev/common-skills/blob/main/.agents/skills/write-pr-description/SKILL.md), [OpenHands' verification report](https://github.com/OpenHands/OpenHands/blob/main/.agents/skills/verify-openhands/references/report.md)
- Templates: [cli/cli](https://github.com/cli/cli/blob/trunk/.github/PULL_REQUEST_TEMPLATE.md), [uv](https://github.com/astral-sh/uv), [Ruff](https://github.com/astral-sh/ruff/blob/main/.github/PULL_REQUEST_TEMPLATE.md), [dd-trace-py](https://github.com/DataDog/dd-trace-py/blob/HEAD/.github/PULL_REQUEST_TEMPLATE.md), [Hudi](https://github.com/apache/hudi/blob/HEAD/.github/PULL_REQUEST_TEMPLATE.md), [Kibana](https://github.com/elastic/kibana/blob/HEAD/.github/PULL_REQUEST_TEMPLATE.md)
- Research: [description elements and outcomes](https://arxiv.org/abs/2602.14611), [descriptions that mismatch the code](https://arxiv.org/abs/2601.04886), [untrue claims in agent reports](https://arxiv.org/abs/2611.25760), [templates](https://yuyue.github.io/res/paper/template-TSE2022.pdf)
- Words and signals: [Google's word list](https://developers.google.com/style/word-list), [TAP 14](https://testanything.org/tap-version-14-specification.html), [WCAG on colour](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html), [WCAG H86](https://www.w3.org/WAI/WCAG22/Techniques/html/H86.html)

## Used by

- The [check of descriptions](../../../COMMANDS.md#the-description-of-a-pull-request) in `COMMANDS.md`
- The description rules in [conventions/pull-requests.md](../../../conventions/pull-requests.md#description)
- The [pull request template](../../../.github/pull_request_template.md)
