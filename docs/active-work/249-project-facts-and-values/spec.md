# Spec: where a project keeps its own facts and adjustable values

This is a draft for [issue #249](https://github.com/vasapolrittideah/wongchon/issues/249). It has no Requirements and no Design yet, because the answers under To confirm decide them.

A research subagent opened the pages linked below on 2026-12-31. The agent that wrote this file has compared the claims on the tech stack and on sensitive areas with the pages. It does that for the others before they go into `docs/research/`.

## To confirm

### 3. How are sensitive areas written, and which version counts?

**The question.** A sensitive area raises the risk level of a change to High, so that a person approves the plan. How is a change stopped from removing an area and gaining a lower level by it?

| Option | For | Against |
|---|---|---|
| A. Areas from both versions count: those on the branch that the pull request goes into, and those in the change. A change to the list is itself High | Removing an area has no effect on the change that does it. A new area counts at once. A person sees each change to the list | Two versions have to be read. Adding a harmless area also needs a yes to the plan |
| B. Only the version on the branch that the pull request goes into counts | Simple, and what GitHub and GitLab do | A change that adds an area and touches it is not rated by it. A small change can remove an area for all later ones |
| C. Only the version in the change counts, and a change to the list is High | One file to read | The protection rests on one rule that an agent has to remember |
| D. The list is in a place outside the repository | A change cannot reach it | One person has to look after a second place, and a cloud session may not see it |

**The evidence.**

- GitHub reads `CODEOWNERS` [from the base branch](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners) of a pull request. The same page advises to give that file an owner too, because the base branch alone does not protect it fully.
- GitLab's tool for risk levels reads its rules from the default branch of another repository, ["never from the merge request being rated"](https://handbook.gitlab.com/handbook/engineering/architecture/non-linear-productivity/mr-risk-labeler/).
- Claude Approvals [applies none of the rules](https://code.claude.com/docs/en/approvals-policy) that an open pull request changes, and asks for a person when a rule covers a change to its policy file.
- In a trial outside the repository, a branch removed an area. A script that read both versions still found it.
- In the same trial, a pattern with a typing mistake matched nothing, without an error.
- No source was found that combines both versions, as option A does.

**If the choice is wrong.** A risky change gets a level that is too low, and no person approves its plan.

**Proposal.** Option A. Each entry holds the paths and the reason, which also tells an agent what the area is about when the code is somewhere else:

```toml
[[sensitive-areas]]
paths = ["src/billing/**"]
reason = "Charges real money"
```

A corrected comment in such a file stays Low, as the [risk levels](../../../conventions/issues.md#risk-level) already say. The agent that writes a pattern checks that it matches a file.

### 4. Which facts are there, and what does a missing one mean?

**The question.** What is the full list, with the place of each fact? These were found in the rule files so far:

- commit scopes, sensitive areas, the tech stack and the code structure
- the language of files and issues
- how to roll production back, when that was last practised, and what to do when the product does not work
- how to publish a version and check it, and the two values of the release tool that depend on the project
- whether the project releases versions or deploys each merge

**If the choice is wrong.** An agent guesses a fact that nobody filled in, or a script stops where it should not.

**Proposal.** To be made after the answer to question 3.

## What a person decided

| Question | Chosen | Not chosen | Who and when |
|---|---|---|---|
| Which file holds what a script has to read, and in which format? This is the limit on open branches with its reason, the commit scopes and the sensitive areas | One file, `wongchon.toml`, at the root of the project | Tables in the project's `AGENTS.md`. A place for each kind. One file in YAML | [@vasapolrittideah](https://github.com/vasapolrittideah) on 2026-12-31 |
| Where does a later session find the tech stack that a person chose? | In the project's `AGENTS.md`, one line for each point, so that every session sees it. The reasons are in a decision record | A file of its own, such as `TECH-STACK.md`. A table in `wongchon.toml`. Only the decision record and the code. `ARCHITECTURE.md` | [@vasapolrittideah](https://github.com/vasapolrittideah) on 2026-12-31 |

The evidence for `wongchon.toml`:

- Python has read TOML [without a package](https://docs.python.org/3/library/tomllib.html) since version 3.11. This repository pins 3.15.3. The Python 3.9.6 that comes with macOS on the computer of the trial cannot.
- In a trial outside the repository, a script with only Python's standard library read a `wongchon.toml` with all three kinds, from the working folder and from `main` with `git show`.
- `mise.toml` and `lefthook.toml` are TOML already, and `tombi` checks that format here.
- Python has no parser for YAML. In OpenSpec, a colon without quotes made one item of a YAML file unreadable, and the tool [dropped the rules](https://github.com/Fission-AI/OpenSpec/issues/1891) with only a warning.
- OpenSpec replaced a Markdown file with facts because agents ["might read it, might not"](https://github.com/Fission-AI/OpenSpec/blob/main/docs/migration-guide.md). It gives no numbers.
- No study was found on how well a model reads TOML.
- The file is not in `.wongchon/`, because an update replaces what is there.

The evidence for the tech stack in `AGENTS.md`:

- The documentation of Claude Code says to leave out of `CLAUDE.md` what Claude could find in the code, [if it would also go and look](https://code.claude.com/docs/en/best-practices). Its command `/doctor` [proposes to cut](https://code.claude.com/docs/en/memory) lists of dependencies and overviews of the architecture, but keeps reasons.
- In [a study of context files](https://arxiv.org/html/2602.11988v3), overviews of the code did not help agents, while instructions were followed. An overview there means the code and its folders. The study did not test a list of the stack.
- Kiro loads the stack in every session from a file of its own, [`tech.md`](https://kiro.dev/docs/steering/), so that the agent prefers it to other technologies. BMAD-METHOD [keeps lists of the stack out](../../research/documents/tech-stack-and-structure-proposals.md) of `AGENTS.md`.
- No study was found that compares these places.

## What the agent filled in

- The lines on the stack cover the first five of the [six points](../../../conventions/tech-stack.md#what-the-proposal-covers). They name what was chosen and has to be kept, and link to the decision record. They have no versions, because the package files hold those.
- The work that chooses the stack writes the lines, and the work that changes a point corrects them in the same pull request.
- The sixth point, the code structure, goes in `ARCHITECTURE.md`, where [work-documents.md](../../../conventions/work-documents.md#deleting-them) already puts the structure of the system.
- That the lines cost about 100 tokens in a session is a guess.
