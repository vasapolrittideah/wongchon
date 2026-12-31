# Spec: where a project keeps its own facts and adjustable values

This is a draft for [issue #249](https://github.com/vasapolrittideah/wongchon/issues/249). It has no Requirements and no Design yet, because the answers under To confirm decide them.

A research subagent opened the pages linked below on 2026-12-31. The agent that wrote this file has not yet compared the claims with the pages. It does that before they go into `docs/research/`.

## To confirm

### 1. Which file, and in which format?

**The question.** Where are the things that a script has to read: the limit on open branches with its reason, the commit scopes and the sensitive areas?

| Option | For | Against |
|---|---|---|
| A. One file `wongchon.toml` at the root | One place for people, agents and scripts. Python reads it without a package. It can hold a reason beside each value | One more file at the root. An agent has to be told to open it |
| B. Tables in the project's `AGENTS.md` | Every session of an agent sees them | A script has to take a Markdown table apart. The file costs tokens in every session. ADR-0009 says that Wongchon neither creates nor changes this file |
| C. A place for each kind, such as the scopes in the settings of the check for commits | Each tool reads only its own file | Nobody sees all of them in one place, and there are more formats to learn |
| D. One file in YAML | Many people know it, and OpenSpec does it | Python has no parser for it. One unquoted `:` made OpenSpec [drop rules](https://github.com/Fission-AI/OpenSpec/issues/1891) with only a warning |

**The evidence.**

- Python has read TOML [without a package](https://docs.python.org/3/library/tomllib.html) since version 3.11. This repository pins 3.15.3. The Python 3.9.6 that comes with macOS on the computer of the trial cannot.
- In a trial outside the repository, a script with only Python's standard library read a `wongchon.toml` with all three kinds, from the working folder and from `main` with `git show`.
- `mise.toml` and `lefthook.toml` are TOML already, and `tombi` checks that format here.
- OpenSpec replaced a Markdown file with facts because agents ["might read it, might not"](https://github.com/Fission-AI/OpenSpec/blob/main/docs/migration-guide.md). It gives no numbers.
- No study was found on how well a model reads TOML.

**If the choice is wrong.** Every project and every later script has to move to another file.

**Proposal.** Option A. The file cannot be in `.wongchon/`, because an update replaces what is there.

### 2. Where is the tech stack?

**The question.** Where does a later session find the stack that a person chose, after `spec.md` is deleted? The options are a few lines in the project's `AGENTS.md` with the reason in a decision record, a file of its own, and `wongchon.toml`.

**The evidence.**

- The documentation of Claude Code advises to [leave out](https://code.claude.com/docs/en/best-practices) of `CLAUDE.md` what Claude can read in the code and would look for.
- In a study of context files, overviews of the code [did not lead agents to the right files in fewer steps](https://arxiv.org/html/2602.11988v3). It did not test a list of the stack.
- Kiro keeps the stack in a file of its own, [`tech.md`](https://kiro.dev/docs/steering/), and loads it in every session.

**If the choice is wrong.** A later session chooses a second framework or database, or a list goes out of date and an agent follows it.

**Proposal.** To be made after the answer to question 1.

### 3. How are sensitive areas written, and which version counts?

**The question.** What does an entry hold, and how is a change stopped from removing an area to get a lower risk level?

**The evidence.**

- GitHub reads `CODEOWNERS` [from the base branch](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners). GitLab's tool for risk levels reads its rules ["never from the merge request being rated"](https://handbook.gitlab.com/handbook/engineering/architecture/non-linear-productivity/mr-risk-labeler/).
- That does not protect later changes once the file is changed on `main`. GitHub therefore advises to give `CODEOWNERS` an owner of its own.
- In the trial, a branch removed an area, and a script that read the file from `main` still found it.
- A pattern with a typing mistake matches nothing, without an error, in Git and in Python.
- `git diff --name-only` shows only the new name of a moved file, unless `--no-renames` is used.

**If the choice is wrong.** A risky change gets a level that is too low, and no person approves its plan.

**Proposal.** To be made after the answer to question 1.

### 4. Which facts are there, and what does a missing one mean?

**The question.** What is the full list, with the place of each fact? These were found in the rule files so far:

- commit scopes, sensitive areas, the tech stack and the code structure
- the language of files and issues
- how to roll production back, when that was last practised, and what to do when the product does not work
- how to publish a version and check it, and the two values of the release tool that depend on the project
- whether the project releases versions or deploys each merge

**If the choice is wrong.** An agent guesses a fact that nobody filled in, or a script stops where it should not.

**Proposal.** To be made after the answers to questions 1 to 3.
