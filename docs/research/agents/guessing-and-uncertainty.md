# Guessing and uncertainty

Why a model guesses when it does not know something, and what helps it say so.

## What the sources say

**Why models guess**

- OpenAI says that usual training and tests reward a guess more than an admission of uncertainty. A wrong guess costs no more than leaving the answer out, and a lucky one scores.
- In its example from a test of factual questions, two models were right about equally often, 22% and 24% of the time. The one that declined 52% of the questions was wrong 26% of the time. The one that declined 1% was wrong 75% of the time.
- It also says that some questions cannot be answered at all, however capable the model is, and that a model can avoid a false answer by declining.

**Whether newer models guess less**

- It differs by model and by measure. Anthropic's own audit found that Claude Mythos 5.1 hallucinates less than its earlier models.
- Claude Sonnet 5.5 answered more factual questions correctly than Claude Sonnet 5 without looking anything up, but also gave slightly more wrong answers. Weighing right answers against wrong ones, it scored better than Sonnet 5 but below the other Claude models tested.

**What helps**

- Anthropic advises telling Claude that it may say "I don't know", and says that this can greatly reduce false information.
- It also advises giving a source for each claim, then looking for a quote that supports the claim and withdrawing the claim if there is none.
- It says that these techniques do not remove the problem, and that critical information still needs checking.
- OpenAI says that its models should show uncertainty or ask, rather than give confident information that may be wrong.

## Limits of the evidence

- Both companies describe their own models, and Anthropic's advice comes without numbers.
- OpenAI's example compares only two models on one test of short factual questions. They differ in more than how often they decline.
- We found no test of a written rule like ours, in `AGENTS.md` or a similar file, and none about software work.
- A source does not prevent a mistake. In [our test of repeated reviews](../pull-requests/code-review.md#what-we-observed), two agents said that a wrong statement about a tool was correct. Both reported that they had checked it against the tool's documentation and source.
- We read OpenAI's article, not the paper behind it. We read Anthropic's summaries of its tests, not the full reports.

## Sources

Read on 2026-12-26. A research subagent read the first and the third, and we compared this file with the text of all three pages.

- Anthropic: [reducing hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) and [summaries of its model reports](https://www.anthropic.com/transparency)
- OpenAI: [why language models hallucinate](https://openai.com/index/why-language-models-hallucinate/)

## Used by

- The rule on what to do without an answer in [AGENTS.md](../../../AGENTS.md#how-to-work)
- The rules on evidence in [REVIEW.md](../../../REVIEW.md#evidence)
