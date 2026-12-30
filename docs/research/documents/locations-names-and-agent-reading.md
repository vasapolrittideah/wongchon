# Project documents

Where a project keeps documents such as `AGENTS.md`, the README, a glossary, an architecture file and its principles, how it names them, where instructions for one kind of work go, and what is known about how agents read them.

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

**Files for principles**

- Boris Cherny, who created Claude Code, has started to try keeping the principles behind each product in the repository, in `docs/PRODUCT.md`, `docs/DESIGN.md` and `docs/SECURITY.md`. The purpose is to share them between the team and Claude, so that Claude does things the team's way.
- Cherny finds descriptions of security threats especially useful. Without them, Claude can assume the worst and be too careful.
- GitHub uses the name `SECURITY.md` for something else: instructions on how to report a vulnerability. It looks for the file in `.github/`, the root and `docs/`, in that order. `docs/SECURITY.md` would therefore be shown as the reporting instructions if the other two places have none.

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

- One study found that context files brought no general gain in success, although agents did follow them. Its numbers are in [agents/rules-and-strong-models.md](../agents/rules-and-strong-models.md#what-the-sources-say). The authors advise including only what the repository does not already say.
- Claude loads a file at the start only if it is `CLAUDE.md`, or `AGENTS.md` when there is no `CLAUDE.md`, or is imported by one of them, or if it is in `.claude/rules/` and [names no `paths`](../agents/where-claude-code-finds-rules.md#what-the-sources-say). Other files are read when needed, wherever they are.

**Where to put instructions for one kind of work**

- Claude Code's documentation says that `CLAUDE.md` is for what the agent needs in every session. It advises moving a procedure with several steps to a skill, or to a rule that loads only with matching files. An imported file loads at the start too, so it saves nothing.
- Vercel tested ways to give an agent facts about Next.js 16. With an index of 8 KB in `AGENTS.md` that pointed to files, it passed all the tests. With a skill it passed 53%, as with no documentation, and in 56% of the cases it never used the skill. With an instruction to use the skill it passed 79%.
- In a study with GPT-5.4, one flat file of instructions passed 42.0% of the runs. A short main file with links to the details passed 46.1%, with the same content.

**Plugins**

- `docs/` does not clash with a Claude Code plugin's own folders.
- A `CLAUDE.md` at a plugin's root is not loaded and fails strict validation.

## Limits of the evidence

- We found no measurement of whether agents find documents better at the root or in a folder.
- We did not test lowercase names for agent files on Linux.
- Cherny calls the files for principles an experiment and gives no results. The thread does not show what the files contain.
- That GitHub would show `docs/SECURITY.md` as the reporting instructions follows from its general rule on folders. We did not test it.
- We found no test of whether agents open a file that `AGENTS.md` tells them to read before a kind of work, compared with the same rule written in `AGENTS.md`. Vercel tested facts, not rules for working, and sells products around Next.js. We did not find the name of the model in its article.
- In the study with GPT-5.4, the 95% interval of the difference reaches 6.0 points to each side, so it includes no difference at all.
- Nobody appears to have tested a glossary file inside a coding agent. The 2026 test of formats has one author and was not peer reviewed.
- The purpose of OpenAI's `docs/references/` is inferred from its file names.
- The study of context files used only Python projects, with one run for each agent.

## Sources

Read on 2026-12-24 by a research subagent. The page on Claude Code's memory and the study of context files were read on 2026-12-26. The sources on files for principles were read on 2026-12-27, and those on where to put instructions on 2026-12-28. We checked the claims of both against the original pages. Boris Cherny's thread was read on X without signing in, so we did not see the replies from other people.

- [AGENTS.md](https://agents.md/)
- [How Claude remembers your project](https://code.claude.com/docs/en/memory)
- [About the repository README file](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes)
- [Setting guidelines for repository contributors](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/setting-guidelines-for-repository-contributors)
- [Default community health files](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file), on `SECURITY.md`
- [How I use Claude Code today](https://x.com/bcherny/status/2135821781680509089), a thread on X by Boris Cherny from December 24, 2026, post 8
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
- [AGENTS.md outperforms skills in our agent evals](https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals), by Vercel
- [SkillJuror](https://arxiv.org/html/2606.11543), the study with GPT-5.4
- Repositories counted: [agent-skills](https://github.com/addyosmani/agent-skills), [spec-kit](https://github.com/github/spec-kit), [OpenSpec](https://github.com/Fission-AI/OpenSpec), [BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) and [superpowers](https://github.com/obra/superpowers)

## Used by

- The document rules in [AGENTS.md](../../../AGENTS.md)
- The place of [conventions/agent-workflow.md](../../../conventions/agent-workflow.md)
- [GLOSSARY.md](../../../GLOSSARY.md)
- The list of documents created when needed, and the notes for steps 4.5 and 5.5, in [ROADMAP.md](../../../ROADMAP.md)
