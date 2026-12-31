# What a project gets from Wongchon

This is the one list of everything that a project gets when it adopts Wongchon, and of what stays only in this repository. The issues for Step 4.5 of the [roadmap](../ROADMAP.md) add to it, and Step 5.4 uses it for the setup. No project gets anything yet, because no setup exists. [ADR-0009](decisions/0009-keep-the-rules-in-the-project.md) says why the rules are in the project's repository.

## The list

| What | Where in the project | Who changes it | When the project gets it |
|---|---|---|---|
| The instructions for every session | `.claude/rules/wongchon.md` | Only an update of Wongchon | At the setup |
| The review criteria | `.wongchon/REVIEW.md` | Only an update of Wongchon | At the setup |
| Wongchon's terms | `.wongchon/GLOSSARY.md` | Only an update of Wongchon | At the setup |
| The other [rule files](../GLOSSARY.md) | `.wongchon/conventions/` | Only an update of Wongchon | At the setup |
| A list of the rule files, for people | `.wongchon/README.md` | Only an update of Wongchon | At the setup |
| A short guide that links to `.wongchon/README.md` | `CONTRIBUTING.md` | The project | At the setup |
| The project's commands, and how to prepare a fresh clone | `COMMANDS.md` | The project | At the setup |
| Skills and hooks | In the Wongchon plugin, which each person installs, and not in the repository | Only an update of Wongchon | Steps 5.1 to 5.3 decide which there are |
| What agents need to know about the project, and its own rules | `AGENTS.md` | The project | When there is something to write |
| The project's own terms | `GLOSSARY.md` | The project | With the first term |
| The structure of the system | `ARCHITECTURE.md` | The project | When there is a structure to describe |
| Decision records | `docs/decisions/` | The project | With the first record |
| Documents of work that is being done | `docs/active-work/` | The project | With the first medium or large work |

If a project already has a `CONTRIBUTING.md` or a `COMMANDS.md`, the agent proposes the lines that are missing, and a person decides.

A project does not get `ROADMAP.md`, `docs/research/`, `docs/principles.md`, this document, Wongchon's own decision records or `conventions/study-results.md`.

These issues are still open, and each one adds its result here:

