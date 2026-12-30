# Misreported results of studies

How often people and models report something that a source does not say, whether writing down the place in the source or a quote prevents this or makes checking faster, and what we saw in our own research files. Which sources agents choose is in [agents/research-sources.md](research-sources.md), and why models guess is in [agents/guessing-and-uncertainty.md](guessing-and-uncertainty.md).

## What the sources say

**How often it happens**

- A meta-analysis of medical papers looked at statements that cite another paper. Of these, 16.9% did not fit the cited paper, over 46 studies, and 8.0% were major errors, over 36 studies (section "Percentages and time trends", Table 1). The rate did not improve over the years (Figure 2).
- In a test of ten models, summaries of scientific texts were about twice as likely as the abstracts of the same papers to contain a generalised conclusion, which is one without the limits of the study, for all models together (section 2.1, Table 1). Claude 2, Claude 3.5 Sonnet and Claude 3.7 Sonnet did not differ significantly from the abstracts (Table 1).
- In the same test, a prompt that asked for accuracy made such conclusions about twice as likely as a simple prompt, for all models together. Claude 3.5 Sonnet, the only Claude model that got this prompt, went the other way: 24% of its summaries had such a conclusion, against 31% with the simple prompt and 20% of the abstracts themselves (section 2.2, Table 2).

**Whether a place or a quote prevents it**

- A trial with 26 pairs of people who copied data from papers for medical reviews found no gain. With a tool that links each item to its place in the paper, 17% of the items were wrong. With the same method without the tool, it was 16%, a difference that could be chance. The tool took 20 minutes longer for each paper (abstract).
- When models without extra training wrote an answer and its citations in one step, the answers were mostly less correct than without citations. In one model that added the citations afterwards, they stayed the same. Two models that the authors trained to cite were more correct than the same models trained without citations, on all five datasets (LongCite, sections 2.4 and 4.2.1, Tables 3 and 4).
- In a test with 222 medical questions, 98.0% of the claims of Claude Opus 5 had an exact quote from the source, but the quotes fully supported only 37.1% of the claims, and 97.7% at least in part. Over the 14 models, full support went from 13.2% to 78.3% (Table 1). A prompt that asked for a quote that supports every point of the claim raised full support for 13 of the 14 models, Claude Opus 5 among them (appendix A.17, Table 15).
- The Cochrane Handbook, a guide to medical reviews, asks authors to record where in a report they found something, and to quote the source where a judgement is needed (section 5.4.3). It names no study that shows an effect.

**Whether it makes checking faster**

- In a test with 60 people who looked for a wrong number in a text, showing the source of each value cut the time by about 20%, from 2.50 to 1.98 minutes. They found the errors equally often (section 4.2, Table 7).
- In a test with 162 people who judged answers about articles, three relevant passages took 33.0 seconds for each answer and the whole article 45.8 seconds. Accuracy did not differ significantly. An explanation by a model was fastest, but people then noticed fewer wrong answers (section 4, Table 3 and Figure 3).

## What we observed

**Earlier reviews.** On 2026-12-30, the pull requests of this repository had 117 labelled review findings on files in `docs/research/` and its earlier folder `docs/references/`. One agent sorted them and counted 25 about a wrong report of a study:

| What was wrong | Findings | Example |
|---|---|---|
| The number was right, but not what it counts | 9 | [#149](https://github.com/vasapolrittideah/wongchon/pull/149#discussion_r5073149963): the result of one of two sets of problems, given for the whole study |
| Another result of the same study was left out, and it changes the meaning | 9 | [#147](https://github.com/vasapolrittideah/wongchon/pull/147#discussion_r5072600882): the best of three results, given as the only one |
| The number itself | 4 | [#172](https://github.com/vasapolrittideah/wongchon/pull/172#discussion_r5083155901): a number from an older version of the paper |
| A conclusion that the study does not support | 3 | [#75](https://github.com/vasapolrittideah/wongchon/pull/75#discussion_r5064140142): a cause that the study never tested |

- In [#140](https://github.com/vasapolrittideah/wongchon/pull/140#discussion_r5071778231) and [#149](https://github.com/vasapolrittideah/wongchon/pull/149#discussion_r5073149963), the abstract or the introduction of the paper gives a short form that is easy to misread. The section with the results gives the whole one.
- In [#205](https://github.com/vasapolrittideah/wongchon/pull/205#discussion_r5093671246), a number was wrong twice although its place, Table 6, was known. The study counts the flaws that got past the review in more than one way, and its text does not always say which one it uses.

**Checking with and without places.** Two new agents with Claude Opus 5.6 checked the same ten statements about five papers. Five of the statements were the wrong ones from [issue #207](https://github.com/vasapolrittideah/wongchon/issues/207). Both agents found all five. The one with only links used 121,122 tokens, and the one that also got the places used 125,729.

**Looking up places afterwards.** Another agent looked up the place of each result in [weakened-and-wrong-tests.md](weakened-and-wrong-tests.md), a file that had passed a review. It also compared what each number counts. It used 139,308 tokens for 14 rows from 7 sources. Every number was right, but five statements were broader than the source, which are now in [issue #209](https://github.com/vasapolrittideah/wongchon/issues/209).

**A file written with the rules.** The first version of this file named a place for every result, and the author had compared each one with the source. The first review of [pull request #210](https://github.com/vasapolrittideah/wongchon/pull/210) still found three results that were wrong in this way: one gave the change of another measure, and two left out results from the same table or section that change the meaning. The second review found two more in sentences that were changed or added after the first: one said wrongly what a percentage counts, and one left out a second value that the study gives.

**Length.** Places beside 11 statements in `weakened-and-wrong-tests.md` added 131 characters, or 1.6%. Places in the Sources section would have added 265, because each number is repeated there.

## Limits of the evidence

- Of the trial with the 26 pairs we read only the abstract. It tested people and a tool, not agents and a written rule.
- The meta-analysis covers medicine only. Its authors advise against relying on the exact numbers, because the studies differ a lot.
- The test of ten models used older ones. The newest Claude model in it was Claude 3.7 Sonnet.
- We found no test of a place or a quote for agents that write research notes, and none that shows that naming what a number counts helps.
- Our own trials ran once each, and nobody checked how the 25 findings were sorted. Some fit two kinds, such as the two from #205. The agent that looked up the places was also told to compare what the numbers count, so its result does not show that the places alone helped.

## Sources

Read on 2026-12-30 by a research subagent. The author agent compared each result here with the source at the place that the text names.

- People: [the meta-analysis of citations](https://pmc.ncbi.nlm.nih.gov/articles/PMC12285159/), [the trial with 26 pairs](https://pubmed.ncbi.nlm.nih.gov/31302205/) and the [Cochrane Handbook, chapter 5](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-05)
- Models: [too general summaries](https://pmc.ncbi.nlm.nih.gov/articles/PMC12042776/), [LongCite](https://arxiv.org/html/2409.02897v3) and [quotes for medical claims](https://arxiv.org/pdf/2609.15964v3)
- Checking by people: [the source of each value](https://arxiv.org/html/2311.09188v2) and [passages or the whole article](https://arxiv.org/html/2603.11393v1)

## Used by

- The rules for [results of studies](../../../conventions/study-results.md)
- The bullet on these results in [REVIEW.md](../../../REVIEW.md#evidence)
- The note for step 6.2 in [ROADMAP.md](../../../ROADMAP.md)
