# Project documents

Where a project keeps documents such as `AGENTS.md`, the README, a glossary and an architecture file, how it names them, and what is known about how agents read them. It also covers knowledge kept outside the repository, such as in Claude Code's auto memory.

## What the sources say

**Location**

- `AGENTS.md` belongs at the root. Claude Code reads `CLAUDE.md` from the root or `.claude/`, and it can import `AGENTS.md`.
- GitHub finds the README and contribution rules in `.github/`, the root or `docs/`, in that order.
- We found no tool that looks for a roadmap, a glossary or a list of sources.
- MADR, a format for decision records, uses `docs/decisions/` and has an optional section for outside links.

**Names**

- Capitals are an old Unix habit that makes the first files to read stand out. GitHub also accepts lowercase names for the README and contribution rules.
- Google's style guide recommends lowercase names with hyphens. In five similar repositories, 5 of 288 Markdown files in `docs/` had capitals in their names.
- "References" has no single meaning. A skill's `references/` holds files that an agent loads while working, and OpenAI's example uses `docs/references/` for what look like copies of tool documentation.

**Architecture file**

- It is a short map of the system: the problem it solves, its main parts and how they relate, the rules that are hard to see in the code, and the boundaries between parts.
- Leave out details of each part. Review it a couple of times a year instead of syncing it with every change.
- Its author suggests placing it beside the README, and OpenAI also keeps it at the root.

**Glossary**

- It defines words that an agent would not know or could misread, and lists words to avoid.
- One published agent skill keeps it at the root, updates it as soon as a term is settled, and leaves out implementation details. It limits a definition to one or two sentences and names words to avoid.
- The three published formats we compared (Matt Pocock, OpenSpec and Google) use headings or lists, not tables. Martin Fowler describes entries like those in a dictionary but shows no layout. None of them compares a list with a table.

**Tables and lists for agents**

- In a 2026 test with current models, looking up facts in short text (2,000 to 64,000 tokens) scored 0.98 to 1.00 in every format.
- In the same test, Claude models followed rules about equally well from tables and lists. Gemini 3.5 Flash did clearly worse with tables, by about 13 to 20 points.
- Studies that favour key-value lists over tables mostly used large numeric data, maths, or small or old models.
- For our first six terms, the table and the list were estimated at about the same number of tokens.
- A table row fits on one line, so a text search returns the whole entry. Reconsider the table if entries need several sentences or examples.

**Effect on agents**

- One study found that context files brought no general gain in success, although agents did follow them. Its numbers are in [rules-and-strong-models.md](rules-and-strong-models.md#what-the-sources-say). The authors advise including only what the repository does not already say.
- Claude loads a file at the start only if it is `CLAUDE.md`, or `AGENTS.md` when there is no `CLAUDE.md`, or is imported by one of them. Other files are read when needed, wherever they are.

**Knowledge outside the repository**

- Claude Code's auto memory is a folder in the person's home directory, shared by all worktrees of a repository. The first 200 lines or 25 KB of its index, `MEMORY.md`, load in every session, and the other notes when needed.
- Its documentation puts standards, workflows and architecture in `CLAUDE.md`, which a team shares through version control. Auto memory is for preferences, corrections and facts that the code and the Git history do not show.
- Andrej Karpathy's LLM Wiki is an idea for a personal knowledge base that an agent writes. It has original sources that never change, pages that the agent writes from them, and a file with instructions. An index lists the pages, and a log records what was done.
- The agent adds new sources to the wiki, answers questions from it, and checks it for contradictions, old statements and pages without links. Karpathy says that the index is enough for about 100 sources and hundreds of pages.

**Plugins**

- `docs/` does not clash with a Claude Code plugin's own folders.
- A `CLAUDE.md` at a plugin's root is not loaded and fails strict validation.

## Limits of the evidence

- We found no measurement of whether agents find documents better at the root or in a folder.
- We did not test lowercase names for agent files on Linux.
- Nobody appears to have tested a glossary file inside a coding agent. The 2026 test of formats has one author and was not peer reviewed.
- The purpose of OpenAI's `docs/references/` is inferred from its file names.
- Claude Code's documentation does not say whether auto memory is shared with other people. That it is not is our conclusion from where the folder is.
- We found no study that compares notes in a repository with an agent's own memory. Karpathy gives no measurements.
- The study of context files used only Python projects, with one run for each agent.

## Sources

Read on 2026-12-24 by a research subagent. The pages on memory, the LLM Wiki and the study of context files were read on 2026-12-26.

- [AGENTS.md](https://agents.md/)
- [How Claude remembers your project](https://code.claude.com/docs/en/memory)
- [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f), by Andrej Karpathy
- [About the repository README file](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes)
- [Setting guidelines for repository contributors](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/setting-guidelines-for-repository-contributors)
- [MADR](https://adr.github.io/madr/)
- [Jargon File: README file](http://www.catb.org/jargon/html/R/README-file.html)
- [Filenames and file types](https://developers.google.com/style/filenames)
- [Agent Skills specification](https://agentskills.io/specification)
- [OpenAI: Harness engineering](https://openai.com/index/harness-engineering/)
- [ARCHITECTURE.md](https://matklad.github.io/2021/02/06/ARCHITECTURE.md.html), by matklad
- [Generated Glossary](https://martinfowler.com/bliki/GeneratedGlossary.html), by Martin Fowler
- [Domain modeling skill](https://github.com/mattpocock/skills/blob/main/skills/engineering/domain-modeling/SKILL.md), by Matt Pocock
- [Glossary format](https://github.com/mattpocock/skills/blob/main/skills/engineering/domain-modeling/GLOSSARY-FORMAT.md), by Matt Pocock
- [OpenSpec glossary](https://github.com/Fission-AI/OpenSpec/blob/main/docs/glossary.md)
- [Google word list](https://developers.google.com/style/word-list), read only in part
- [Prompt Design at Scale](https://arxiv.org/abs/2607.19257), the 2026 test of formats
- [Which table format do LLMs understand best?](https://www.improvingagents.com/blog/best-input-data-format-for-llms) and [TabularMath](https://aclanthology.org/2026.findings-acl.759.pdf), on numeric data and maths
- [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988), version 3
- [Plugin manifest reference](https://code.claude.com/docs/en/plugins/manifest-reference), [Add components to a plugin](https://code.claude.com/docs/en/plugins/components) and [Publish and distribute a plugin](https://code.claude.com/docs/en/plugins/publish)
- Repositories counted: [agent-skills](https://github.com/addyosmani/agent-skills), [spec-kit](https://github.com/github/spec-kit), [OpenSpec](https://github.com/Fission-AI/OpenSpec), [BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) and [superpowers](https://github.com/obra/superpowers)

## Used by

- The document rules in [AGENTS.md](../../AGENTS.md)
- [GLOSSARY.md](../../GLOSSARY.md)
- The list of documents created when needed, and the notes for step 5.3, in [ROADMAP.md](../../ROADMAP.md)
