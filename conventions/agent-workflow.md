# Agent workflow

This is the way of one issue from the start to the merge, for the agent that works on it. The table names the steps on that way and links to the rule for each. The sections below it hold the rules that are written only here. The rules in [AGENTS.md](../AGENTS.md) that apply all the time, such as those on research and on when to ask, are not repeated.

What no rule fixes is up to you, such as in which order you read the code, how you split the build, and when you run the tests on the way.

## The steps

A step is required only if it meets one of the exceptions in [principle 2](../docs/principles.md#2-strict-about-results-free-in-the-way-of-working). The last column says which one:

- **Agreement:** a model cannot guess it.
- **Harm:** it prevents harm that is hard to undo or that reaches the work of others.
- **Evidence:** the step is itself the proof.

| Stage | Step | Which work | Exception |
|---|---|---|---|
| Start | Check that you [may start](issues.md#starting-on-an-issue), and set the [status](issues.md#status) | All | Harm |
| Start | Create or enter the [worktree](branches.md#one-worktree-for-each-branch), and [name the branch](branches.md#names) | All | Harm |
| Design, or Build if the work is small | [Read why the feature is as it is](#reading-before-a-change), before you design or change it | A feature that exists | Agreement |
| Design | Write [`intent.md` and `spec.md`](work-documents.md#writing-them), and wait for a yes | `intent.md`: large. `spec.md`: medium and large | Agreement |
| Build | Write [`plan.md`](work-documents.md#writing-them) | Medium and large | Agreement |
| Build | [Push the branch](work-documents.md#writing-them) with `plan.md` | Medium and large | Harm |
| Build | Wait for a [yes to the plan](../AGENTS.md#when-to-ask) | Risk level High, whatever the size | Harm |
| Build | [Test the current behaviour](#behaviour-that-no-test-covers) before you change the code | Behaviour that must stay the same and that no test covers | Evidence |
| Build | Commit a [failing test](commits.md#a-failing-test-for-a-bug) before the fix | Bugs that a test can show | Evidence |
| Build | Build, with a [commit](commits.md#checkpoint-commits) after each finished piece | All | Agreement |
| Build | [Prove that a failure is old](#a-failure-that-was-there-before) before you say so | All | Evidence |
| Verify | [Delete the documents](work-documents.md#deleting-them), after moving what still matters | Medium and large | Agreement |
| Verify | Look once for a [lasting lesson](#lasting-lessons) | All | Agreement |
| Verify | [Check your own work](pull-requests.md#before-asking-for-review) | All | Evidence |
| Verify | Open the [pull request](pull-requests.md#description), and check the [status](issues.md#status) of the issue | All | Agreement |
| Verify | Have [a new agent review it](pull-requests.md#the-agents-review) | All, unless meaning and behaviour stay the same | Evidence |
| Verify | [Tick the acceptance criteria](issues.md#ticking-the-acceptance-criteria) | All | Evidence |
| Deploy | [Update the branch and pass on the decision brief](merging.md#who-merges). A person decides the merge | All | Harm |
| Deploy | [Clean up](merging.md#cleaning-up) after the merge, then ask whether to [archive the sessions](merging.md#archiving-the-sessions) | All | Harm |
| Any | [Write a progress note and push it](#stopping-with-unfinished-work) each time you stop | Unfinished | Harm |

- The rows are in the usual order. An order is fixed only where this file or a linked rule says so, such as with "before" or "after".
- What proves that a stage is done is in [handoffs.md](handoffs.md).
- In work with sub-issues, each sub-issue goes through the table by itself. The [parent issue](issues.md#parent-issues-and-sub-issues) does not. The size of the parent decides which documents there are, and [work-documents.md](work-documents.md) says which sub-issue writes and deletes each.
- A vulnerability that is fixed in private follows [its own steps](vulnerability-reports.md#fixing-it-in-private) where they differ.

## Reading before a change

This applies when the work adds to, changes or removes the behaviour of a feature that exists. It is about code, not documents.

- **Read the tests** of the part that will change. They say what it must do now.
- **Read the issue and the pull request behind the lines** that will change or go away. They say why.
- **If the work only adds something,** there may be no old line to follow. Search the closed issues once for the name of the feature, including those closed as not planned.

Old issues are history. Where one disagrees with a test, the test counts. If the change would undo something that was done or left out on purpose, and the new issue does not say so, ask before you build it.

Go from a line to its issue like this. The second command prints the description of the pull request, which names the issue:

```bash
git blame -w -C -L 40,60 <file>
gh api 'repos/{owner}/{repo}/commits/<commit>/pulls' --jq '.[] | "#\(.number) \(.title)\n\(.body)"'
gh api 'repos/{owner}/{repo}/issues/42' --jq '.title, .body'
```

- If the commit moved, formatted or rewrote the line without changing what it does, continue from the commit before it: `git blame -w -C <commit>^ -- <old-file>`.
- If the commit has no pull request or the pull request no issue, what you have found is all there is. Go on.

Search the closed issues like this:

```bash
gh search issues '<name of the feature>' --repo <owner>/<repo> --state closed
```

## Behaviour that no test covers

If no test covers the behaviour that the change could affect and that must stay the same:

1. Write a test of what the code does now. Cover only that behaviour, not the whole feature.
2. Run it on the code that you have not changed yet. It must pass.
3. Commit it before the change.

If the current behaviour looks wrong and no old issue explains it, say in a comment in the test that nobody has confirmed it, and open an issue. For a vulnerability, follow [vulnerability-reports.md](vulnerability-reports.md) instead.

If you cannot write such a test, such as because the behaviour depends on a system that you cannot reach, go on. Write `NOT TESTED` with the reason under [Verification](pull-requests.md#verification).

## A failure that was there before

Say that a failing test or check has nothing to do with your change only after you have run the same one on the code without your change and seen the same failure. Until then, treat it as caused by your change.

Whether a pull request with an old failure may be merged is in [merging.md](merging.md#before-merging).

## Stopping with unfinished work

Each time you stop while the work on the issue is not finished, do this before you end your turn. Waiting for a person's answer counts as stopping, because you cannot know whether that person comes back to the same session. Waiting for a subagent or a command that starts you again by itself does not. This is for the agent that is responsible for the issue. A subagent reports to that agent instead, and commits or pushes only if it was told to.

1. Put what a person has decided where it belongs, if it is not there yet: in `spec.md`, or in the issue if the work has no `spec.md`.
2. Commit the work with a [progress note](commits.md#unfinished-work). This includes a `spec.md` or `plan.md` that waits for a yes.
3. Push the branch. This needs no draft pull request. If the name of the branch has no issue number, as in some [cloud sessions](cloud-sessions.md#pull-requests), add the name to the description of the issue, above the closing line.

- **If nothing is new** since the last note, do nothing.
- **If a person said not to push yet,** follow that, and say in chat that the work is only on this computer.
- **With an open pull request,** do the same, but do not repeat what the pull request or its comments show. When only the decision to merge is left, the work is finished and needs no note.
- **For a vulnerability that is fixed in private,** the note is a [comment on the advisory](vulnerability-reports.md#work-size-risk-and-documents), and so is what a person has decided.

### Failed attempts

- **While a problem is open,** the note names every failed attempt at it. Once it is solved, name only an attempt that the next agent would probably repeat.
- Say what you tried and what you saw. Call a cause that you did not prove a guess.
- Repeat what still matters from the note before, because the next session starts from the last one.
- **When the work is done,** put an attempt under [Tradeoffs](pull-requests.md#description) only if a person needs it for the decision or later work would probably repeat it. The others stay in the old commits.

## Continuing unfinished work

When a person asks you to go on with an issue, the status `In progress` does not stop you.

1. Find the branch by the number of the issue, with `git fetch origin` and `git branch -a --list '*/42-*'`. If there is none, look for a name in the description of the issue. [Enter its worktree](branches.md#starting) and get its newest commits.
2. Read the issue, the commits of the branch from the last one back, and `spec.md`, `plan.md` and the pull request if they exist:

   ```bash
   git log origin/main..HEAD
   gh api 'repos/{owner}/{repo}/pulls?head={owner}:<branch>&state=all' --jq '.[] | [.number, .state, .title] | @tsv'
   ```

3. Treat a note as a claim. Compare it with the files and with `git status`, and run the checks that it names again before you rely on them.
4. Count a yes from a person only if `spec.md`, the issue or the pull request records it. Otherwise ask that person.

For a vulnerability that is fixed in private, the [comments on the advisory](vulnerability-reports.md#work-size-risk-and-documents) take the place of the issue, `spec.md` and `plan.md` in these steps. Find the branch in the private fork.

## Lasting lessons

Before you ask for review, ask yourself once: did this work show something that later work needs, and that the code, the tests and the tools do not already say? Often there is nothing. Then write nothing.

| What it is | Where it goes | Who decides |
|---|---|---|
| A fact that belongs to this work | The document that already covers the subject, in the same pull request | A person, at the merge |
| Any other fact | A new issue | A person, by asking for the work |
| A new rule, or a rule whose meaning changes | A proposal in chat, and an issue if the person agrees. If a tool can check it, propose the check instead | A person, before you open the issue |

If you cannot tell a fact from a rule, treat it as a rule.

**Why:** Wongchon deletes the spec of a feature when its work is done, so the tests and the old issues are what is left to explain it. A model cannot guess that. The lookup is narrow because history that fits the change helped in studies, while agents that chose it by themselves gained nothing in one. One search is a guess, and the trial project will test it. A test that passes before the change shows afterwards that nothing else broke, but it can also protect a fault, which is why one that nobody has confirmed says so. In one study, agents called 321 failures old or unrelated and had checked 23 of them. Before asking for review you read the whole diff once. There is no further step for checking your own work again, because a separate reviewer helped more in the studies that we found. The cost is one more file to read for each issue.

A progress note goes in a commit because that works with and without a `plan.md` or a pull request, stays next to the code and needs no cleaning up. Every stop counts, because an agent does not know which one is the last, and work on only one computer can be lost. In one study, notes saved the next agent 20% to 46% of its steps, but some agents trusted a note too much, so you check it first. Failed attempts have no file of their own, because it would go out of date. A person decides on new rules, because files with instructions tend to grow. No study that we found tests a commit as the place for notes, so the trial project will. The cost is a commit for each stop, and that unfinished work in a public repository can be read by everyone.

See [agents/repository-history-and-untested-code.md](../docs/research/agents/repository-history-and-untested-code.md), [agents/workflow.md](../docs/research/agents/workflow.md) and [agents/progress-notes-and-lasting-lessons.md](../docs/research/agents/progress-notes-and-lasting-lessons.md).
