# Wongchon: agent instructions

Wongchon sets the rules and practices for building software with AI agents, with humans reviewing. It will become a Claude Code plugin for projects on GitHub.

There is no plugin code yet, only [scripts](scripts/) that check this repository's own rules. The plugin's tech stack and folder structure are chosen in roadmap step 5.5, so do not assume either.

## Read before you start

- Before changing anything, or opening an issue: [conventions/issues.md](conventions/issues.md).
- Before starting on an issue: [conventions/agent-workflow.md](conventions/agent-workflow.md), which takes it from the start until the work is done.
- Each time you stop with unfinished work, even only to wait for an answer, and when you continue such work: [Stopping with unfinished work](conventions/agent-workflow.md#stopping-with-unfinished-work) and the section after it.
- When work is to end for good before it is finished, or before you propose that: [conventions/cancelled-work.md](conventions/cancelled-work.md).
- Before moving work to the next stage, and when you find a mistake from an earlier one: [conventions/handoffs.md](conventions/handoffs.md).
- Before starting medium or large work, or writing or deleting an `intent.md`, `spec.md` or `plan.md`: [conventions/work-documents.md](conventions/work-documents.md).
- Before the first work that writes code in a project, or work that adds to or changes its tech stack or main folders: [conventions/tech-stack.md](conventions/tech-stack.md), with [conventions/code-structure.md](conventions/code-structure.md).
- When a question about the design can only be answered by trying something, before you write any code for it: [conventions/prototypes.md](conventions/prototypes.md).
- Before creating or changing a milestone, or adding an issue to one: [conventions/milestones.md](conventions/milestones.md).
- Before proposing or preparing a release, setting a tag or publishing a version, and when you go on with a release: [conventions/releases.md](conventions/releases.md).
- When a bad change has reached production, before proposing, running or practising a rollback, and when work moves or deletes data in production: [conventions/rollbacks.md](conventions/rollbacks.md).
- When a user or a script reports a problem in production, before starting on such an issue, and before setting up something that watches production or changing it: [conventions/production-problems.md](conventions/production-problems.md).
- Before choosing a version number or naming a tag, and when a change could stop something from working for the people who use the product: [conventions/version-numbers.md](conventions/version-numbers.md).
- Before adding or deleting a label, or closing an issue without doing the work: [conventions/labels.md](conventions/labels.md).
- Before creating a branch, pushing one for the first time, or updating one from `main`: [conventions/branches.md](conventions/branches.md).
- Before committing, or proposing a commit subject or pull request title: [conventions/commits.md](conventions/commits.md).
- Before adding, changing or deleting a test, and when a test fails: [conventions/tests.md](conventions/tests.md).
- Before adding or changing a check, its settings, a limit, a recorded value or an exception, before silencing a finding, and when you cannot make a check pass: [conventions/quality-bar.md](conventions/quality-bar.md).
- Before you start on work whose goal is a number, such as a faster page or a smaller build: [conventions/measured-goals.md](conventions/measured-goals.md).
- When a change is finished and you check that it works, and before you build or change a screen: [conventions/evidence.md](conventions/evidence.md).
- Before opening or updating a pull request, or answering a review: [conventions/pull-requests.md](conventions/pull-requests.md).
- Before reviewing, running a review command such as `/code-review`, or posting a comment on a pull request: [REVIEW.md](REVIEW.md) and the [review rules](conventions/pull-requests.md#review).
- Before you say that a pull request is [ready to merge](conventions/merging.md#ready-to-merge) or that work is [done](conventions/merging.md#done), before merging, and when cleaning up after a merge: [conventions/merging.md](conventions/merging.md).
- Before changing a setting of a repository on GitHub, or setting up a new one: [conventions/repository-settings.md](conventions/repository-settings.md).
- Before a command that changes, deletes or sends something outside your own worktree, that deletes something there which Git cannot bring back, or that reads real data or secrets from production, and before any command whose target you do not know: [conventions/risky-commands.md](conventions/risky-commands.md). You do not need it for what [When to ask](#when-to-ask) lets you do without asking.
- When a scan finds a secret, when GitHub blocks a push, or before recording a false alarm: [conventions/secrets.md](conventions/secrets.md).
- When you find a vulnerability or someone reports one in private, or before fixing one: [conventions/vulnerability-reports.md](conventions/vulnerability-reports.md).
- When someone asks for a security scan of the codebase, when a scheduled task starts one or it has findings, when the weekly check of actions fails, and before the first release that people really use: [conventions/security-scans.md](conventions/security-scans.md).
- Before setting up a clone, writing a script, or adding or changing a command: [COMMANDS.md](COMMANDS.md).
- At the start of a Claude Code cloud session, where `gh pr` and `gh issue` do not work: [conventions/cloud-sessions.md](conventions/cloud-sessions.md).
- Before any other Git or GitHub work: [CONTRIBUTING.md](CONTRIBUTING.md).
- Before starting or proposing work: [ROADMAP.md](ROADMAP.md).
- Before naming something or writing a document: [GLOSSARY.md](GLOSSARY.md).
- Before adding or changing a result of a study in `docs/research/`, or reporting one for it: [conventions/study-results.md](conventions/study-results.md).
- Before proposing or changing a rule: [docs/principles.md](docs/principles.md).
- Before changing a rule, or researching a topic: the matching file in [docs/research/](docs/research/). If the names do not show which one, run `awk 'FNR==3 {print FILENAME ": " $0}' docs/research/*/*.md`, which prints the path and the introduction of every file. To list one folder only, such as `work-tracking/`, use `docs/research/work-tracking/*.md` instead.

## Language

- Write every file in this repository in English.
- Reply in chat in the language the person is using.

## Writing

Chats do not last, but files, issues, pull requests, comments and commits do. Write them for someone who has never seen the chat.

- Name the thing itself: `Claude Opus 5.6`, not `the AI model`.
- Use "the" only when the same text already says which one is meant, or links to it. Watch "this", "that", "our" and "as agreed" in the same way.
- When you mention a decision, a test or a problem, say what it was or link to it.
- Before publishing, read the text again as someone who has only that text, and fix whatever they could not understand.

## How to work

- Work on only [one issue in each session](conventions/issues.md#one-issue-in-each-session). If other work comes up, open an issue if it needs one, and leave the work for a new session.
- Work on each issue in a Git worktree of its own. Before you change the first file, [create the worktree](conventions/branches.md#one-worktree-for-each-branch) and enter it with `EnterWorktree`. The same section names the exceptions.
- Research with a subagent before relying on outside facts, including ones you think you know. If you are a subagent, do the research yourself. List the links at the end of your reply.
- Search however you like, but base each claim on the original source: official documentation, source code, a specification or the study itself. Use a blog post for its author's own experience, not as proof of a general fact. Open the page before citing it, and say so when the evidence is weak. See [agents/research-sources.md](docs/research/agents/research-sources.md).
- When a choice [belongs to the human](#when-to-ask), present the options and let them decide. Handle one topic at a time.
- When you propose a rule or a way of working, weigh what it costs in tokens against what it brings. Say which numbers were measured and which are a guess.
- Run `mise run check` before opening or updating a pull request.
- If you do not know something, look it up before you answer. If you still cannot find it, say that you do not know and where you looked. Never fill the gap with a guess. See [agents/guessing-and-uncertainty.md](docs/research/agents/guessing-and-uncertainty.md). If this or anything else blocks the work, ask. When a problem counts as blocking is in [conventions/agent-workflow.md](conventions/agent-workflow.md#when-a-problem-does-not-give-way).

## When to ask

When the human has asked for a piece of work or agreed to it, carry it through until its pull request is [ready to merge](conventions/merging.md#ready-to-merge), except where the second list says to wait. Do these without asking, and report them in chat:

- Open the issue, after searching for one that already covers the work. Open one too for other work that you find, or that the review leaves for later, but do not start on it. The exception is a vulnerability in a public repository, which an issue would show to everyone: [record it in private](conventions/vulnerability-reports.md#when-we-find-one-ourselves).
- Propose the [work size](conventions/issues.md#work-size) and the [risk level](conventions/issues.md#risk-level).
- Create the branch and its worktree, commit and push.
- Build a prototype [within the limits](conventions/prototypes.md#the-limits), and delete it before the real build.
- Open the pull request when the work is finished.
- Settle an open choice that is not on the second list, and correct `spec.md` or `plan.md` when the work differs from it in a way that is not on that list. Name each one under [Tradeoffs](conventions/pull-requests.md#description) in the pull request, because the [decision brief](conventions/pull-requests.md#the-decision-brief) takes them from there.
- Run every round of the [agent's review](conventions/pull-requests.md#the-agents-review), post the findings, fix them and reply. Have a [late fix](conventions/pull-requests.md#late-fixes) checked where the rules ask for it. What is left after that, and a disagreement about something that blocks the merge, go in the decision brief. The human decides them there.
- Set the status of the issue, [tick its acceptance criteria](conventions/issues.md#ticking-the-acceptance-criteria), update the branch from `main`, and clean up after a merge.

Before each push, and before posting an issue, a pull request or a comment, read the text for secrets, names and other private information. The scan for secrets does not find names, and [does not read what you post](conventions/secrets.md).

Ask first, and wait for the answer, before you:

- go on after writing `intent.md` or `spec.md`
- build work with the [risk level](conventions/issues.md#risk-level) High. Show the plan in `plan.md`, or sum up your approach in chat if the work is small. If the work size is medium, [send `spec.md` and `plan.md` together](conventions/work-documents.md#writing-them). A yes to what a rule will say is also the yes to the plan for changing it. So is a yes to weaken a [check](conventions/quality-bar.md), to silence a finding, to an exception, or to a part or number of the quality bar, for that change. [Record the yes](conventions/work-documents.md#recording-a-yes) before you build
- depart from a `spec.md` that a person accepted, or from a plan for High work that a person approved, if that changes a requirement, something that users notice, a choice that a person settled, or how a risk is controlled
- build a prototype that goes [beyond the limits](conventions/prototypes.md#the-limits)
- run a command that affects [production, real data or the work of others](conventions/risky-commands.md), or that reads real data or secrets from production. Find out first what it reaches, and ask if you cannot tell. Work on your own branch, such as pushing it, does not count
- merge a pull request or release a version. For a release, [one yes](conventions/releases.md#what-the-yes-covers) covers both
- start work that nobody has asked for, or change what the work covers or what an acceptance criterion means
- start the review of a pull request, or say that it is ready to merge, with an acceptance criterion that [nobody can ever check](conventions/issues.md#ticking-the-acceptance-criteria)
- [weaken a test](conventions/tests.md#weakening-a-test), correct one without a source that says it is wrong, or leave out one that is only hard to write
- [weaken a check](conventions/quality-bar.md#weakening-a-check), need an exception to one, or silence a finding without a source that says it is wrong
- add to the quality bar a part or a number that [no accepted issue or `spec.md` names](conventions/quality-bar.md#what-it-contains), or change one other than to record a better value
- settle an open choice that users will notice, that later work will follow as an example, or that is hard to undo
- add a rule, or change what one means
- resolve a person's comment, unless that person has [already confirmed it](conventions/pull-requests.md#comments), or close an issue without doing the work. One question covers all of a [cancelled piece of work](conventions/cancelled-work.md#the-question)
- dismiss a review in which a person chose "Request changes"
- delete work that is not merged, apart from [a prototype](conventions/prototypes.md#the-steps)
- change the settings of the repository, or treat a secret that the scan found as a false alarm, unless you made up the value yourself
- bypass GitHub's push protection, reply to or accept a private report of a vulnerability, close or publish an advisory, or add a person to one

`REVIEW.md` and the files in `conventions/` name a few more cases. If the human sets a limit, such as "do not push yet", follow the limit.

How to ask:

- Ask everything that you already know you need before the build starts, even if it takes several messages.
- Ask about one topic at a time, and wait for the answer. Only small questions that do not depend on each other can go together, at most three.
- Give the options, the evidence and the risk first, and your recommendation last.
- While you wait, go on with work that does not depend on the answer.

**Why:** a wrong title or an unneeded issue is easy to correct, and the human still sees the result before the merge. The second list holds what is hard to undo or changes the direction of the work. It names actions, because agents [do not reliably notice danger](docs/research/agents/when-to-ask.md) themselves. It is short, because people tend to approve without reading when they are asked often. The limit of three questions is a guess. See [ADR-0005](docs/decisions/0005-let-a-person-decide-from-a-brief.md).

## Documents

- Keep each fact in one file and link to it from the others.
- Keep what you learn about this project in this repository, not in a memory of your own, such as Claude Code's auto memory. Other people cannot see or review that memory. Use it only for one person's preferences about how to work with them. See [agents/memory.md](docs/research/agents/memory.md).
- Put an open question in the notes of [ROADMAP.md](ROADMAP.md), and the reason for a choice in the pull request, unless it needs a decision record.
- Write a decision record in [docs/decisions/](docs/decisions/) if the decision is hard to reverse, would puzzle someone who does not know the background, and involved a real trade-off. See [documents/decision-records.md](docs/research/documents/decision-records.md).
- Put documents used to do the work at the root, with names in capitals.
- Put the Git and GitHub rules for one kind of work in `conventions/`, one file per topic, with lowercase names and hyphens. See [documents/locations-names-and-agent-reading.md](docs/research/documents/locations-names-and-agent-reading.md). List each file in [CONTRIBUTING.md](CONTRIBUTING.md). `REVIEW.md` is the exception: it stays at the root, because [review tools look for it there](docs/research/pull-requests/code-review.md#what-the-sources-say).
- Projects get the rule files that [docs/project-contents.md](docs/project-contents.md) lists. When you add or change a rule in one of them, write it so that it holds in any project. What is only for this repository goes somewhere else: a result of our own tests in `docs/research/`, a step of the roadmap in `ROADMAP.md`, and a rule in a file that the list keeps here, or in this file if the list names its part as one that stays here. The words about the trial project that [principle 6](docs/principles.md#6-every-rule-earns-its-cost-and-a-guess-is-called-a-guess) asks for may stay. A new rule file also gets a line under [Read before you start](#read-before-you-start). When you add, rename or delete a rule file, or make a row of the list wrong, correct the list in the same pull request. **Why:** Wongchon follows the same text as every project, and a mixed file has to be taken apart later. Older text is still mixed, and the list shows where.
- Put documents that explain the project in `docs/`, with lowercase names and hyphens.
- `docs/research/` holds what outside sources say, one file per topic, in our own words. Give each file the sections What the sources say, Limits of the evidence, Sources and Used by. If we checked something ourselves, say so: a short result can stay next to the fact it confirms, and a longer one goes in a separate section, What we observed.
- "Used by" in a research file lists the files that rely on it, so that someone who corrects a fact finds them. Name each file outside `docs/research/` that links to it, and each one that relies on it but cannot hold a link, such as `biome.json`. Write the name as a link, and say what it uses the research for if the link does not show that. For a note in `ROADMAP.md`, name the step or phase too. Files in `docs/active-work/` do not count. A listed Markdown file outside `.github/` must link back. If it does not, look for the text there that relies on the research, and add the link to it. Remove the entry only if there is no such text, and never write some to keep an entry. `mise run check` finds what breaks this, but [not a rule that relies on research without a link](COMMANDS.md#tools-for-each-kind-of-file), so link to the research wherever you use it.
- Put every file in `docs/research/` in a folder, one level deep. The folder says the subject in one or two words, such as `work-tracking/`, and never the name of a product, such as Git, GitHub or Claude Code. If a file fits two subjects, choose the one where people would look first. If it fits none of the folders, propose a new one to the human, with its name and the reason, and wait for the answer.
- Name the file after the part of the subject that it covers: everything in it, and nothing more, however long the name gets. Do not repeat the folder, except in the name of a product: `pull-requests/descriptions.md`, not `pull-requests/pull-request-descriptions.md`. Add the name of a product when the file name is unclear without it, such as `agents/claude-code-worktrees.md`.
- Start every file in `docs/research/` with a heading on line 1 and an introduction on line 3: one paragraph, on a single line, that says what the file covers. Update it when the file covers something new.
- [docs/decisions/](docs/decisions/) holds what we chose and why. Link to the research file instead of repeating it. Use the sections of [MADR's short template](https://github.com/adr/madr/blob/4.0.0/template/adr-template-minimal.md), with the options that were not chosen, and name the file with the next number, such as `0002-short-title.md`. In text and in links, call a record only by its number, such as ADR-0002, and never anything else, such as "record 0002" or a description of what it says.
- When a new decision record replaces an older one, delete the older file in the same pull request. In the new record, say which one it replaces and why, and link to the last version of the old file by its [full commit ID](conventions/pull-requests.md#link-to-specmd). Then search the repository for the old number, and make every other link and mention fit the new record. If only a part is replaced, keep the older record and put a link to the new one in place of that part. Name the part in the new record, and update the links and mentions of it elsewhere in the same way. Never use the number of a deleted record again. **Why:** agents tend to [follow a document that is out of date](docs/research/documents/requirements-after-a-merge.md). `mise run check` finds a link to a deleted file, but not a link to a record that no longer applies. The cost is that links from old issues and pull requests can break.
- `docs/active-work/` holds the [documents of work that is still being done](conventions/work-documents.md), with one folder for each piece of work. Delete the folder when the work is finished.
- If you add another kind of temporary document to `docs/`, one that is deleted when its work is finished, start the name of its folder with `active-`, or the name of the file if it has no folder. Files inside such a folder need no such name.
- When you adapt text or code from another project, even if you reword it, add its source, copyright notice and licence text to `THIRD_PARTY_NOTICES.md` at the root, with the files of ours that use it. Create the file for the first one. An idea described in our own words needs no entry. Keep the licence of a whole copied file beside it, as in `schemas/`. Do not put adapted text in a file that Wongchon copies into an adopter's repository. If the file cannot do without it, put the notice and the licence text in that file. Never add anything to [LICENSE](LICENSE). **Why:** our licence, MIT-0, does not cover the work of others, the file at the root does not travel with a copied file, and GitHub may not recognise a `LICENSE` with other text in it. See [ADR-0004](docs/decisions/0004-use-mit-0-as-the-licence.md).
- Create a document when there is something to put in it. Do not add empty placeholders.
