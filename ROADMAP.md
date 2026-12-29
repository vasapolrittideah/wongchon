# Roadmap

This is a living plan. When work on one step shows that something is missing or in the wrong place, propose the change, say why, and update this file once it is agreed.

**Current step:** 4.3

Phase, step, stage and other terms are defined in the [glossary](GLOSSARY.md).

Each step covers its topics one at a time: research, compare the options, let the human decide, then move on. Before a step ends:

- Summarise what was agreed, and add any new term to the [glossary](GLOSSARY.md).
- Record the research in [docs/research/](docs/research/).
- Write a decision record in [docs/decisions/](docs/decisions/) if the decision meets the [test for one](AGENTS.md#documents).

Status is one of **Done**, **In progress** or **Not started**.

## Phase 1: Git and GitHub

These rules come first because all later work depends on them.

| Step | Topic | Expected outcome | Status |
|---|---|---|---|
| 1.1 | Branch strategy, merging and the first documents | [Branch](conventions/branches.md) and [merge](conventions/merging.md) rules, the first set of documents, and the document layout in [AGENTS.md](AGENTS.md) | Done |
| 1.2 | Issues and labels | Issue rules in [issues.md](conventions/issues.md), including issue types, issue templates, and label rules in [labels.md](conventions/labels.md) | Done |
| 1.3 | Branch names and commit messages | Branch naming rules in [branches.md](conventions/branches.md), commit message format in [commits.md](conventions/commits.md), and the settings that control the squash commit message, now in [repository-settings.md](conventions/repository-settings.md) | Done |
| 1.4 | Pull requests and review | Pull request and review rules that also work for one person in [pull-requests.md](conventions/pull-requests.md), review criteria in [REVIEW.md](REVIEW.md), and who may merge in [merging.md](conventions/merging.md) | Done |
| 1.5 | Milestones and projects | Milestone rules in [milestones.md](conventions/milestones.md). Rules for issue status, choosing the next issue, the board and other trackers in [issues.md](conventions/issues.md), without GitHub Projects and without repeating the status kept in this file | Done |
| 1.6 | Tools and common commands | Linters and formatters chosen for Markdown and configuration files; [common commands](COMMANDS.md), a check on every pull request with GitHub Actions, a check on commit messages and pull request titles, mise, lefthook, betterleaks and Renovate set up | Done |
| 1.7 | GitHub settings | Minimum [repository settings](conventions/repository-settings.md): general settings, the ruleset on `main` and security features, with alternatives where a GitHub plan lacks a feature. Rules for [vulnerability reports](conventions/vulnerability-reports.md), for the [GitHub account that an agent uses](conventions/pull-requests.md#the-account-that-the-agent-uses) and for [Claude Code cloud sessions](conventions/cloud-sessions.md) | Done |

## Phase 2: Foundation

| Step | Topic | Expected outcome | Status |
|---|---|---|---|
| 2.1 | Source articles | [ADR-0001](docs/decisions/0001-adapt-the-two-ai-native-sdlc-articles.md), on what Wongchon takes from the two [articles that it is founded on](docs/research/agents/ai-native-sdlc.md), what it changes and what it leaves out | Done |
| 2.2 | Principles and scope | [Principles, adjustable values and scope](docs/principles.md) of Wongchon, with the reasons in [ADR-0002](docs/decisions/0002-fix-the-rules-and-free-the-way-of-working.md) | Done |
| 2.3 | Similar tools | [ADR-0003](docs/decisions/0003-adapt-parts-of-agent-skills.md), on adapting parts of agent-skills without depending on it, the rule for replaced decision records in [AGENTS.md](AGENTS.md#documents), and the MIT-0 [licence](LICENSE), with the reasons in [ADR-0004](docs/decisions/0004-use-mit-0-as-the-licence.md) | Done |

## Phase 3: The cycle

| Step | Topic | Expected outcome | Status |
|---|---|---|---|
| 3.1 | Stages | The six stages of Anthropic's [AI-native SDLC playbook](docs/research/agents/ai-native-sdlc.md) adapted to solo developers and small teams, with [handoffs](conventions/handoffs.md) | Done |
| 3.2 | Human checkpoints | Where a human must decide, based on the [risk level](conventions/issues.md#risk-level), with a [decision brief](conventions/pull-requests.md#the-decision-brief) in place of the whole diff. The reasons are in [ADR-0005](docs/decisions/0005-let-a-person-decide-from-a-brief.md). Clearer criteria for [which findings block a merge](REVIEW.md#comments) | Done |
| 3.3 | Agent workflow | The steps an agent follows for one issue, from start to finish, including when it stops and asks. [The steps](conventions/agent-workflow.md) from the start to the merge, [when an agent stops trying](conventions/agent-workflow.md#when-a-problem-does-not-give-way), what an agent records when it [stops with unfinished work](conventions/agent-workflow.md#stopping-with-unfinished-work) or learns a [lasting lesson](conventions/agent-workflow.md#lasting-lessons), and [when it uses subagents](conventions/agent-workflow.md#working-with-subagents) | Done |
| 3.4 | Sample task | One task walked through the whole cycle on paper: a password reset link, in [154-walk-sample-task/walkthrough.md](https://github.com/vasapolrittideah/wongchon/blob/1271ca47939b90a5cf8c516926b1a08380975c04/docs/changes/154-walk-sample-task/walkthrough.md). It shows the rules as they were on 2026-12-28. The gap that it found in the rules for the decision brief was closed in [issue #155](https://github.com/vasapolrittideah/wongchon/issues/155) | Done |

## Phase 4: Standards for each stage

| Step | Topic | Expected outcome | Status |
|---|---|---|---|
| 4.1 | Define and Design | [Formats for `intent.md` and `spec.md`](conventions/work-documents.md#what-they-contain). A new project proposes its [tech stack](conventions/tech-stack.md) and [code structure](conventions/code-structure.md) before Build | Done |
| 4.2 | Build | The [format of `plan.md` and when it is ready](conventions/work-documents.md#planmd), the commands that an agent [asks about first](conventions/risky-commands.md), [prototypes](conventions/prototypes.md), [ignored files in a worktree](conventions/branches.md#files-that-git-ignores), and how an agent [finds a problem that comes back](REVIEW.md#finding-out-whether-a-problem-has-come-back). The [table of steps](conventions/agent-workflow.md#the-steps) names every step that the rules fix for Build | Done |
| 4.3 | Verify | What counts as evidence besides the [common commands](COMMANDS.md), a definition of done, and a measurable quality bar | Not started |
| 4.4 | Deploy and Maintain | Versioning, releases, and how production signals become new work | Not started |
| 4.5 | What each project needs | Which documents, settings and tools Wongchon sets up in a project, and where its own files go | Not started |
| 4.6 | Review of phase 1 | Git and GitHub rules updated to match the later decisions | Not started |

Wongchon fixes only where its own files go. The [code structure](conventions/code-structure.md) is proposed by the agent.

## Phase 5: Enforcement

| Step | Topic | Expected outcome | Status |
|---|---|---|---|
| 5.1 | Claude Code plugins | What a plugin can and cannot enforce | Not started |
| 5.2 | GitHub Actions and checks | Which of the rules that nothing checks on GitHub yet can be checked there, and what stops a merge when a check fails in a private repository on GitHub's Free plan, where [no ruleset is available](conventions/repository-settings.md#without-a-ruleset) | Not started |
| 5.3 | Rules and mechanisms | Each rule matched to a mechanism and a check point, then Wongchon's tech stack, the linters and formatters for its code, and the full folder structure | Not started |
| 5.4 | Setup and updates | How a project gets what Step 4.5 lists, and how it later gets changed rules without losing its own changes | Not started |

## Phase 6: Trial design

| Step | Topic | Expected outcome | Status |
|---|---|---|---|
| 6.1 | Trial project | A project chosen for the trial | Not started |
| 6.2 | Metrics | What to measure and what counts as a pass | Not started |

## Phases 7 to 9

These phases are split into steps when we reach them.

| Phase | Goal | Status |
|---|---|---|
| 7 | Build v0.1, covering Define to pull request, write guides for adopters such as `docs/installation.md`, and run the trial | Not started |
| 8 | Close the cycle with Deploy and Maintain, then use Wongchon in real projects | Not started |
| 9 | Support other agents and platforms | Not started |

## Documents created when needed

Create each document when its condition is met, not before. Then remove its row.

| Document | Create it when | Expected |
|---|---|---|
| `CONSTRAINTS.md` | We decide to use it, and there is code to measure | After Step 4.5 |
| `ARCHITECTURE.md` | There is a system structure to describe | After Step 5.3 |
| `docs/installation.md` | There is a plugin to install | Phase 7 |
| `THIRD_PARTY_NOTICES.md` | The first text or code [adapted from another project](AGENTS.md#documents) is added | Not known |
| `SECURITY.md` | The first version that people can install is about to be released | Phase 7 |

## Notes for later steps

- **All steps:** [ADR-0001](docs/decisions/0001-adapt-the-two-ai-native-sdlc-articles.md) says what Wongchon takes from the two articles that it is founded on. Start from it. The notes below name what it leaves to each step. Judge every option by the [principles](docs/principles.md).
- **4.3:** write the rules for tests that [ADR-0001](docs/decisions/0001-adapt-the-two-ai-native-sdlc-articles.md#verify-and-evals) has already chosen: a failing test first for a bug, which [conventions/commits.md](conventions/commits.md#a-failing-test-for-a-bug) already covers, a test for every criterion about behaviour, and no weaker test to make a change pass. Decide how an agent compares a screen with its design, and whether it runs `/code-review` and `/verify` before the pull request, and `/security-review` or a GitHub Action for security reviews for high-risk work.
- **4.3:** decide whether work with a number as its goal, such as making something faster, gets a loop of its own: measure, change one thing, then keep or revert it. It would need a target, a fixed way of measuring and a stop condition. See [agents/workflow.md](docs/research/agents/workflow.md).
- **4.3:** define the quality bar: thresholds, values that must not get worse, how exceptions are recorded, and a rule against weakening a check to make it pass.
- **4.3:** decide whether a reviewer must prove a finding about code by running it, such as with a failing test. pstack's `interrogate` skill keeps only such findings. See [pull-requests/code-review.md](docs/research/pull-requests/code-review.md).
- **4.3:** decide what an agent must show to prove that work is done, and what does not count, such as code that only compiles. Compare a rule for every project with a skill made for each one that starts the product and uses it, as pstack does. See [agents/workflow.md](docs/research/agents/workflow.md).
- **4.3:** decide how an agent tests the finished product, because `mise run check` covers only format, lint and tests. Decide what evidence it shows, such as the command with its output or a screenshot, and where, such as under Verification in the pull request. Compare the `/verify` skill that comes with Claude Code, which only a person can start, with instructions written for each project. See [agents/workflow.md](docs/research/agents/workflow.md).
- **4.3:** consider ideas from agent-skills: the loop in `performance-optimization` that keeps or reverts each change and logs every attempt, and the check of a finding against the callers and the tests in `code-review-and-quality`. See [agents/agent-skills-and-similar-tools.md](docs/research/agents/agent-skills-and-similar-tools.md). For the quality bar, consider the [reusable parts](docs/research/agents/quality-bar.md#what-the-sources-say) of `constraint-driven-development`. [ADR-0003](docs/decisions/0003-adapt-parts-of-agent-skills.md) says why Wongchon does not take the whole skill.
- **4.4:** decide how often to practise the rollback, which must have worked once before the first release to production.
- **4.4:** choose what watches production and starts an agent, and the tool and frequency for security scans. See [ADR-0001](docs/decisions/0001-adapt-the-two-ai-native-sdlc-articles.md#maintain). The agent only reads, and opens an issue with the cause.
- **4.4:** when choosing a release tool, check that it reads `!` in the subject, because commits on `main` have no body. By default, semantic-release does not.
- **4.4:** pull requests have no labels, but GitHub's automatic release notes group only by pull request labels. Prefer a tool that reads the commit type. If a label is needed, let a tool set it from the pull request title.
- **4.4:** when choosing a release tool, consider letting it or a workflow close the [milestone](conventions/milestones.md#at-a-release), which the agent does by hand until then.
- **4.4:** a release tool that works out the version from commits can choose a different number from the milestone's title. Decide which one leads. The title follows the Git tag, so deciding whether tags start with `v` settles both.
- **4.4:** choose an error monitoring tool when the first product is about to go live. Compare Sentry and GlitchTip, and check how an error becomes a GitHub issue, because Sentry's free hosted plan cannot create one. See [tooling/error-monitoring.md](docs/research/tooling/error-monitoring.md).
- **4.4:** consider two ideas from agent-skills: the template for a rollback plan in `shipping-and-launch`, without its commands that push to `main`, and the short runbook for each alert in `observability-and-instrumentation`. See [agents/agent-skills-and-similar-tools.md](docs/research/agents/agent-skills-and-similar-tools.md).
- **4.4:** decide who chooses the version that an issue goes into and when, who sets the tag of a release, what "published" means besides the tag, where the command that rolls a version back is written down, and whether a release belongs to an issue and a session. The sample task of Step 3.4 showed that no rule says so.
- **4.5:** decide which parts of this repository every project gets. Consider the [repository settings](conventions/repository-settings.md), the [commands, Git hooks and checks on GitHub](COMMANDS.md), Renovate, the issue and pull request templates, and the rules themselves.
- **4.5:** choose the file in an adopter's repository that holds an [adjustable value](docs/principles.md#what-adopters-may-adjust) and the reason for it. The settings of a Claude Code plugin are not enough, because a repository cannot supply them. See [agents/claude-code-plugin-settings.md](docs/research/agents/claude-code-plugin-settings.md). List the facts that each project fills in too, such as its commit scopes.
- **4.5:** choose where an adopter's quality bar lives: a `CONSTRAINTS.md` file at the root or the tools' own configuration. This repository does not have that file, because there is no plugin code to measure yet. Keep that file name, in any folder, if we reuse the sample check from agent-skills, because it silently skips any other.
- **4.5:** decide where an adopter's tech stack goes. Compare a few lines in `AGENTS.md`, with the reason in a decision record, with a file of its own.
- **4.5:** decide whether setup gives every project a skill that says how to test it, and what to name it. A project skill named `verify` replaces the `/verify` that comes with Claude Code, and makes Claude run it before most commits. A skill inside the Wongchon plugin would do neither, so setup would have to write it into the project. See [agents/workflow.md](docs/research/agents/workflow.md).
- **4.5:** decide whether adopters keep lasting principles for product, design and security in files, as Boris Cherny, who created Claude Code, has started to try. Decide how these differ from `intent.md`, which describes one large piece of work. If there is a file for security, choose a name other than `docs/SECURITY.md`, because GitHub reads that name as instructions for reporting a vulnerability. See [documents/locations-names-and-agent-reading.md](docs/research/documents/locations-names-and-agent-reading.md).
- **4.5:** choose where a project names its own [sensitive areas](conventions/issues.md#risk-level), which raise the risk level of a change. GitLab reads such rules from outside the change, so that a change cannot alter the rules that judge it. See [pull-requests/risk-levels.md](docs/research/pull-requests/risk-levels.md).
- **4.6:** compare each existing rule with the [principles](docs/principles.md). If it fixes the way of working, find which of the three exceptions of [principle 2](docs/principles.md#2-strict-about-results-free-in-the-way-of-working) it meets. Then decide for each rule whether to keep it as text, enforce it or test without it. See [agents/rules-and-strong-models.md](docs/research/agents/rules-and-strong-models.md). Two rules may meet none of the exceptions: doing research [with a subagent](AGENTS.md#how-to-work), and working on only [one issue in each session](conventions/issues.md#one-issue-in-each-session). Both stay in force until then.
- **5.1:** a cloud session hosted by Anthropic ignores the plugin marketplaces that a repository lists in its settings, according to [the documentation](docs/research/agents/claude-code-cloud-sessions.md). Find out how an adopter who works in the cloud can get the Wongchon plugin.
- **5.1:** test whether a plugin can bring permission deny rules, such as in its `settings.json`, because the documentation does not say. Find out too when a mod can approve a call that a hook or a deny rule blocked. See [agents/claude-code-rule-enforcement.md](docs/research/agents/claude-code-rule-enforcement.md).
- **5.2:** these rules are followed by hand so far: [branch names](conventions/branches.md#names), the [two-day and three-branch limits](conventions/branches.md), and the [sections, issue link and size](conventions/pull-requests.md) of a pull request. Decide which of them are worth a check.
- **5.2:** consider a check that `plan.md`, and the `spec.md` of medium work, never reach `main`, and that no folder in `docs/active-work/` stays there after its issue is closed.
- **5.2:** consider a check that "Used by" in each file of `docs/research/` names the files that link to it. Reviews found it incomplete or wrong in six pull requests. See [agents/recurring-mistakes.md](docs/research/agents/recurring-mistakes.md#what-we-observed).
- **5.2:** decide whether CI runs only the tests that a change affects, if running all of them is too slow by then.
- **5.2:** decide whether an agent does any work in CI. If so, it starts with jobs that only read.
- **5.2:** a check on branch names must allow the names that bots and cloud agents make. GitHub's own rule for name patterns needs an Enterprise plan.
- **5.3:** choose the skills and hooks. Each approval that must stay needs a hook that says how to get it, above all for [risky commands](conventions/risky-commands.md). Hooks during Build are fast and check only the changed file.
- **5.3:** decide which rules have no exceptions and need a hook that blocks. A deny rule for a Bash command only matches its text, so [it does not stop every way to run the program](docs/research/agents/claude-code-rule-enforcement.md).
- **5.3:** a pull request is reviewed first by an agent that has not seen the author's conversation. Until the plugin exists, start an ordinary subagent for this. When the folder structure is known, plan a reviewer file in the plugin's `agents/` folder that can read but not edit.
- **5.3:** block an agent from merging a pull request that a human has not approved. Until then, only the written rule in [conventions/merging.md](conventions/merging.md#who-merges) prevents it.
- **5.3:** decide whether a hook blocks a push to `main`. It matters most in a private repository on GitHub's Free plan, where only [the written rules](conventions/repository-settings.md#without-a-ruleset) prevent one. A Git hook works only in a clone that ran the setup, and anyone can skip it.
- **5.3:** match each part of the quality bar to a hook or CI check that really blocks.
- **5.3:** once the folder structure is known, decide whether to add an `area/` label group, and add commit scopes for the parts of the code. Use the same names for both. If this or an earlier step adds the first label, keep the definitions in a file and add a command that applies them with `gh label create --force` and never deletes.
- **5.3:** a `CLAUDE.md` at a plugin's root fails `claude plugin validate --strict`. If this repository's root becomes the plugin's root, move the file or put the plugin in a subfolder.
- **5.3:** when choosing between the root and a subfolder for the plugin, consider who gets `docs/`. Claude Code [does not copy files outside the plugin's folder](https://code.claude.com/docs/en/plugins/loading), so a subfolder keeps this repository's own documents, such as those in `docs/active-work/`, away from the people who install the plugin. A plugin at the root would probably bring them along.
- **5.3:** decide whether a hook blocks an agent from changing files in the main checkout. Until then, only the written rule in [conventions/branches.md](conventions/branches.md#one-worktree-for-each-branch) prevents it. A hook on the editing tools does not see files written by a shell command. See [agents/claude-code-worktrees.md](docs/research/agents/claude-code-worktrees.md).
- **5.3:** put `MIT-0` in the `license` field of the plugin's `plugin.json`. Check that [LICENSE](LICENSE), and `THIRD_PARTY_NOTICES.md` if it exists by then, reach the people who install the plugin, above all if the plugin is in a subfolder.
- **5.3:** decide whether a tool will read the [risk level](conventions/issues.md#risk-level), such as a hook that asks for the approval of a plan. If so, consider a `risk/` label that the tool sets from the line in the issue, so that the text stays the only source.
- **5.4:** decide how a changed rule reaches a project that already uses Wongchon, and what happens to a file that the project has changed itself. An update of a Claude Code plugin replaces the plugin's own files, and the pages that we read do not mention files that a plugin wrote into a project. See [agents/claude-code-plugin-dependencies-and-updates.md](docs/research/agents/claude-code-plugin-dependencies-and-updates.md).
- **5.4:** an adjustable value that cannot be read must stop the work with an error, not fall back to the default in silence. BMAD-METHOD had that problem. See [tooling/adjustable-and-fixed-rules.md](docs/research/tooling/adjustable-and-fixed-rules.md).
- **5.4:** for a project with very old code, consider starting with one small task, as the [second article](docs/research/agents/ai-native-sdlc.md#answers-to-frequent-questions) advises.
- **5.4:** a repository without any commit has no `main`, so an agent cannot [create a worktree](conventions/branches.md#starting) or open a pull request there. Decide who makes the first commit and what it holds.
- **5.4:** setup must include the [board](conventions/issues.md#board), which a person creates on the website. Check first whether GitHub has added a way to do it with the API. Issue statuses and boards are still in public preview, so check that they work as our rules say.
- **5.4:** an adopter's account may have renamed or removed the issue types `Bug`, `Feature` and `Task`. Templates then lose the type without a warning, and `gh issue create --type` fails after it has created the issue. Setup must check for all three first, such as with `gh api repos/OWNER/REPO/issue-types`.
- **5.4:** for an existing project whose [process differs](README.md#which-projects-it-fits), decide how setup finds the rules that differ and shows them before changing anything, and what happens to issues, commits and open pull requests made before the change.
- **6.2:** decide exactly how to measure the four numbers in [ADR-0001](docs/decisions/0001-adapt-the-two-ai-native-sdlc-articles.md#measuring) on speed, quality, review and risk, and what counts as a pass for merging low-risk work without a person's approval. In a small project, one reverted pull request changes the percentage a lot, so decide how many are needed. Note the tokens for each issue too.
- **6.2:** build the evals of the review from problems found in the trial, with some changes that have no problem. Decide how many cases are enough. Consider `/eval-builder`, which was in beta when we looked.
- **6.2:** test the sizes of work in [ADR-0001](docs/decisions/0001-adapt-the-two-ai-native-sdlc-articles.md#sizes-of-work-and-their-documents), and count how often an agent misses the reason for something, or something left out on purpose, because no spec is kept. If it does so often, add a short file for each feature.
- **6.2:** test our starting values: two days per branch, three open branches, 400 changed lines per pull request, one reviewing agent and three rounds of agent review. Compare the important problems that each round finds, and that a second agent would add, with the tokens they use. See [our first test and the tokens in each round](docs/research/pull-requests/code-review.md#what-we-observed).
- **6.2:** test the [rules for changing a feature that exists](conventions/agent-workflow.md#reading-before-a-change). Count how often an old issue changed what the agent did, whether one search was enough, how often a test of the current behaviour caught a mistake or protected a fault, and how often a failure that an agent called old was not. Check too whether agents open the file at all. See [agents/repository-history-and-untested-code.md](docs/research/agents/repository-history-and-untested-code.md).
- **6.2:** test when an agent [stops trying and asks](conventions/agent-workflow.md#when-a-problem-does-not-give-way). Three attempts, the second try for a temporary obstacle and the one attempt by a new agent are guesses. Count how often an agent stops as the rule says, how often the new agent solves the problem and with how many tokens, and how often the person thinks that the agent asked too early or too late. See [agents/when-to-stop-trying.md](docs/research/agents/when-to-stop-trying.md).
- **6.2:** test the rule that [only one agent at a time changes files](conventions/agent-workflow.md#working-with-subagents) for an issue. Count how often an agent breaks it, how often a subagent writes a part of the build and whether that part had to be done again, and how often work waited that could have been built in parallel. Note how often an agent asks another model for advice, and what it changed. See [agents/subagents-and-advice.md](docs/research/agents/subagents-and-advice.md).
- **6.2:** test whether agents that review the same pull request agree on which findings [block the merge](REVIEW.md#comments), and compare their labels with the decision of a person. We tested the wording only on a list of problems, not in whole reviews. See [pull-requests/severity-of-findings.md](docs/research/pull-requests/severity-of-findings.md#what-we-observed).
- **6.2:** decide whether to split the agent's review by role. Compare four setups on the same pull requests: one general agent, one general agent with a security agent only for risky changes, two general agents, and three agents that check the description, the code and the security. Count the important problems found, the false alarms and the tokens. Decide too whether roles may overlap, with duplicates merged before posting, or must not. The evidence is thin and does not favour a split at the same cost. See [pull-requests/code-review.md](docs/research/pull-requests/code-review.md).
- **6.2:** decide whether to compare results with and without our rules, taking away one at a time, and whether to repeat this when a new model comes out. Measure how easy the work is to review and how consistent it is, not only whether the task succeeds. See [agents/rules-and-strong-models.md](docs/research/agents/rules-and-strong-models.md).
- **6.2:** test the rules for proposing a [tech stack](conventions/tech-stack.md). Count how often an agent misses that its work adds or changes a point of the stack, which choices were changed later although nobody had proposed them, and which of the six points and the four things to know first were never useful. See [agents/technology-choices-and-later-changes.md](docs/research/agents/technology-choices-and-later-changes.md).
- **6.2:** test the rule on [risky commands](conventions/risky-commands.md). The five things that a question shows, the yes that counts once and the check of the target are guesses. Count the risky commands that ran without a question, and why the agent missed them, how often a check gave the wrong target, and how often a person thinks that a question was not needed. See [agents/harmful-commands-and-approvals.md](docs/research/agents/harmful-commands-and-approvals.md).
- **6.2:** test the [format of `plan.md`](conventions/work-documents.md#planmd) and the check by its author. The two sections and the five points are guesses. Count the gaps in a plan that were found only in the build or the review, and how often a new session could not find a yes. Note the tokens for each new agent that tries a changed rule, what it found, and whether the rule made other work worse. See [documents/what-helps-in-a-plan.md](docs/research/documents/what-helps-in-a-plan.md).
- **6.2:** test the rules for a [prototype](conventions/prototypes.md). The limits and the one prototype for each question are guesses. Count how often an agent went beyond a limit without asking, how often the result changed the design, how often the first version that worked became the design without a comparison, and the tokens for each prototype. See [agents/prototypes.md](docs/research/agents/prototypes.md).
- **6.2:** test the rule on [ignored files in a worktree](conventions/branches.md#files-that-git-ignores). That copying without a question is safe enough is a guess. Count how often an agent copied a file, how often it asked, how often a copy gave access to something that the agent should not reach, and how often two worktrees got in each other's way in a service that they share. See [version-control/ignored-files-in-worktrees.md](docs/research/version-control/ignored-files-in-worktrees.md).
- **6.2:** test the [search for problems that come back](REVIEW.md#finding-out-whether-a-problem-has-come-back). The second case as the limit and one search for each kind are guesses. Count how many searches found an earlier case, how many proposals a person accepted, and how often a kind came back that the search had missed because of other words. Note the tokens too. See [agents/recurring-mistakes.md](docs/research/agents/recurring-mistakes.md).
- **6.2:** consider the issues and pull requests of this repository, made before there was a plugin, as a starting point for comparison. Most of them change documents, so they may say little about work on code.
- **6.2:** if the trial measures speed, do not rely on how fast people feel. In a METR study, developers were slower with AI but believed that they were faster. See [agents/measuring-ai-speed-up.md](docs/research/agents/measuring-ai-speed-up.md).
- **6.2:** test the [decision brief](conventions/pull-requests.md#the-decision-brief). Count the problems found after a merge that the pull request did not mention under Risks or Verification or in a review comment. This measures the pull request and not the brief, which is not kept when one person works alone. Count too how often the author and the reviewing agent give different risk levels, how long a person takes to read the brief, and whether three small questions at once are too many. For [late fixes](conventions/pull-requests.md#late-fixes), count how often a fix that nobody checked was wrong, what the one check found and how many tokens it used, and how often a person still got a brief that did not fit the last commit. Write down each number that comes from the brief at the merge, such as the two risk levels, because the chat may be gone later.
- **6.2:** test the rules for [stopping with unfinished work](conventions/agent-workflow.md#stopping-with-unfinished-work) and for [lasting lessons](conventions/agent-workflow.md#lasting-lessons). A commit as the place for the progress note, a note at every stop and a single question about lessons are guesses. Count how often an agent stops without a note or without pushing it, what the next agent could not find out or wrongly believed, how often it repeated an attempt that had failed, and how many lessons reached the documents and were still right later. Note the tokens for each note too. See [agents/progress-notes-and-lasting-lessons.md](docs/research/agents/progress-notes-and-lasting-lessons.md).
- **Phase 7:** when writing the skill for Define, decide how an agent finds out what the person wants before it writes `intent.md`. Step 4.1 settled only [what the document contains](conventions/work-documents.md#what-they-contain). Consider two skills from agent-skills: `interview-me`, which asks one question at a time and then sums up the answers, and `idea-refine`, which turns a vague idea into a clear one. Leave out the parts that [ADR-0003](docs/decisions/0003-adapt-parts-of-agent-skills.md#ideas-for-the-intent-and-the-spec) does not take, such as a separate approval of the summary. See [agents/agent-skills-and-similar-tools.md](docs/research/agents/agent-skills-and-similar-tools.md#the-26-skills).
- **Phase 7:** the guide for adopters says that Wongchon neither needs nor supports agent-skills, and names the conflicts that [ADR-0003](docs/decisions/0003-adapt-parts-of-agent-skills.md) lists.
- **Phase 7:** consider an example for adopters that shows one task in the whole cycle, made from real work in the trial. The walkthrough of Step 3.4 was not kept on `main`, because it would go out of date while the rules still change.
- **Phase 8:** decide, with the numbers from the trial, whether low-risk work may merge without a person's approval. [ADR-0001](docs/decisions/0001-adapt-the-two-ai-native-sdlc-articles.md#the-goal-for-low-risk-work) says what must be shown first. Try it in shadow first: the agent judges, but a person still decides. ADR-0001 also lets each adopter choose this, so decide how that fits [principle 1](docs/principles.md#1-one-rule-for-every-project).
- **Phase 8:** decide whether a merged `intent.md` or `spec.md` starts the next work without a person, and whether an agent may start a runbook that was approved in advance.
- **Phase 8:** consider evals that test changes to the agent's setup, such as `CLAUDE.md`, skills and hooks, once there is enough work on code.
- **Phase 8:** consider an agent that runs without a person watching, sorts new bugs, tries to fix them and opens a pull request for a human to review, or hands the bug over when it cannot. It would need a sandbox and a time limit.
- **Phase 8:** decide which maintenance to schedule, such as fixing unreliable tests, removing dead code and updating documents. Decide how it fits our rules: whether each run needs [an issue](conventions/issues.md#when-an-issue-is-required), whether to keep the rule that lets it use a [branch name](conventions/branches.md#names-made-by-tools) that starts with `claude/`, and whether its branches count towards the [limit of three](conventions/branches.md) or get a limit of their own, as bots do. See [agents/claude-code-cloud-sessions.md](docs/research/agents/claude-code-cloud-sessions.md).
- **Phase 8:** when agents may pick work without a person watching, a request in chat is no longer enough to [start on an issue](conventions/issues.md#starting-on-an-issue). Compare the statuses `Draft` and `Todo` with a label such as `ready-for-agent`. GitHub sets `Todo` by itself when a person is assigned. See [work-tracking/issue-status.md](docs/research/work-tracking/issue-status.md).
