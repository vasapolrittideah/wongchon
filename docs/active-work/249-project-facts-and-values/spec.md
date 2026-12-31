# Spec: where a project keeps its own facts and adjustable values

This is a draft for [issue #249](https://github.com/vasapolrittideah/wongchon/issues/249). It has no Requirements and no Design yet, because the answers under To confirm decide them.

A research subagent opened the pages linked below on 2026-12-31. The agent that wrote this file has compared only the claims under question 2 with the pages. It does that for the others before they go into `docs/research/`.

## To confirm

### 2. Where is the tech stack?

**The question.** Where does a later session find the stack that a person chose, after `spec.md` is deleted?

| Option | For | Against |
|---|---|---|
| A. A few lines in the project's `AGENTS.md`, with the reasons in a decision record | Every session sees the choices before it adds something. No new kind of file | Costs tokens in every session. A list can go out of date |
| B. A file of its own, such as `TECH-STACK.md` | Room for the reasons beside the choices. Costs nothing until it is opened | An agent that does not notice that its work touches the stack does not open it. One more file at the root |
| C. A table in `wongchon.toml` | All facts are in one file | No script reads it so far. The same risk as B that nobody opens it, and long text is hard to read in TOML |
| D. Only a decision record, and the code | Nothing is written twice | The hosting service and outside services often do not show in the code. Nothing points an agent to the record |

**The evidence.**

- The documentation of Claude Code says to leave out of `CLAUDE.md` what Claude could find in the code, [if it would also go and look](https://code.claude.com/docs/en/best-practices). Its command `/doctor` [proposes to cut](https://code.claude.com/docs/en/memory) lists of dependencies and overviews of the architecture, but keeps reasons.
- In [a study of context files](https://arxiv.org/html/2602.11988v3), overviews of the code did not help agents, while instructions were followed. An overview there means the code and its folders. The study did not test a list of the stack.
- Kiro loads the stack in every session from a file of its own, [`tech.md`](https://kiro.dev/docs/steering/), so that the agent prefers it to other technologies. BMAD-METHOD [keeps lists of the stack out](../../research/documents/tech-stack-and-structure-proposals.md) of `AGENTS.md`.
- No study was found that compares these places.

**If the choice is wrong.** A later session adds a second framework or database without a proposal, or an agent follows a list that is out of date.

**Proposal.** Option A, written as choices to keep and not as an overview: one short line for each of the first five of the [six points](../../../conventions/tech-stack.md#what-the-proposal-covers), without versions, which are in the package files, and a link to the decision record. The work that chooses the stack writes the lines, and the work that changes a point corrects them in the same pull request. The sixth point, the code structure, goes in `ARCHITECTURE.md`, where [work-documents.md](../../../conventions/work-documents.md#deleting-them) already puts the structure of the system. That five lines cost about 100 tokens in a session is a guess.

### 3. How are sensitive areas written, and which version counts?

**The question.** What does an entry hold, and how is a change stopped from removing an area to get a lower risk level?

**The evidence.**

- GitHub reads `CODEOWNERS` [from the base branch](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners). GitLab's tool for risk levels reads its rules ["never from the merge request being rated"](https://handbook.gitlab.com/handbook/engineering/architecture/non-linear-productivity/mr-risk-labeler/).
- That does not protect later changes once the file is changed on `main`. GitHub therefore advises to give `CODEOWNERS` an owner of its own.
- In the trial, a branch removed an area, and a script that read the file from `main` still found it.
- A pattern with a typing mistake matches nothing, without an error, in Git and in Python.
- `git diff --name-only` shows only the new name of a moved file, unless `--no-renames` is used.

**If the choice is wrong.** A risky change gets a level that is too low, and no person approves its plan.

**Proposal.** To be made after the answer to question 2.

### 4. Which facts are there, and what does a missing one mean?

**The question.** What is the full list, with the place of each fact? These were found in the rule files so far:

- commit scopes, sensitive areas, the tech stack and the code structure
- the language of files and issues
- how to roll production back, when that was last practised, and what to do when the product does not work
- how to publish a version and check it, and the two values of the release tool that depend on the project
- whether the project releases versions or deploys each merge

**If the choice is wrong.** An agent guesses a fact that nobody filled in, or a script stops where it should not.

**Proposal.** To be made after the answers to questions 1 to 3.

## What a person decided

| Question | Chosen | Not chosen | Who and when |
|---|---|---|---|
| Which file holds what a script has to read, and in which format? This is the limit on open branches with its reason, the commit scopes and the sensitive areas | One file, `wongchon.toml`, at the root of the project | Tables in the project's `AGENTS.md`. A place for each kind. One file in YAML | [@vasapolrittideah](https://github.com/vasapolrittideah) on 2026-12-31 |

The evidence for this choice:

- Python has read TOML [without a package](https://docs.python.org/3/library/tomllib.html) since version 3.11. This repository pins 3.15.3. The Python 3.9.6 that comes with macOS on the computer of the trial cannot.
- In a trial outside the repository, a script with only Python's standard library read a `wongchon.toml` with all three kinds, from the working folder and from `main` with `git show`.
- `mise.toml` and `lefthook.toml` are TOML already, and `tombi` checks that format here.
- Python has no parser for YAML. In OpenSpec, a colon without quotes made one item of a YAML file unreadable, and the tool [dropped the rules](https://github.com/Fission-AI/OpenSpec/issues/1891) with only a warning.
- OpenSpec replaced a Markdown file with facts because agents ["might read it, might not"](https://github.com/Fission-AI/OpenSpec/blob/main/docs/migration-guide.md). It gives no numbers.
- No study was found on how well a model reads TOML.
- The file is not in `.wongchon/`, because an update replaces what is there.