| Issue | Decides |
|---|---|
| [#249](https://github.com/vasapolrittideah/wongchon/issues/249) | Where a project keeps its own facts and adjustable values |
| [#250](https://github.com/vasapolrittideah/wongchon/issues/250) | Where a project keeps its quality bar and the exceptions to it |
| [#251](https://github.com/vasapolrittideah/wongchon/issues/251) | Whether projects keep their lasting principles in files |
| [#252](https://github.com/vasapolrittideah/wongchon/issues/252) | Which tools, GitHub settings and templates every project gets |
| [#253](https://github.com/vasapolrittideah/wongchon/issues/253) | Whether every project gets a skill for testing its product |
| [#254](https://github.com/vasapolrittideah/wongchon/issues/254) | Whether the release tool gets a token for only one repository |

## The project's `AGENTS.md` and `CLAUDE.md`

These files belong to the project and hold only what is about the project, including rules of its own. Wongchon neither creates nor changes them.

- **The project has one or both already.** They stay as they are. Claude Code loads `.claude/rules/wongchon.md` beside them.
- **They contradict a rule of Wongchon,** such as with "push to `main`". The setup shows each place, and a person decides what to change. Claude may otherwise [follow either one](research/agents/where-claude-code-finds-rules.md#what-the-sources-say).
- **The project wants another rule than Wongchon's.** Its `AGENTS.md` can only add rules on what Wongchon leaves open. A rule is not an addition if nobody can follow both, such as a ticket number in the subject of a commit, which the [rules for subjects](../conventions/commits.md#subject) do not allow. The project then [proposes the change to Wongchon](principles.md#what-adopters-may-adjust).

## The two glossaries

A project does not define a term of Wongchon again in its own `GLOSSARY.md`. If it means something else, it uses another word there, such as "login session" instead of "session". An agent reads both glossaries before it names something.

## How an agent finds the rules

| Where the agent works | How it finds them | What is still missing |
|---|---|---|
| Claude Code on a computer | `.claude/rules/wongchon.md` is in the context of every session, once a person has trusted the folder. It says which file in `.wongchon/` to open before which work | Step 5.4 has to bring the files into the project |
| A subagent of Claude Code | The same, except in the built-in types Explore, Plan and `web-fetch`, which start without these files. The agent that starts one gives it the path of a rule that it needs | Nothing |
| A cloud session hosted by Anthropic | The same as on a computer, because the files are in the repository. This is from the documentation. We have not tried it | The skills and hooks of the plugin, until Step 5.1 finds a way to bring them |
| `/code-review`, and Anthropic's Code Review on GitHub | They do not find the review criteria in `.wongchon/`. The [agent's review](../conventions/pull-requests.md#the-agents-review) does not need either of them | A file at the root, if a later version is to support them |
| Other agents, such as Codex | They do not read `.claude/rules/` | Phase 9 has to decide how they find the rules |

What we tried is in [agents/where-claude-code-finds-rules.md](research/agents/where-claude-code-finds-rules.md#what-we-observed).

## Where the rules of each file go

A file from `conventions/` goes to `.wongchon/conventions/`, and one from the root to `.wongchon/`, under the same name, unless its row says otherwise. No text of a rule stays in the plugin. Hardly any file is ready: Steps 4.6 and 4.8 of the roadmap change them one by one. For every file that goes to a project, they also:

- point links to rules in `COMMANDS.md` or `CONTRIBUTING.md` at the new files that these rules move to
- leave all other links as they are, because they have to work here too. The setup changes them for a project:
  - a link to a rule in `AGENTS.md` leads to `.claude/rules/wongchon.md`
  - a link to a file in `docs/` that a project does not get becomes a full address
  - every other link stays relative, but its path fits the new place of the file. This covers links between the rule files, and links to files or folders that a project has itself, such as `COMMANDS.md` or `docs/decisions/`
- shorten each reason to a [short reason](../GLOSSARY.md), and move the rest to the research file or the decision record that the rule links to
- replace `main` where the default branch is meant

The last column names a problem of this one file. "Nothing else" means that only the changes above and what the two columns before it name are left.

| File | Stays only here | Decided by another issue | Problem to solve first |
|---|---|---|---|
| [AGENTS.md](../AGENTS.md), to `.claude/rules/wongchon.md` | The introduction. Under Read before you start: `ROADMAP.md`, `study-results.md`, `docs/principles.md` and `docs/research/`. Under How to work: weighing a rule against its tokens. Under Documents: `ROADMAP.md`, `conventions/`, the bullets on rule files and on `docs/research/`, and what concerns our own licence | The language of files ([#249](https://github.com/vasapolrittideah/wongchon/issues/249)). `mise run check` ([#252](https://github.com/vasapolrittideah/wongchon/issues/252)) | Before naming something, an agent reads both glossaries |
| [REVIEW.md](../REVIEW.md) | The examples on research and the roadmap. Study results under Evidence | What CI checks ([#252](https://github.com/vasapolrittideah/wongchon/issues/252)) | Where a reviewer finds the rules of the project and those of Wongchon |
| [COMMANDS.md](../COMMANDS.md), a project writes its own | Scripts, and the checks of `docs/research/` | Set up a fresh clone, tools, updates, Git hooks, GitHub Actions, the version of mise ([#252](https://github.com/vasapolrittideah/wongchon/issues/252)) | The introduction, the six commands and When there is nothing to run yet move to `conventions/commands.md` |
| [CONTRIBUTING.md](../CONTRIBUTING.md), a project writes its own | The introduction, and the line on `study-results.md` | The settings file of Claude Code ([#252](https://github.com/vasapolrittideah/wongchon/issues/252)) | Text written by an agent moves to `conventions/closing-lines.md`. The list of files moves to `.wongchon/README.md` |
| [GLOSSARY.md](../GLOSSARY.md) | Adopter, Eval, Phase and Step, and mentions of them. What other terms say about the roadmap and the research files | Names of checks and of the release tool's branch ([#252](https://github.com/vasapolrittideah/wongchon/issues/252)) | It asks for its words in code too. It has to say that they count in text about the work, and not for names in a product. It also has to send a project's new terms to the project's own `GLOSSARY.md` |
| [agent-workflow.md](../conventions/agent-workflow.md) | The link to principle 2 | Commands ([#252](https://github.com/vasapolrittideah/wongchon/issues/252)) | Lasting lessons: a rule of the project goes in its `AGENTS.md` |
| [branches.md](../conventions/branches.md) | - | The limit of three branches ([#249](https://github.com/vasapolrittideah/wongchon/issues/249)). Bots, setup and ruleset ([#252](https://github.com/vasapolrittideah/wongchon/issues/252)) | An agent compares the rules of Wongchon with the main checkout too, not only `AGENTS.md` |
| [cancelled-work.md](../conventions/cancelled-work.md) | - | - | Nothing else |
| [cloud-sessions.md](../conventions/cloud-sessions.md) | What we have not tried | Preparing the clone, and the check of descriptions ([#252](https://github.com/vasapolrittideah/wongchon/issues/252)) | The commands that prepare a clone need arbitre in `mise.lock`, and stop without it |
| [code-structure.md](../conventions/code-structure.md) | - | - | Nothing, it is ready |
| [commits.md](../conventions/commits.md) | - | The scopes ([#249](https://github.com/vasapolrittideah/wongchon/issues/249)). Git hooks and the check of titles ([#252](https://github.com/vasapolrittideah/wongchon/issues/252)) | Nothing else |
| [evidence.md](../conventions/evidence.md) | - | - | Nothing else |
| [handoffs.md](../conventions/handoffs.md) | - | - | Nothing else |
| [issues.md](../conventions/issues.md) | The roadmap, and `docs/research/` under Sources | Sensitive areas ([#249](https://github.com/vasapolrittideah/wongchon/issues/249)). Templates and the board ([#252](https://github.com/vasapolrittideah/wongchon/issues/252)) | Nothing else |
| [labels.md](../conventions/labels.md) | The steps that will consider a label | The labels of the release tool ([#252](https://github.com/vasapolrittideah/wongchon/issues/252)) | It says that there are no other labels, which is wrong in many projects |
| [measured-goals.md](../conventions/measured-goals.md) | - | - | Nothing else |
| [merging.md](../conventions/merging.md) | What we have not tried | The check named `check`, commands and the settings for a squash ([#252](https://github.com/vasapolrittideah/wongchon/issues/252)) | Without a check named `check`, no pull request is ever ready to merge |
| [milestones.md](../conventions/milestones.md) | - | - | Nothing else |
| [production-problems.md](../conventions/production-problems.md) | The sentence on Phase 8 | The runbook ([#249](https://github.com/vasapolrittideah/wongchon/issues/249)). The bug template ([#252](https://github.com/vasapolrittideah/wongchon/issues/252)) | It describes scripts as if every project had them |
| [prototypes.md](../conventions/prototypes.md) | - | The check before a push ([#252](https://github.com/vasapolrittideah/wongchon/issues/252)) | Nothing else |
| [pull-requests.md](../conventions/pull-requests.md) | The research folder, study results, and examples from this repository | The checks of descriptions and plans, the script, the template and the notes block ([#252](https://github.com/vasapolrittideah/wongchon/issues/252)) | Nothing else |
| [quality-bar.md](../conventions/quality-bar.md) | The sentence on Step 4.5 | The place of the quality bar ([#250](https://github.com/vasapolrittideah/wongchon/issues/250)) | Nothing else |
| [releases.md](../conventions/releases.md) | What we tried and did not try | The release tool ([#252](https://github.com/vasapolrittideah/wongchon/issues/252)), its token ([#254](https://github.com/vasapolrittideah/wongchon/issues/254)) and its values ([#249](https://github.com/vasapolrittideah/wongchon/issues/249)) | It assumes that a project has no releases yet |
| [repository-settings.md](../conventions/repository-settings.md) | Our own tests and our board | Every setting ([#252](https://github.com/vasapolrittideah/wongchon/issues/252)) | The command for the ruleset replaces a ruleset named `main`. It must first show what a project already has |
| [risky-commands.md](../conventions/risky-commands.md) | - | - | Nothing else |
| [rollbacks.md](../conventions/rollbacks.md) | The step of the roadmap in its reason | The command and its last test ([#249](https://github.com/vasapolrittideah/wongchon/issues/249)) | No case fits a project that is in production but has never tried a rollback |
| [secrets.md](../conventions/secrets.md) | Both sentences that say that this repository or its file is public | betterleaks and the script ([#252](https://github.com/vasapolrittideah/wongchon/issues/252)) | The reason must hold in a private repository too |
| [security-scans.md](../conventions/security-scans.md) | What our scans cost, and that we have set up none | The weekly check, and the tools it counts on ([#252](https://github.com/vasapolrittideah/wongchon/issues/252)) | The prompt names the path of the file, which differs in a project |
| [study-results.md](../conventions/study-results.md) | All of it, only here | - | - |
| [tech-stack.md](../conventions/tech-stack.md) | - | - | Nothing else |
| [tests.md](../conventions/tests.md) | - | - | Nothing else |
| [version-numbers.md](../conventions/version-numbers.md) | - | - | It assumes that a project has no versions yet |
| [vulnerability-reports.md](../conventions/vulnerability-reports.md) | What we tried and did not try | The steps past the ruleset ([#252](https://github.com/vasapolrittideah/wongchon/issues/252)) | Nothing else |
| [work-documents.md](../conventions/work-documents.md) | What earlier specs and plans here looked like | - | Nothing else |

When a step has done what a row asks for, it removes that text from the row.
