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
| Build | Wait for a [yes to the plan](../AGENTS.md#when-to-ask) | Risk level High, whatever the size | Harm |
| Build | [Test the current behaviour](#behaviour-that-no-test-covers) before you change the code | Behaviour that must stay the same and that no test covers | Evidence |
| Build | Commit a [failing test](commits.md#a-failing-test-for-a-bug) before the fix | Bugs that a test can show | Evidence |
| Build | Build, with a [commit](commits.md#checkpoint-commits) after each finished piece | All | Agreement |
| Build | [Prove that a failure is old](#a-failure-that-was-there-before) before you say so | All | Evidence |
| Verify | [Delete the documents](work-documents.md#deleting-them), after moving what still matters | Medium and large | Agreement |
| Verify | [Check your own work](pull-requests.md#before-asking-for-review) | All | Evidence |
| Verify | Open the [pull request](pull-requests.md#description), and check the [status](issues.md#status) of the issue | All | Agreement |
| Verify | Have [a new agent review it](pull-requests.md#the-agents-review) | All, unless meaning and behaviour stay the same | Evidence |
| Verify | [Tick the acceptance criteria](issues.md#ticking-the-acceptance-criteria) | All | Evidence |
| Deploy | [Update the branch and pass on the decision brief](merging.md#who-merges). A person decides the merge | All | Harm |
| Deploy | [Clean up](merging.md#cleaning-up) after the merge, then ask whether to [archive the sessions](merging.md#archiving-the-sessions) | All | Harm |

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

**Why:** Wongchon deletes the spec of a feature when its work is done, so the tests and the old issues are what is left to explain it. A model cannot guess that. The lookup is narrow because history that fits the change helped in studies, while agents that chose it by themselves gained nothing in one. One search is a guess, and the trial project will test it. A test that passes before the change shows afterwards that nothing else broke, but it can also protect a fault, which is why one that nobody has confirmed says so. In one study, agents called 321 failures old or unrelated and had checked 23 of them. Before asking for review you read the whole diff once. There is no further step for checking your own work again, because a separate reviewer helped more in the studies that we found. The cost is one more file to read for each issue. See [agents/repository-history-and-untested-code.md](../docs/research/agents/repository-history-and-untested-code.md) and [agents/workflow.md](../docs/research/agents/workflow.md).
