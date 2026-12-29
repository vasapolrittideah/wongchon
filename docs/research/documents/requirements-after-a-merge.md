# Requirements after a merge

Where the requirements of a feature live once its first version is merged, how an agent reads them in a later session, how often specs go out of date, and what an out-of-date document does to an agent.

## What the sources say

**The Claude Code team**

- Anthropic's article on where to start with an AI-native SDLC says that this team plans more in pull requests and prototypes and less in design documents. In the same column of its table, `intent.md` still exists. We found nothing in the article on where requirements live after a release.
- Cat Wu, who leads product for Claude Code, said in a podcast that the team still writes one page for features that are especially unclear.

**Places for the requirements**

| Place | How an agent reaches it | What keeps it correct |
|---|---|---|
| Tests | It searches for them and runs them | A failing test shows a difference. A person decides which side is wrong |
| Issues, pull requests and commits | It searches with `git` or `gh`, if it looks | Nothing. They record one moment |
| A spec for each feature that is always updated, as in OpenSpec | The tool's commands tell it to read the related specs first | Each finished change is merged into the main spec |
| A folder of product specs with an index, as in one team at OpenAI | `AGENTS.md` serves as a table of contents | Linters, CI and an agent that regularly looks for old text |
| The spec of each piece of work, kept or thrown away | Depends on the choice | spec-kit describes four ways and recommends none as the default |

- Birgitta Böckeler separates three levels. A spec-first document is written for one task. A spec-anchored one is kept for later changes to the feature. With spec-as-source, people edit only the spec.
- spec-kit warns that throwing specs away loses the requirements, unless they have another lasting place.
- Asana found that completed specs had no owner, and is moving them to a separate archive.

**How often specs go out of date**

- A study followed specs in 257 repositories that use OpenSpec. In Python and TypeScript, 10.1% of 2,258 scenarios whose test was edited later were judged to contradict the new test. In Java, none were.
- In the same study, 47 scenarios contradicted a later change of the code. In 45 of them, the commit also changed the test, but not the scenario.
- One project with 34 spec documents spent about one to two hours a week on them. Out-of-date specs were still its main problem.
- In a sample of 356 repositories, 23% had a file of instructions for agents that names code that no longer exists.

**What an out-of-date document does to an agent**

- In 40 small projects, the instruction file asked for one convention and the code used another. 90.1% of the choices that Claude Code and Codex CLI made followed the file. One sentence that puts the code first raised the choices that follow the code from 4.2% to 91.4%.
- Another study saw no improvement from a similar sentence, in a small part of its test.
- In a third study, agents noticed a conflict between documents and code in at most 7.54% of the affected runs.

**Whether specs help**

- In 88,052 pull requests, having a specification was not linked to fewer defects. Most of these specifications were links to issues.

## Limits of the evidence

- We found no controlled comparison of a lasting spec, tests and neither, for changes to existing code.
- In the study of OpenSpec, three language models judged the contradictions. After a check by hand, the authors estimate that 61% of the contradictions with tests and 53% of those with code are real.
- The studies of out-of-date text cover instruction files, comments and other documents, not specs of features.
- Most of the studies are preprints, and we did not check whether any was peer reviewed. We read some of them only in part.
- The statement by Cat Wu comes from an unofficial, automatic transcript.
- What teams and tools say about themselves is experience or intended use, not a measured result.

## Sources

Read on 2026-12-27 by a research subagent. The author agent checked the numbers against the text of the studies, and the statements on Asana, OpenAI, spec-kit, OpenSpec and Anthropic's article against the original pages. It did not check the podcast.

- Claude Code team: [the path to an AI-native SDLC](https://claude.com/resources/articles/the-path-to-an-ai-native-sdlc-where-and-how-to-start) and [a podcast with Cat Wu](https://podscripts.co/podcasts/lennys-podcast-product-career-growth/how-anthropics-product-team-moves-faster-than-anyone-else-cat-wu-head-of-product-claude-code)
- Tools and teams: [OpenSpec](https://github.com/Fission-AI/OpenSpec/blob/main/docs/concepts.md), [spec-kit on specs after delivery](https://github.com/github/spec-kit/blob/main/docs/how-to/persisting-specs.md), [OpenAI](https://openai.com/index/harness-engineering/), [Asana](https://asana.com/inside-asana/spec-driven-development) and [Birgitta Böckeler on three levels](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
- Out-of-date specs and files: [spec decay in OpenSpec](https://arxiv.org/abs/2612.40537), [the project with 34 documents](https://arxiv.org/abs/2602.20478) and [instruction files that name missing code](https://arxiv.org/abs/2606.09090)
- Effect on agents: [instruction files against code](https://arxiv.org/abs/2610.30571), [the same old fact in different places](https://arxiv.org/abs/2612.33355) and [documents that do not match the code](https://arxiv.org/abs/2612.33345)
- [Specifications and defects in pull requests](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESEM.2026.84)

## Used by

- Where requirements live, in [ADR-0001](../../decisions/0001-adapt-the-two-ai-native-sdlc-articles.md)
- The rule for a decision record that is replaced, in [AGENTS.md](../../../AGENTS.md#documents)
- The deletion of the documents of [cancelled work](../../../conventions/cancelled-work.md#deleting-the-documents)
- [Before asking for review](../../../conventions/pull-requests.md#before-asking-for-review) in `conventions/pull-requests.md`
