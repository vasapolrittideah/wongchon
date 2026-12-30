# Spec: where an adopter finds Wongchon's rules

This is the spec for [issue #248](https://github.com/vasapolrittideah/wongchon/issues/248). It is not finished: a person settles the open choices one at a time.

## To confirm

These choices of the issue are still open. Each one gets its evidence and a proposal when its turn comes:

1. Where the list of everything that a project gets is kept.
   - **Options:** a document of its own, `docs/project-contents.md` (proposed). A section of `README.md`. The decision record of this issue. A data file that a script reads.
   - **Evidence:** none from outside, because this is about our own documents. Issues #249 to #254 each add to the list, and Step 5.4 of the roadmap uses it for the setup.
   - **If the choice is wrong:** the list moves in one pull request, because no project has it.

## What a person decided

| Question | Chosen | Not chosen | Who and when |
|---|---|---|---|
| Where is the text of the rules for every project? | All of it is in files in the project's repository. The plugin brings them there, and holds what is not a rule text, such as skills and hooks | All of it in the plugin. A part in the repository and a part in the plugin | @vasapolrittideah on 2026-12-31 |
| How are the rules that are only for this repository kept apart from those for every project? | In files of their own. A file that projects get holds nothing that is only for this repository, and Wongchon follows the same text | Markers inside a file and a script that removes the marked parts. Two copies kept by hand | @vasapolrittideah on 2026-12-31 |
| How much of the reasons under "Why" do projects get? | A short reason in the rule file, which helps to apply the rule in cases that it does not name. The rest stays in this repository, and the rule file links to it | All of each reason. No reasons, only a link | @vasapolrittideah on 2026-12-31 |
| Which file of a project holds the instructions that every session needs? | A file of Wongchon's own, `.claude/rules/wongchon.md`. Wongchon neither creates nor changes the project's `AGENTS.md` and `CLAUDE.md`, which hold only what is about the project. If they contradict the rules, the setup shows where, and a person decides | A block between two markers in one of these files. A line in `CLAUDE.md` that imports a file of Wongchon | @vasapolrittideah on 2026-12-31 |
| Which folder of a project holds the rule files that are read when needed? | `.wongchon/` at the root, so that a search of the code does not find the rules. The instructions in `.claude/rules/wongchon.md` point to the files | `wongchon/` at the root. `.claude/wongchon/`. `docs/wongchon/` | @vasapolrittideah on 2026-12-31 |
| Which documents does a project get, and who changes them? | Wongchon has files of its own, and the project's documents belong to the project. The [table under Design](#the-documents-of-a-project) names them. The review criteria are in `.wongchon/REVIEW.md` | Wongchon owns the documents at the root too. `REVIEW-WONGCHON.md` at the root, which `/code-review` would use | @vasapolrittideah on 2026-12-31 |

The evidence is in [agents/where-claude-code-finds-rules.md](../../research/agents/where-claude-code-finds-rules.md) and [tooling/delivering-rules-to-projects.md](../../research/tooling/delivering-rules-to-projects.md).

## Design

### The documents of a project

| Group | Files | Who changes them |
|---|---|---|
| Wongchon's own | `.claude/rules/wongchon.md`, and in `.wongchon/`: `README.md` with a list of the files for people, `GLOSSARY.md` with Wongchon's terms, `REVIEW.md` with the review criteria, and the rule files in `conventions/` | Only an update of Wongchon |
| The project's, from the setup | A short `CONTRIBUTING.md` that links to `.wongchon/README.md`, and `COMMANDS.md` with the project's commands. If one exists, the agent proposes the lines that are missing, and a person decides | The project |
| The project's, only when needed | `AGENTS.md`, `GLOSSARY.md` for its own terms, `ARCHITECTURE.md`, `docs/decisions/` and `docs/active-work/` | The project |
| Not in a project | `ROADMAP.md`, `docs/research/`, `docs/principles.md`, Wongchon's own decision records and `study-results.md` | |

- **Two glossaries.** An agent reads both before it names something. A project does not define a term of Wongchon again. If it means something else, it uses another word.
- **Reviews.** The agent's review opens `.wongchon/REVIEW.md` because the rules say so. `/code-review` and Anthropic's Code Review on GitHub do not know these criteria. No rule asks for either, and [our test](../../research/agents/where-claude-code-finds-rules.md#what-we-observed) found that only a file at the root changes that. A later version can add one.

### What is only for this repository

This is a first inventory. It comes from a search of the 34 files with rules for words such as `ROADMAP`, `docs/research/`, `scripts/` and "this repository", and not from reading each of them in full. The full table by file and section follows once the choices above are made.

| Kind | Where |
|---|---|
| A whole file | `conventions/study-results.md` |
| Sections and bullets | In `AGENTS.md`: the introduction, the lines on the roadmap, the principles and research under "Read before you start", and the bullets on `docs/research/`, `docs/decisions/` and `ROADMAP.md` under Documents. The introduction of `CONTRIBUTING.md`. The terms Phase and Step in `GLOSSARY.md` |
| Single lines in rules for every project | On the roadmap in `issues.md`, `labels.md`, `production-problems.md` and `quality-bar.md`. On `docs/research/` in `issues.md`, `pull-requests.md` and `REVIEW.md`. On this repository being public in `secrets.md` |
| Facts that each project fills in | The commit scopes in `commits.md`. [Issue #249](https://github.com/vasapolrittideah/wongchon/issues/249) decides their place |
| Tools and scripts | Most of `COMMANDS.md`. [Issue #252](https://github.com/vasapolrittideah/wongchon/issues/252) decides which of them projects get |

### Short reasons

On 2026-12-31, the 34 files had 59 reasons with about 24,500 tokens, counted as a third of their characters. The median had about 320 tokens and the longest about 2,000. In the eight files that an agent usually reads for one issue, they were about 9,100 of 62,500 tokens. Which eight files these are is a guess.

In [one study](../../research/agents/rules-and-strong-models.md#what-the-sources-say), a reason next to a rule made the weaker model follow it less often and the stronger one about as often. Anthropic advises giving a reason with an absolute rule.

This issue only says what a short reason is and where the rest goes. Steps 4.6 and 4.8 of the roadmap shorten the 59 reasons, because they go through every rule anyway. That was proposed to @vasapolrittideah together with the choice.
