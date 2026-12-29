# What helps in a spec

Which contents and forms of a spec help an agent build the right thing or help a person find mistakes before the build, how well models mark what is unclear, and what is known about length, fixed sentence forms, options that were not chosen and risks.

## What the sources say

**Contents that change the result**

- In the study closest to our case, 72 people built small Python tasks with a language model. A light template with fixed sections cut the failures in hidden tests by 8.7%. A spec that also had to name what must always hold, what must not happen, edge cases, tie-breaking rules and errors cut them by 47.2%. The second result was not significant after correcting for several tests (p = 0.205).
- In the same study, functional requirements (2.80 times the odds), things that must always hold and things that must not happen (2.62 times each) went most clearly with passing the tests. Acceptance criteria went with failing them. The authors think that they were used more in harder tasks.
- People without such a spec overestimated how correct the code was by about 23 percentage points.
- When information was taken out of 700 issues, the success of an agent fell from 43.8% to 23.7%.
- On small functions, contradictions did the most harm. They lowered accuracy by up to 40%, ambiguous text by 25% to 30% and missing text by 20% to 25%. In a later test, ambiguous text cost 7.2 points on average.
- One author compared an ordinary prompt with a contract that had objective, limits and criteria. All 64 runs passed, so the contract could not show a better result. It gave reviewers better evidence in 22 of 30 pairs, as judged by models, and cost 13% more tokens.
- In 72 tasks at Meta, specs with intent, main decisions and requirements were better for building a change again than the descriptions that people had written, 5.06 against 4.23 of 6. These specs were made from the finished code.

**Length and detail**

- For models, the results conflict. More detail helped on two sets of tasks. On another set, whose descriptions already had constraints and examples, taking detail out made almost no difference on average, and sometimes helped because a misleading word was gone.
- In interviews with 10 developers, six skimmed plans or limited their time for them. One would read at most a page.

**Fixed sentence forms**

- In a pilot with five models, specs in the form Given, When, Then passed 6.8% fewer tests on average than plain sentences. They did better in 14 of 30 combinations.

**Marking what is unclear**

- When models are asked whether a requirement is ambiguous, they find most of the unclear ones but also flag many clear ones. They seldom name the exact place.
- Without being told to, agents often go on although information is missing. How strongly the prompt asks them to check changes this a lot, and differently for each model.
- For finding the assumptions in code that a model has written, the best strict score was 0.66 of 1. In an early test, a prompt with a fixed structure did better than a plain request for a list, 0.59 against 0.41.
- Sixteen developers compared the normal plan mode of Claude Code or Codex with plans that show each assumption with its evidence, each decision with the option not chosen, and the checks. They felt better able to judge the assumptions, 3.81 against 3.13 of 5. The review took 18.0 minutes instead of 8.2, and a quiz showed no better understanding. The study tests all these parts together.

**Options that were not chosen, and risks**

- We found no study that tests whether writing down such options keeps an agent from trying them again, and none that looks at a section for risks alone.
- In the comparison with 64 runs, a section on remaining risks appeared only when the format asked for it. Whether it was useful was not measured.

## Limits of the evidence

- No study that we found tests a spec that one person accepts before an agent builds from it. The study of plan review is the closest for the person, and the one with 72 people for the contents.
- The study with 72 people used small tasks in one language. Its odds show what goes together, not what causes what.
- Most tests of models use small functions or fixed sets of bugs, often with models that are older than those we use.
- Several of the papers are preprints. We read the abstract, the main results and the limits of each, not every page.
- We found no study that isolates the reason for the work, that compares marking a concern in a document with asking in chat, or that measures how many mistakes people find in specs of different lengths.
- We found no comparison of EARS, a fixed sentence form for requirements, or of user stories with plain sentences for coding agents.

## Sources

Read on 2026-12-29 by a research subagent. The author agent checked every number above against the text of the papers.

- Contents: [how explicit a spec is, with 72 people](https://arxiv.org/abs/2611.20195), [issues with missing information](https://arxiv.org/abs/2604.14624), [ambiguous, contradictory and incomplete tasks](https://arxiv.org/abs/2507.20439), [contracts for delegated work](https://arxiv.org/abs/2606.17099) and [specs made from finished code at Meta](https://arxiv.org/abs/2607.09900)
- Detail: [prompts from short to detailed](https://arxiv.org/abs/2508.03678) and [less specified prompts](https://arxiv.org/abs/2604.24712)
- Forms: [structured specs](https://arxiv.org/abs/2605.02455)
- What is unclear: [ambiguous requirements](https://arxiv.org/abs/2604.21505), [agents that ask](https://arxiv.org/abs/2502.13069), [assumptions in code](https://arxiv.org/abs/2607.22898) and [Waypoint, on reviewing plans](https://arxiv.org/abs/2611.36197)

The sections of published formats are in [documents/intent-and-spec-formats.md](intent-and-spec-formats.md). When an agent asks is in [agents/when-to-ask.md](../agents/when-to-ask.md).

## Used by

- [conventions/work-documents.md](../../../conventions/work-documents.md#what-they-contain): what `intent.md` and `spec.md` contain
