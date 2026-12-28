# Spec: criteria for blocking findings

For [issue #139](https://github.com/vasapolrittideah/wongchon/issues/139). The question is whether the five cases in [REVIEW.md](../../../REVIEW.md#comments) that make a finding `(blocking)` need to be clearer.

## What we found

### Where agents disagreed

In [the test of 2026-12-26](../../research/pull-requests/code-review.md#what-we-observed), three agents reviewed each of three pull requests. Eight problems were marked `(blocking)` by an agent or by the original review. Here, B is blocking, n is non-blocking, and – is not found. The original review is in the second column.

| Problem | Original | Agents | Case that fits | Where the case leaves doubt |
|---|---|---|---|---|
| The agent takes over an issue that is in review or closed | B | B B B | The change is wrong | None |
| The name of a research file does not cover its content | B | B B B | It breaks a rule | None |
| The agent sets `In review` for a draft | B | B B n | The change is wrong | The agent gave no reason |
| A study is summarised wrongly | B | B B n | The change is wrong | Is it wrong if it is partly right? |
| "We found no evidence" on advisors, but there is some | B | – B n | The change is wrong | Is it wrong or only incomplete? |
| A command stops when an agent runs it | – | – – B | The change is wrong | Is it wrong if the error message says what to do? The agent called its label "a judgement" |
| A file says that all claims were checked, but some were not | – | B n B | The change is wrong, or the description does not match | The agent gave no reason |
| The same rule is written in two files | B | n n – | It breaks a rule | Does a broken rule block if nothing goes wrong yet? One agent wrote that it could block, but that the copies agree today |

The cases name kinds of problem, but not how bad one has to be. Some agents then added a limit of their own.

### Sorting the problems again

On 2026-12-28, nine new agents sorted 18 problems from the same test: these eight, and ten that every agent that found them had marked `(non-blocking)`. Three used the criteria of today, three used option B and three used option C. They saw a short description of each problem, not the pull requests.

| Criteria | All three agents agreed | Blocking, of 18 | Blocking, of the eight |
|---|---|---|---|
| Today | 18 of 18 | 14 | 8 |
| Option B | 18 of 18 | 11 | 8 |
| Option C | 17 of 18 | 7 or 8 | 4 or 5 |

- **Agents that only sort agree already, with the criteria of today.** So this test does not show that new criteria make them agree more.
- **Read literally, the criteria of today block much more than reviewers did.** They block six of the ten problems that no reviewer had blocked, such as an old entry in a "Used by" list.

### What the label changes in practice

Up to 2026-12-28, 55 pull requests here had 270 labelled review comments on a line or a file: 83 blocking and 187 non-blocking. The author agent fixed or answered almost all of both. Of the non-blocking ones, two led to no change, two were left for later and one has no reply. So a wrong label has probably cost little so far. It matters more for what is left after the third round, because only a blocking problem must be settled before the merge.

### What outside sources say

A research subagent read these, and the build checks them again before they go into `docs/research/`.

- People also disagree about how serious a problem is. Between duplicate reports of one bug, the severity differed in [29% to 51% of cases](https://sail.cs.queensu.ca/data/pdfs/EMSE2015_OnTheUnreliabilityOfBugSeverityData.pdf).
- [Cloudflare](https://blog.cloudflare.com/ai-code-review/), [Codex](https://github.com/openai/codex/blob/main/codex-rs/prompts/templates/review/rubric.md) and the [example in Claude Code's documentation](https://code.claude.com/docs/en/code-review-customize) define a serious finding at least partly by its consequence.
- We found no study that shows that other wording makes several runs of one model agree on severity. In [one test](https://arxiv.org/html/2510.27106), examples did not help.

## Options

| | Option | For | Against |
|---|---|---|---|
| A | Change nothing | Costs nothing. The evidence does not require a change | The doubt stays, and small problems block if an agent reads the cases literally |
| B | Keep the five cases and say where two of them end | Answers the questions in the first table. All eight problems block, and three small ones no longer do | About 45 more words in each review. No proof that real reviews will agree more |
| C | Block only by consequence | The shortest list | A broken rule no longer blocks. Drops three or four of the eight. The only option on which agents disagreed |

**Recommended: B.** It removes the doubt that we saw, at a small cost, and does not loosen the rules.

## Requirements for option B

In `REVIEW.md`, the second and third case become:

> - the change is unsafe, damages data, or is wrong: someone who relies on it would do, get or decide something wrong, even if they could notice it and recover
> - it breaks a written rule of this project, even if nothing goes wrong yet

After "Use `(non-blocking)` for everything else.", this is added:

> Something that is right but incomplete, unclear or out of date elsewhere is `(non-blocking)`.

This is the wording that was tested. The other cases and the rest of the section stay the same.

- `docs/research/pull-requests/` gets a file on how serious findings are defined and how well people and models agree on it, with our two results above and their limits.
- `ROADMAP.md` has no note left for this decision. Step 3.2 is done, and the current step is 3.3. The note for Step 6.2 asks the trial to compare the labels of real reviews too.
- No decision record, because the wording is easy to change back.

## Limits

- The sorting is small: one model, 18 problems, three agents for each set of criteria. The agent that wrote the options also wrote the descriptions, so they can favour an answer.
- It does not show what an agent does during a whole review. Repeating the reviews would, for about 1.5 million tokens, estimated from about 170,000 for each of nine reviews.
- The 18 are almost only problems in documents, not in code.
