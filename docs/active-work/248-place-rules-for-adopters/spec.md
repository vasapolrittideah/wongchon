# Spec: where an adopter finds Wongchon's rules

This is the spec for [issue #248](https://github.com/vasapolrittideah/wongchon/issues/248). [plan.md](plan.md) has the order of the work and what proves it.

## To confirm

1. **When are the rule files changed so that projects can get them?** The choices below say where each rule goes. Hardly any file can go to a project as it is: 33 of the 34 files hold links to documents that only this repository has, 210 in all.
   - **Options:** in Steps 4.6 and 4.8 of the roadmap, file by file (proposed). In the pull request of this issue. In an issue of its own before Step 4.6.
   - **Evidence:** Steps 4.6 and 4.8 go through every rule of these files anyway. Issues #249, #250 and #252 are still open, and they decide on many of the parts that would have to be rewritten. A pull request that changes 33 files is hard to review.
   - **If the choice is wrong:** the files stay mixed for longer. No project uses the rules yet, and `docs/project-contents.md` shows what is left to do.

## What a person decided

| Question | Chosen | Not chosen | Who and when |
|---|---|---|---|
| Where is the text of the rules for every project? | All of it is in files in the project's repository. The plugin brings them there, and holds what is not a rule text, such as skills and hooks | All of it in the plugin. A part in the repository and a part in the plugin | @vasapolrittideah on 2026-12-31 |
| How are the rules that are only for this repository kept apart from those for every project? | In files of their own. A file that projects get holds nothing that is only for this repository, and Wongchon follows the same text | Markers inside a file and a script that removes the marked parts. Two copies kept by hand | @vasapolrittideah on 2026-12-31 |
| How much of the reasons under "Why" do projects get? | A short reason in the rule file, which helps to apply the rule in cases that it does not name. The rest stays in this repository, and the rule file links to it | All of each reason. No reasons, only a link | @vasapolrittideah on 2026-12-31 |
| Which file of a project holds the instructions that every session needs? | A file of Wongchon's own, `.claude/rules/wongchon.md`. Wongchon neither creates nor changes the project's `AGENTS.md` and `CLAUDE.md`, which hold only what is about the project. If they contradict the rules, the setup shows where, and a person decides | A block between two markers in one of these files. A line in `CLAUDE.md` that imports a file of Wongchon | @vasapolrittideah on 2026-12-31 |
| Which folder of a project holds the rule files that are read when needed? | `.wongchon/` at the root, so that a search of the code does not find the rules. The instructions in `.claude/rules/wongchon.md` point to the files | `wongchon/` at the root. `.claude/wongchon/`. `docs/wongchon/` | @vasapolrittideah on 2026-12-31 |
| Which documents does a project get, and who changes them? | Wongchon has files of its own, and the project's documents belong to the project. The [table under Design](#the-documents-of-a-project) names them. The review criteria are in `.wongchon/REVIEW.md` | Wongchon owns the documents at the root too. `REVIEW-WONGCHON.md` at the root, which `/code-review` would use | @vasapolrittideah on 2026-12-31 |
| Where is the list of everything that a project gets? | In a document of its own in this repository, `docs/project-contents.md`. The issues for Step 4.5 add to it, and Step 5.4 uses it for the setup | A section of `README.md`. The decision record of this issue. A data file that a script reads | @vasapolrittideah on 2026-12-31 |

The evidence is in [agents/where-claude-code-finds-rules.md](../../research/agents/where-claude-code-finds-rules.md) and [tooling/delivering-rules-to-projects.md](../../research/tooling/delivering-rules-to-projects.md).

## What the agent filled in

- **Links to research and decision records stay in the rule files.** In this repository, they stay relative, so that `mise run check` still finds a broken one. What brings the files into a project turns them into full addresses with a commit ID. The other option was to write full addresses here too, but then no check would find a broken link.
- **Two new rule files, `conventions/commands.md` and `conventions/closing-lines.md`.** The rules on the six commands and on the closing lines are for every project, but they are in `COMMANDS.md` and `CONTRIBUTING.md`, which each project writes itself. The other option was to add them to an existing file, but none fits.
- **A project's own rules go in its `AGENTS.md`.** A change to one of Wongchon's rules is [proposed to Wongchon](../../principles.md#what-adopters-may-adjust), as before.
- **The words `the trial project will test` may stay in a rule file.** [Principle 6](../../principles.md#6-every-rule-earns-its-cost-and-a-guess-is-called-a-guess) asks for exactly these words, and `mise run check` looks for them, although the trial project is Wongchon's own. Without this exception, nobody could follow both rules. The other option was to change the principle, which this issue does not need.
- **One decision record for all the choices,** because they depend on each other.
- **No check for the new rule in `AGENTS.md`.** A check that every rule file is in the list is possible, but a reviewer sees a new file easily. Step 5.2 can still add one.

## Requirements

1. `docs/project-contents.md` holds the one list of everything that a project gets. Each entry says what it is, where it is in the project, who changes it and when the project gets it. `README.md` links to the document.
2. For each of the 34 files with rules, the document says which parts go into a project, which stay in this repository and which another issue decides. It also says what has to change before a project gets the file. It names parts by their sections and not by line numbers.
3. The document names issues #249 to #254 as the ones that still add to it, because none of them is closed.
4. The document says what a project's `AGENTS.md` and `CLAUDE.md` hold, and what happens if they exist already.
5. The document says how an agent finds the rules on a computer and in a cloud session. Everything that depends on a later step names that step.
6. A decision record holds each choice under What a person decided, with the options that were not chosen, the token costs, and which of these were measured.
7. `AGENTS.md` has the rule under [The new rule](#the-new-rule), so that new text does not mix the two kinds again.
8. `GLOSSARY.md` defines the terms under [New terms](#new-terms).
9. `ROADMAP.md` has no note left for Step 4.5 on where the rules themselves go, and Step 4.5 is in progress. What this work leaves to later steps is in the notes of those steps.
10. Both new research files have a section "Used by", and `mise run check` passes.
11. No other rule changes. `AGENTS.md`, `REVIEW.md` and the files in `conventions/` stay where they are in this repository.

What must always be true is in 1 to 5, and what must not happen in 7. Existing behaviour that must not change is in 11. The edge cases are a project that already has the files, in 4, and a place where part of this does not work, in 5.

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

### How an agent finds the rules

| Where | What happens | Depends on |
|---|---|---|
| Claude Code on a computer | `.claude/rules/wongchon.md` is in the context of every session, also beside a project's `AGENTS.md` or `CLAUDE.md`. It says which file in `.wongchon/` to open before which work | A person has trusted the folder. Step 5.4 brings the files there |
| A subagent | The same, except the built-in types Explore and Plan, which start without these files | Nothing. A subagent that needs a rule gets the path from the agent that starts it |
| A cloud session hosted by Anthropic | The same as on a computer, because the files are in the repository. This is from the documentation, and we have not tried it | Skills and hooks of the plugin are missing until Step 5.1 finds a way |
| `/code-review`, and Anthropic's Code Review on GitHub | They do not know the rules in `.wongchon/` | A later version can add a file at the root |
| Other agents, such as Codex | They do not read `.claude/rules/` | Phase 9 of the roadmap |

### What each option costs in tokens

| Option | In every session | Measured? |
|---|---|---|
| **All rules in the repository,** with one file that every session loads | About 6,250. About 2,100 of them are the list of which file to open when | Yes, with a draft of that file |
| All rules in the plugin, with the same instructions from a hook | The same. A hook can add only 10,000 characters, and the draft has 18,489 | The list was measured, the rest is our conclusion |
| All rules in the plugin, with one skill for all files | About 50, but nothing says when to open which file | Yes |
| All rules in the plugin, with one skill for each file | About 1,600 | Yes |
| A part in each place | Between these values | No, a guess |
| All of today's `AGENTS.md` | About 7,100 | Yes |

A rule file costs tokens only when an agent opens it, wherever it is. The longest one took about 14,800.

### Where the rules of each file go

A file that this table does not call "only here" goes to `.wongchon/` under the same name. No rule text stays in the plugin. Two things hold for all files and are not repeated: links to `AGENTS.md` must lead to `.claude/rules/wongchon.md`, and results of our own tests leave the reasons.

| File | Stays only here | Decided by another issue | Has to change first |
|---|---|---|---|
| `AGENTS.md`, to `.claude/rules/wongchon.md` | The introduction. Under Read before you start: `ROADMAP.md`, `study-results.md`, `docs/principles.md` and `docs/research/`. Under How to work: weighing a rule against its tokens. Under Documents: `ROADMAP.md`, `conventions/`, the five bullets on `docs/research/`, and what concerns our own licence | The language of files (#249). `mise run check` (#252) | Before naming something, an agent reads both glossaries |
| `REVIEW.md` | The examples on research and the roadmap. Study results under Evidence | What CI checks (#252) | Where a reviewer finds the rules of the project and those of Wongchon |
| `COMMANDS.md`, a project writes its own | Scripts, and the checks of `docs/research/` | Tools, updates, Git hooks, GitHub Actions, the version of mise (#252) | The six commands and When there is nothing to run yet move to `conventions/commands.md` |
| `CONTRIBUTING.md`, a project writes its own | The introduction, and the line on `study-results.md` | The settings file of Claude Code (#252) | Text written by an agent moves to `conventions/closing-lines.md`. The list of files moves to `.wongchon/README.md` |
| `GLOSSARY.md` | Adopter, Eval, Phase and Step. Some examples | - | It applies to words such as "plan" or "session" only when they are about the rules, not in the code of a product |
| `agent-workflow.md` | The link to principle 2 | Commands (#252) | Lasting lessons: a rule of the project goes in its `AGENTS.md` |
| `branches.md` | - | The limit of three branches (#249). Bots, setup and ruleset (#252) | An agent compares the rules of Wongchon with the main checkout too, not only `AGENTS.md` |
| `cancelled-work.md` | - | - | Nothing else |
| `cloud-sessions.md` | What we have not tried | Preparing the clone, and the check of descriptions (#252) | The commands that prepare a clone need arbitre in `mise.lock`, and stop without it |
| `code-structure.md` | - | - | Nothing |
| `commits.md` | - | The scopes (#249). Git hooks and the check of titles (#252) | Nothing else |
| `evidence.md` | - | - | Nothing else |
| `handoffs.md` | - | - | Nothing else |
| `issues.md` | The roadmap, and `docs/research/` under Sources | Sensitive areas (#249). Templates and the board (#252) | Nothing else |
| `labels.md` | The steps that will consider a label | The labels of the release tool (#252) | It says that there are no other labels, which is wrong in many projects |
| `measured-goals.md` | - | - | Nothing else |
| `merging.md` | What we have not tried | The check named `check`, commands and the settings for a squash (#252) | Without a check named `check`, no pull request is ever ready to merge |
| `milestones.md` | - | - | Nothing else |
| `production-problems.md` | The sentence on Phase 8 | The runbook (#249). The bug template (#252) | It describes scripts as if every project had them |
| `prototypes.md` | - | The check before a push (#252) | Nothing else |
| `pull-requests.md` | The research folder, study results, and examples from this repository | The checks of descriptions and plans, the script, the template and the notes block (#252) | Nothing else |
| `quality-bar.md` | The sentence on Step 4.5 | The place of the quality bar (#250) | Nothing else |
| `releases.md` | What we tried and did not try | The release tool (#252), its token (#254) and its values (#249) | It assumes that a project has no releases yet |
| `repository-settings.md` | Our own tests and our board | Every setting (#252) | The command for the ruleset replaces a ruleset named `main`. It must first show what a project already has |
| `risky-commands.md` | - | - | Nothing else |
| `rollbacks.md` | - | The command and its last test (#249) | No case fits a project that is in production but has never tried a rollback |
| `secrets.md` | "This repository is public" | betterleaks and the script (#252) | The reason must hold in a private repository too |
| `security-scans.md` | What our scans cost, and that we have set up none | The weekly check, and the tools it counts on (#252) | The prompt names the path of the file, which differs in a project |
| `study-results.md` | All of it, only here | - | - |
| `tech-stack.md` | - | - | Nothing else |
| `tests.md` | - | - | Nothing else |
| `version-numbers.md` | - | - | It assumes that a project has no versions yet |
| `vulnerability-reports.md` | Our two drafts | The steps past the ruleset (#252) | Nothing else |
| `work-documents.md` | What earlier specs and plans here looked like | - | Nothing else |

Several files also write `main` where they mean the default branch, and assume a project without a history. Step 5.4 already has a note on projects whose process differs, and the work adds these cases to it.

The table comes from reading every file by section. Three subagents read 31 of them, and we read the others and checked the most serious findings in the files.

### The new rule

This goes in `AGENTS.md`, under Documents, with a link to the list:

> - Projects get the rule files that `docs/project-contents.md` lists. When you add or change a rule there, write it so that it holds in any project. Put what is only for this repository in another file, such as a result of our own tests in `docs/research/` or a step of the roadmap in `ROADMAP.md`. The words that [principle 6](../../principles.md#6-every-rule-earns-its-cost-and-a-guess-is-called-a-guess) asks for when the trial project will test a rule may stay. Correct the list in the same pull request when you add, rename or delete a rule file, or when you change a part that it names. **Why:** Wongchon follows the same text as every project, and a mixed file has to be taken apart later. Older text is still mixed, and the list shows where.

### New terms

| Term | Meaning |
|---|---|
| Rule file | A file of Wongchon with rules that a project gets. Only an update of Wongchon changes it |
| Short reason | One or two sentences after a rule that say what it prevents. The full reason is in this repository |

### Notes for later steps

| Step | Note |
|---|---|
| 4.6 and 4.8 | Take the files apart as the table says, shorten the reasons, and create the two new rule files |
| 5.1 | What an agent in a cloud session misses without the plugin |
| 5.4 | How the setup shows where a project's `AGENTS.md` or `CLAUDE.md` contradicts the rules, turns links into full addresses, and finds a rule file that someone changed. What happens if the plugin and the rule files have different versions. The cases of a project with a history |
| 5.5 | Where the rule files are in this repository, so that Wongchon follows the text that projects get |
| Phase 9 | Other agents do not read `.claude/rules/`, so they need a line in `AGENTS.md` or something similar |

### Short reasons

On 2026-12-31, the 34 files had 59 reasons with about 24,500 tokens, counted as a third of their characters. The median had about 320 tokens and the longest about 2,000. In the eight files that an agent usually reads for one issue, they were about 9,100 of 62,500 tokens. Which eight files these are is a guess.

In [one study](../../research/agents/rules-and-strong-models.md#what-the-sources-say), a reason next to a rule made the weaker model follow it less often and the stronger one about as often. Anthropic advises giving a reason with an absolute rule.

A short reason says in one or two sentences what the rule prevents, so that an agent can apply the rule to a case that it does not name. It holds no result of our own tests and no history of the rule. The rest moves to the research file or the decision record that the rule links to. When this happens is under [To confirm](#to-confirm).

## Risks

The risk is High because the result decides which rules agents see in every project. Reverting the pull request puts everything back, because no project uses the rules yet.

1. **An agent does not open a rule file that it needs.** The list in the file that every session loads says when to open which. In our tests, the agent followed such a link in 4 of 4 runs, but these were single questions and not real work. The trial project shows more.
2. **The rule files in a project go out of date, or someone changes them.** In [one study](../../research/tooling/delivering-rules-to-projects.md#what-the-sources-say), 40.2% of the copied skills that nobody had changed had missed an update. Step 5.4 gets a note on both.
3. **A project's `AGENTS.md` contradicts the rules.** According to the documentation, Claude may then follow either. The setup shows the contradiction and a person decides, but nothing finds one that comes later.
4. **The list in `docs/project-contents.md` goes out of date.** The new rule asks for a correction in the same pull request, and only a reviewer checks it.
5. **A plugin cannot do what this design expects of it.** If Steps 5.1 to 5.3 find that, the choice is looked at again, as the issue says.
