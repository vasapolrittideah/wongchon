# Spec: where a project keeps its own facts and adjustable values

This is a draft for [issue #249](https://github.com/vasapolrittideah/wongchon/issues/249). It has no Requirements and no Design yet, because the answers under To confirm decide them.

A research subagent opened the pages linked below on 2026-12-31. The agent that wrote this file has compared the claims on the tech stack and on sensitive areas with the pages. It does that for the others before they go into `docs/research/`.

## To confirm

### 4. Which facts are there, where is each one, and what does a missing one mean?

**The question.** Is this list complete, are the two new places right, and does a missing fact mean what the last column says?

| Fact | Place | New place? | If it is missing |
|---|---|---|---|
| Limit on open work branches, with the reason | `wongchon.toml` | Decided | The default of 3 |
| Commit scopes, each with what it is for | `wongchon.toml` | Decided | There are no scopes, so every subject leaves the scope out |
| Sensitive areas | `wongchon.toml` | Decided | The project has none of its own. What is [always High](../../../conventions/issues.md#risk-level) stays High |
| Tech stack | `AGENTS.md` | Decided | The stack is what the code shows. Without code, it needs a [proposal](../../../conventions/tech-stack.md) |
| Language of files, issues and pull requests | `AGENTS.md` | Yes | The language that the files already have. Without files, the agent asks |
| Whether the project releases versions, deploys each merge or has no users yet | `AGENTS.md` | Yes | The agent asks when a rule depends on it, and writes the answer down |
| Code structure | `ARCHITECTURE.md` | No | The structure is what the code shows |
| The project's own terms | `GLOSSARY.md` | No | It has none |
| Commands, how to start and use the product, how to publish and check a version, `Rolling back production` with the date of the last practice if there are no releases, `The product does not work` | `COMMANDS.md` | No | What the rule for each section says |
| Kind of project and files with the version number, for the release tool | `release-please-config.json` | No | The project cannot use the release tool yet |
| Linters and formatters for its languages | Their own settings files and `mise.toml` | No | [Issue #252](https://github.com/vasapolrittideah/wongchon/issues/252) decides which tools a project gets |

The quality bar is not in the list, because [issue #250](https://github.com/vasapolrittideah/wongchon/issues/250) decides its place.

**The evidence.**

- The list comes from a search of every file in `conventions/`, `REVIEW.md`, `AGENTS.md` and `COMMANDS.md`, and from the column "Decided by another issue" in [docs/project-contents.md](../../project-contents.md).
- Several rules differ between a project with releases and one that deploys each merge, such as those on [handoffs](../../../conventions/handoffs.md#the-handoffs) and [rollbacks](../../../conventions/rollbacks.md#a-project-without-releases). No file says yet which of the two a project is.
- `AGENTS.md` says that every file is in English. That is true for this repository, but not for every project.
- Where a fact goes follows from who needs it: a script reads `wongchon.toml`, every session needs `AGENTS.md`, and the rest is opened when it is needed.

**If the choice is wrong.** An agent guesses a fact that nobody filled in, or asks about something that has a safe answer.

**What `AGENTS.md` means here.** The file belongs to the project, and an update of Wongchon never changes it, as [ADR-0009](../../decisions/0009-keep-the-rules-in-the-project.md) says. The agent that works in the project adds the lines in a pull request and keeps the rest of the file. By default, Claude Code reads `AGENTS.md` [only if there is no `CLAUDE.md`](../../research/agents/where-claude-code-finds-rules.md#what-the-sources-say). In a project whose `CLAUDE.md` does not import `AGENTS.md`, the lines therefore go in `CLAUDE.md`. They are never in both.

**Proposal.** The list as it is. A missing fact has a fixed meaning where one is safe. Otherwise the agent asks and never guesses. A file that cannot be read is not the same as a missing fact: Step 5.4 of the roadmap decides what a script does then.

## What a person decided

| Question | Chosen | Not chosen | Who and when |
|---|---|---|---|
| Which file holds what a script has to read, and in which format? This is the limit on open branches with its reason, the commit scopes and the sensitive areas | One file, `wongchon.toml`, at the root of the project | Tables in the project's `AGENTS.md`. A place for each kind. One file in YAML | [@vasapolrittideah](https://github.com/vasapolrittideah) on 2026-12-31 |
| Where does a later session find the tech stack that a person chose? | In the project's `AGENTS.md`, one line for each point, so that every session sees it. The reasons are in a decision record | A file of its own, such as `TECH-STACK.md`. A table in `wongchon.toml`. Only the decision record and the code. `ARCHITECTURE.md` | [@vasapolrittideah](https://github.com/vasapolrittideah) on 2026-12-31 |
| Which version of the sensitive areas counts when a change alters them? | Both: the areas on the branch that the pull request goes into, and those in the change. A change to the list is always High | Only the version on that branch. Only the version in the change. A list outside the repository | [@vasapolrittideah](https://github.com/vasapolrittideah) on 2026-12-31 |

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

The evidence for the sensitive areas:

- GitHub reads `CODEOWNERS` [from the base branch](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners) of a pull request. The same page advises to give that file an owner too, because the base branch alone does not protect it fully.
- GitLab's tool for risk levels reads its rules from the default branch of another repository, ["never from the merge request being rated"](https://handbook.gitlab.com/handbook/engineering/architecture/non-linear-productivity/mr-risk-labeler/).
- Claude Approvals [applies none of the rules](https://code.claude.com/docs/en/approvals-policy) that an open pull request changes, and asks for a person when a rule covers a change to its policy file.
- In a trial outside the repository, a branch removed an area. A script that read both versions still found it.
- In the same trial, a pattern with a typing mistake matched nothing, without an error.
- No source was found that combines both versions, as option A does.

## What the agent filled in

- The lines on the stack cover the first five of the [six points](../../../conventions/tech-stack.md#what-the-proposal-covers). They name what was chosen and has to be kept, and link to the decision record. They have no versions, because the package files hold those.
- The work that chooses the stack writes the lines, and the work that changes a point corrects them in the same pull request.
- The sixth point, the code structure, goes in `ARCHITECTURE.md`, where [work-documents.md](../../../conventions/work-documents.md#deleting-them) already puts the structure of the system.
- That the lines cost about 100 tokens in a session is a guess.
- An entry for a sensitive area holds `paths` and `reason`. The reason also tells an agent what the area is about when the code is somewhere else.
- A change to what a sensitive area does is High. A corrected comment in its files stays Low, as the [risk levels](../../../conventions/issues.md#risk-level) already say.
- The agent that writes a pattern for a sensitive area checks that it matches a file, because a typing mistake gives no error.
