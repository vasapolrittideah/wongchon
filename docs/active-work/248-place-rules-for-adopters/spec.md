# Spec: where an adopter finds Wongchon's rules

This is the spec for [issue #248](https://github.com/vasapolrittideah/wongchon/issues/248). It is not finished: a person settles the open choices one at a time.

## To confirm

These choices of the issue are still open. Each one gets its evidence and a proposal when its turn comes:

1. How the rules that are only for this repository are kept apart from those for every project: in files of their own (proposed), with markers inside a file and a script that removes the marked parts, or in two copies kept by hand.
2. Whether projects also get the reasons under "Why" in the rule files. Many of them link to `docs/research/`, which a project does not have. They are about 14% of the text of the 34 files.
3. What the project's `AGENTS.md` and `CLAUDE.md` hold, and what happens if the project already has them.
4. Where Wongchon's files go in the project's repository, and which documents every project gets.
5. Where the list of everything that a project gets is kept.

## What a person decided

| Question | Chosen | Not chosen | Who and when |
|---|---|---|---|
| Where is the text of the rules for every project? | All of it is in files in the project's repository. The plugin brings them there, and holds what is not a rule text, such as skills and hooks | All of it in the plugin. A part in the repository and a part in the plugin | @vasapolrittideah on 2026-12-31 |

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
