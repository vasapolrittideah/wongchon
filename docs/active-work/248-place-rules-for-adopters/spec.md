# Spec: where an adopter finds Wongchon's rules

This is the spec for [issue #248](https://github.com/vasapolrittideah/wongchon/issues/248). It is not finished: a person settles the open choices one at a time.

## To confirm

These choices of the issue are still open. Each one gets its evidence and a proposal when its turn comes:

1. What the project's `AGENTS.md` and `CLAUDE.md` hold, and what happens if the project already has them.
   - **Options:** Wongchon's instructions are in a file of their own, `.claude/rules/wongchon.md`, and the project's two files stay as they are (proposed). A block between two markers in `AGENTS.md` or `CLAUDE.md`. One line in `CLAUDE.md` that imports a file of Wongchon.
   - **Evidence:** [what loads, and our test](../../research/agents/where-claude-code-finds-rules.md#what-we-observed), and [problems with blocks](../../research/tooling/delivering-rules-to-projects.md#what-the-sources-say).
   - **If the choice is wrong:** a tool that reads only `AGENTS.md` does not see the rules. A later version could add a line there.
2. Where Wongchon's files go in the project's repository, and which documents every project gets.
3. Where the list of everything that a project gets is kept.

## What a person decided

| Question | Chosen | Not chosen | Who and when |
|---|---|---|---|
| Where is the text of the rules for every project? | All of it is in files in the project's repository. The plugin brings them there, and holds what is not a rule text, such as skills and hooks | All of it in the plugin. A part in the repository and a part in the plugin | @vasapolrittideah on 2026-12-31 |
| How are the rules that are only for this repository kept apart from those for every project? | In files of their own. A file that projects get holds nothing that is only for this repository, and Wongchon follows the same text | Markers inside a file and a script that removes the marked parts. Two copies kept by hand | @vasapolrittideah on 2026-12-31 |
| How much of the reasons under "Why" do projects get? | A short reason in the rule file, which helps to apply the rule in cases that it does not name. The rest stays in this repository, and the rule file links to it | All of each reason. No reasons, only a link | @vasapolrittideah on 2026-12-31 |

The evidence is in [agents/where-claude-code-finds-rules.md](../../research/agents/where-claude-code-finds-rules.md) and [tooling/delivering-rules-to-projects.md](../../research/tooling/delivering-rules-to-projects.md).

## Design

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
