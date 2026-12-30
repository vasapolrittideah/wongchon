# Technology choices of agents and later changes

How coding agents choose a language, a library or a service when nobody names one, how much such choices vary, how often the chosen version or package is a bad one, what it costs to change a technology later, and whether the structure of the code matters to an agent.

## What the sources say

**Agents favour what is popular or their own**

- In a study with eight models, the models started new projects for which Python is a poor fit. Python was still the most used language in 58% of the cases, and Rust was never used.
- In a benchmark, six of ten models from companies with a platform of their own favoured that platform. The effect was up to 18.8 points in plain code generation and up to 39.2 points when the model worked as an agent. In the strongest case, 90.3% of the later files that had nothing to do with the first choice followed it too.

**The choice changes with the model**

- Amplifying, a company that sells benchmarks, asked Claude Code 2,430 open questions such as "what should I use?" in four small projects. For database access in JavaScript, Claude Sonnet 4.5 chose Prisma in 79% of its picks and Claude Opus 4.6 in none. The language and the framework were already fixed.
- When it repeated a similar test in December 2026, the most frequent pick of at least one agent had changed in 9 of 12 categories within nine months.

**What they recommend is not what they use**

- In the study with eight models, no task on languages showed a significant link between the ranking that a model gave and the language that it then used. For new projects, the models contradicted their own recommendation in 83% of the cases. When the model ranked the languages in the same conversation first, its first choice became the most used one in 11 of 15 cases.

**Whether they ask**

- In Ambig-SWE, models worked without asking unless the prompt encouraged them to. Answers to their questions improved the results on unclear tasks by up to 74%.
- In the questions by Amplifying, 136 of 2,430 answers asked something back.

**Versions and packages**

- In a study with ten models, 36.7% to 55.7% of the tasks in which a model named versions had at least one with a known vulnerability. In 72% to 91% of these cases, it was public before the model's training ended.
- Among 117,062 changes to dependencies in pull requests, agents chose a version with a known vulnerability in 2.46% of the cases and people in 1.64%.
- In a study of 2024, 19.7% of the packages that 16 models named did not exist.

**What a later change costs**

- We found no study that compares the cost of changing the language, the framework, the database, the hosting and the folders.
- In a study of JavaScript frameworks, moving to another one took at least as long as the old one had been in use, in every project that it looked at.
- In SWE Refactor Bench, agents had to move whole repositories to another stack. Of 520 runs, 5.4% passed all stages. The average score was 31.4 of 100 for build tools and 5.6 for languages. The authors do not claim that this ranks how hard such changes are in general.
- In RepoMod-Bench, agents rewrote programs in another language. They passed 91.3% of the tests for projects under 10,000 lines and 15.3% for projects over 50,000 lines.
- The author of Bun reports that Claude moved 535,496 lines from Zig to Rust in 11 days, for about $165,000 at API prices and with 19 known regressions. A large set of tests that did not depend on the language helped. Anthropic owns Bun.

**Structure of the code**

- In 660 runs with Claude Code, cleaner code did not change how many tasks were solved. It used 7% to 8% fewer tokens, and the agent went back to the same files 34% less often. SonarSource, which sells a tool for clean code, made the study.
- In a benchmark on keeping code easy to maintain, agents did worst at respecting the direction of dependencies (4.3% passed) and at splitting responsibilities (15.2%). Of all results, 13.3% passed the tests but failed the check of the structure.
- In Java projects that started to use agents, the number of structural problems did not change measurably (+1.1%, p = 0.82), while the code grew by 12.8%.
- A position paper names the problem "vibe architecting": the wording of a prompt decides the structure of a system, and nobody records the decision. Its example is three small programs, each made once.

**Several options or one**

- In a study of 356 decisions by managers, those with several options succeeded in 70% of the cases and the others in 56%. It is from 1999 and not about software.

## Limits of the evidence

- We found no study of how often an agent tells the person which stack it chose, and none that compares a project with an approved stack with one without it.
- We found no study that tests whether a structure that is stated at the start helps an agent.
- We found no measured cost of changing the folders or the hosting later.
- Most of the papers are preprints, and many tested models that are older than those we use. Amplifying, SonarSource and the author of Bun report on their own field or product.
- For the study of JavaScript frameworks we read only the abstract.
- The study of managers shows what goes together, not what causes what.
- That a small project is cheap to change follows from one benchmark. No study tests from which size a stack needs a decision.

## Sources

Read on 2026-12-29 by a research subagent. The author agent checked every number above against the text of the original pages, except the study of managers.

- Choices: [preferences for libraries and languages](https://arxiv.org/html/2503.17181v2), [models that favour their provider](https://arxiv.org/html/2605.28515), Amplifying's [report on Claude Code](https://amplifying.ai/research/claude-code-picks/report) and [its repeat in December 2026](https://amplifying.ai/research/codex-vs-claude-code-december-2026), and [Ambig-SWE](https://arxiv.org/html/2502.13069v3)
- Versions and packages: [vulnerable versions](https://arxiv.org/html/2605.06279), [dependencies in pull requests](https://arxiv.org/html/2601.00205v2) and [invented packages](https://arxiv.org/html/2406.10279v3)
- Later changes: [JavaScript frameworks](https://eld.bl.uk/catalog/100152793327_0x000001), [SWE Refactor Bench](https://arxiv.org/html/2608.23564), [RepoMod-Bench](https://arxiv.org/html/2602.22518) and [Bun in Rust](https://bun.com/blog/bun-in-rust)
- Structure: [clean code and agents](https://arxiv.org/html/2605.20049), [keeping code easy to maintain](https://arxiv.org/html/2603.27745), [structural problems after agents arrive](https://arxiv.org/html/2606.13298) and [architecture without architects](https://arxiv.org/html/2604.04990v1)
- Options: [decisions by managers](https://cebma.org/assets/Uploads/Nutt-1999-gecomprimeerd.pdf)

How processes settle a stack is in [documents/tech-stack-and-structure-proposals.md](../documents/tech-stack-and-structure-proposals.md). How agents deal with unclear requests in general is in [agents/when-to-ask.md](when-to-ask.md).

## Used by

- [conventions/tech-stack.md](../../../conventions/tech-stack.md): how a project proposes its tech stack and code structure
- The note on the tech stack for Step 6.2 in [ROADMAP.md](../../../ROADMAP.md)
