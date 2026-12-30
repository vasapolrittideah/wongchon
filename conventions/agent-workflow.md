# Agent workflow

This is the way of one issue from the start until the work on it is [done](merging.md#done), for the agent that works on it. The table names the steps on that way and links to the rule for each. The sections below it hold the rules that are written only here. The rules in [AGENTS.md](../AGENTS.md) that apply all the time, such as those on research and on when to ask, are not repeated.

What no rule fixes is up to you, such as in which order you read the code, how you [split the build](#working-with-subagents), and when you run the tests on the way.

## The steps

A step is required only if it meets one of the exceptions in [principle 2](../docs/principles.md#2-strict-about-results-free-in-the-way-of-working). The last column says which one:

- **Agreement:** a model cannot guess it.
- **Harm:** it prevents harm that is hard to undo or that reaches the work of others.
- **Evidence:** the step is itself the proof.

| Stage | Step | Which work | Exception |
|---|---|---|---|
| Start | Check that you [may start](issues.md#starting-on-an-issue), and set the [status](issues.md#status) | All | Harm |
| Start | Create or enter the [worktree](branches.md#one-worktree-for-each-branch), and [name the branch](branches.md#names) | All | Harm |
| Start | Find out [what a proposal for a tech stack needs](tech-stack.md#what-to-know-first) | Work with such a proposal | Agreement |
| Design, or Build if the work is small | [Read why the feature is as it is](#reading-before-a-change), before you design or change it | A feature that exists. For a new one, only follow the code around it | Agreement |
| Design | [Propose the tech stack and the code structure](tech-stack.md) in `spec.md` | The first work that writes code in a project, and work that adds or changes one of the [six points](tech-stack.md#what-the-proposal-covers) | Agreement |
| Design | Write [`intent.md` and `spec.md`](work-documents.md#writing-them), and wait for a yes | `intent.md`: large. `spec.md`: medium and large | Agreement |
| Design | Keep a [prototype](prototypes.md#the-limits) within its limits, and ask first for anything beyond them | Medium and large, only with a prototype | Harm |
| Build | Write [`plan.md`](work-documents.md#planmd), and check that it is ready | Medium and large | Agreement |
| Build | [Push the branch](work-documents.md#writing-them) with `plan.md` | Medium and large | Harm |
| Design, or Build if the work is small | Write the [plan for a rollback](rollbacks.md#a-plan-for-a-rollback) | Work that the rollback command alone cannot put back in full | Harm |
| Build | Wait for a [yes to the plan](../AGENTS.md#when-to-ask), and [record it](work-documents.md#recording-a-yes) | Risk level High, whatever the size | Harm |
| Build, or Design if the work is large | [Delete the prototype](prototypes.md#the-steps) | Medium and large, only with a prototype | Agreement |
| Build | [Test the current behaviour](#behaviour-that-no-test-covers) before you change the code | Behaviour that must stay the same and that no test covers | Evidence |
| Build | Commit a [failing test](commits.md#a-failing-test-for-a-bug) before the fix | Bugs that a test can show | Evidence |
| Build | Write a [test for each criterion about behaviour](tests.md#tests-for-the-criteria), from the criterion and not from the code | Features | Evidence |
| Build | [Ask before you weaken a test](tests.md#weakening-a-test), or correct one [without a source](tests.md#a-test-that-is-itself-wrong) that says it is wrong | All | Harm |
| Build | [Ask before you weaken a check](quality-bar.md#weakening-a-check), need an [exception](quality-bar.md#exceptions) to one, or silence a finding [without a source](quality-bar.md#a-finding-that-is-wrong) that says it is wrong | All | Harm |
| Build | [See a check fail](quality-bar.md#testing-a-check) before you rely on it | Work that adds a check, or changes its command, its settings or how CI runs it | Evidence |
| Build | Write the [target, what must not get worse, the way of measuring with the first values, and the limit](measured-goals.md#before-the-first-change) in the issue before the first change | Work with a number as its goal | Agreement, and evidence for the first values |
| Build | Build, with a [commit](commits.md#checkpoint-commits) after each finished piece | All | Agreement |
| Build | Ask as soon as you know that [nobody can ever check a criterion](issues.md#ticking-the-acceptance-criteria) | All | Agreement |
| Build | [Correct `spec.md` or `plan.md`](work-documents.md#departing-from-them) in the same commit as work that departs from it | Medium and large | Agreement |
| Build | Let [only one agent at a time](#working-with-subagents) change files | All | Harm |
| Build | [Ask before you copy an ignored file](branches.md#files-that-git-ignores) that gives access to production, or if you cannot tell | Work that needs a file that Git ignores | Harm |
| Build | Correct the issue and tell the person when the [work size](issues.md#work-size) or the [risk level](issues.md#risk-level) turns out higher, and stop where the linked rule says so | All | Harm |
| Build | [Prove that a failure is old](#a-failure-that-was-there-before) before you say so | All | Evidence |
| Build | [Fix `main` first](merging.md#when-mise-run-check-fails-on-main), in an issue of its own, when `mise run check` fails there too | All | Harm |
| Build | [Scan for secrets](secrets.md) before you push a cherry-pick, a revert, a rebase or a `git am` | All | Harm |
| Build | Have a new agent [try a changed rule](work-documents.md#planmd) on made-up cases | Medium and large work that changes the meaning of a rule or instruction for agents | Evidence |
| Build | [Stop at the target or at the limit](measured-goals.md#when-to-stop), and ask if the work is not finished | Work with a number as its goal | Agreement |
| Build and later | [Stop trying and ask](#when-a-problem-does-not-give-way) when a problem does not give way | All | Agreement |
| Verify | [Use the product and collect the evidence](evidence.md) that the finished change works | All. The product only for a change to it that is not Low | Evidence |
| Verify | [Measure the result anew](measured-goals.md#the-finished-work), against the code without the work | Work with a number as its goal | Evidence |
| Verify | [Delete the documents](work-documents.md#deleting-them), after moving what still matters | Medium and large | Agreement |
| Verify | Look once for a [lasting lesson](#lasting-lessons) | All | Agreement |
| Verify | [Check your own work](pull-requests.md#before-asking-for-review) | All | Evidence |
| Verify | Open the [pull request](pull-requests.md#description), and check the [status](issues.md#status) of the issue | All | Agreement |
| Verify | Say in the pull request, and in its [notes block](pull-requests.md#the-notes-block), what users have to do | Breaking changes. The block only in a project with releases | Agreement |
| Verify | Have [a new agent review it](pull-requests.md#the-agents-review) | All, unless meaning and behaviour stay the same | Evidence |
| Verify | [Let a review command only report](pull-requests.md#review-commands), and keep a vulnerability that `main` has too out of the public | Only when a person asks for `/code-review` or a similar command | Harm |
| Verify | [Search the earlier reviews](../REVIEW.md#finding-out-whether-a-problem-has-come-back) for each kind of problem that the review found | Reviews that found a real problem | Agreement |
| Verify | [Tick the acceptance criteria](issues.md#ticking-the-acceptance-criteria) | All | Evidence |
| Verify | Check that the pull request is [ready to merge](merging.md#ready-to-merge) | All | Evidence |
| Deploy | [Update the branch and pass on the decision brief](merging.md#who-merges). A person decides the merge | All | Harm |
| Deploy | [Clean up](merging.md#cleaning-up) after the merge | All | Harm |
| Deploy | Check the criterion in the clean-up, or open an [issue for the check](issues.md#an-issue-that-is-only-a-check) | Work with a criterion that can only be checked after the merge | Evidence |
| Deploy | Check that the work is [done](merging.md#done), then ask whether to [archive the sessions](merging.md#archiving-the-sessions) | All | Agreement |
| Deploy | Fix the problem on `main` first, then make a [release branch](releases.md#a-fix-to-an-older-version) from the last tag of that line. Delete it once the version is published, and add its notes to `main` with the next release | Releases that fix an older version | Agreement |
| Deploy | [Prepare the release](releases.md#preparing) in a session of its own: compare the milestone, move its open issues, correct the [notes blocks](pull-requests.md#the-notes-block), and let the [release tool](releases.md#the-release-tool) raise the number and write the [notes](releases.md#release-notes) | Releases | Agreement |
| Deploy | [Practise the rollback](rollbacks.md#practising) if it is due. In a project that deploys each merge, only [propose it](rollbacks.md#a-project-without-releases) in the decision brief | Releases, and work that is deployed with its merge | Evidence |
| Deploy | Show the [release brief](releases.md#the-release-brief), and wait for [one yes](releases.md#what-the-yes-covers) before anything is merged, tagged or published | Releases | Harm |
| Deploy | Write the yes, and each step that is done, in the [comment with the brief](releases.md#what-the-yes-covers) | Releases | Evidence |
| Deploy | Check [five conditions](releases.md#setting-the-tag) before you set the tag | Releases | Harm |
| Deploy | Set the [second tag](version-numbers.md#the-tag) on the same commit | Releases of a Claude Code plugin | Agreement |
| Deploy | [Publish the version](releases.md#publishing-and-checking). For a Claude Code plugin, that is [moving `stable`](releases.md#a-claude-code-plugin), unless a higher version is already released | Releases | Agreement |
| Deploy | [See that people can get the version](releases.md#publishing-and-checking) before you call it published | Releases | Evidence |
| Deploy | Make the [release on GitHub](releases.md#the-release-on-github) with the same notes, and see whether the right version is the latest | Releases | Agreement |
| Deploy | [Close the milestone](milestones.md#at-a-release) once the version is published, and clean up | Releases | Agreement |
| Any | Look for [what the new commits on `main` made wrong](branches.md#what-the-new-commits-made-wrong) in your own work when you update the branch | All | Evidence |
| Any | [Ask before a risky command](risky-commands.md), after finding out what it reaches | All | Harm |
| Any | Keep data about people out of an issue about a [problem in production](production-problems.md), and treat a cause that an agent without a person has found as a guess | Problems that real users have | Harm |
| Any | Wait for a person's order before a [rollback](rollbacks.md), and look for a reason not to roll back at once | Bad changes that reached production | Harm |
| Any | Wait for a [yes before you cancel work](cancelled-work.md#the-question), and then clear up what is left of it | Work that ends for good before it is finished | Harm |
| Any | [Write a progress note and push it](#stopping-with-unfinished-work) each time you stop | Unfinished | Harm |

- The rows are in the usual order. An order is fixed only where this file or a linked rule says so, such as with "before" or "after".
- What proves that a stage is done is in [handoffs.md](handoffs.md).
- In work with sub-issues, each sub-issue goes through the table by itself. The [parent issue](issues.md#parent-issues-and-sub-issues) does not. The size of the parent decides which documents there are, and [work-documents.md](work-documents.md) says which sub-issue writes and deletes each.
- A vulnerability that is fixed in private follows [its own steps](vulnerability-reports.md#fixing-it-in-private) where they differ.
- A release has no issue and does not go through the table. [releases.md](releases.md#the-steps) has all of its steps in order. The table names those that no other work has. The rows for any stage still apply.
- An [issue that is only a check](issues.md#an-issue-that-is-only-a-check) does not go through the table. That section names its steps, but the rows for any stage still apply.

## Working with subagents

You are responsible for the whole issue, including what a subagent writes.

**Use a subagent for these jobs:**

- Research on [outside facts](../AGENTS.md#how-to-work).
- Each round of the [agent's review](pull-requests.md#the-agents-review), and each look at new commits or check of [late fixes](pull-requests.md#late-fixes) that the rules ask for.
- Trying a [changed rule](work-documents.md#planmd) on made-up cases.
- The attempt by a new agent [after three failed attempts at a problem](#after-three-attempts).

**Only one agent at a time changes files for an issue.** While a subagent works on a task that changes files, do not change any for that issue yourself, and do not give another agent such a task.

- This also applies when the agents change different files, or work in different worktrees.
- A command that changes files, such as `mise run format`, counts too. Files that Git ignores and files outside the repository do not count.
- Reading has no limit, even while another agent is changing files.
- If parts of the work are worth building at the same time, [split them into sub-issues](issues.md#parent-issues-and-sub-issues). Each one then has a branch and a worktree of its own, and one agent at a time that changes files.

**What no rule fixes is up to you,** such as whether you hand over a part of the build, let a subagent explore the code, or ask another model for advice. No step asks for advice.

## Reading before a change

This applies when the work adds to, changes or removes the behaviour of a feature that exists. It is about code, not documents. The last point below also applies to a new feature in a project that already has code.

- **Read the tests** of the part that will change. They say what it must do now.
- **Read the issue and the pull request behind the lines** that will change or go away. They say why.
- **If the work only adds something,** there may be no old line to follow. Search the closed issues once for the name of the feature, including those closed as not planned.
- **Follow what the code around it does.** If the code does the same thing in ways that contradict each other, and your work depends on it, ask.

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

If the current behaviour looks wrong and no old issue explains it, say in a comment in the test that nobody has confirmed it, and open an issue.

If you cannot write such a test, such as because the behaviour depends on a system that you cannot reach, go on. Write `NOT TESTED` with the reason under [Verification](pull-requests.md#verification).

**If the current behaviour may be a vulnerability, do none of this in public.** A test, a comment, an issue or a `NOT TESTED` line would show the weakness to everyone. Follow the rules for [a vulnerability that we find ourselves](vulnerability-reports.md#when-we-find-one-ourselves) instead.

## A failure that was there before

Say that a failing test or check has nothing to do with your change only after you have run the same one on the code without your change and seen the same failure. Until then, treat it as caused by your change.

Whether a pull request with an old failure may be merged is in [merging.md](merging.md#ready-to-merge).

## When a problem does not give way

Stop trying to solve a problem in either of these cases:

- **Someone else has to solve it.** You have evidence that you cannot remove the obstacle within what you are allowed to do, such as a missing permission, or a missing secret that you may not [provide yourself](branches.md#files-that-git-ignores). Ask at once. If the obstacle may be temporary, such as a lost connection, try the same thing once more first, and ask if it fails again.
- **Three attempts in a row failed without progress.** This covers every problem that you could solve yourself. Go on with [the new agent](#after-three-attempts).

Count like this:

- **A problem** is one check that does not pass, whatever error it shows. A check is anything that you can repeat and that gives a clear result, such as a command or a look at a page. One command is one check, however many tests or steps it runs. Running only a part of it, such as a single test, is still the same problem.
- **An attempt** is one or more changes meant to solve the problem, and then the same check. It has failed if the check still does not pass. These are not attempts: the change after which the check failed for the first time, reading code, adding a log, going back to an earlier state, and running the check again without a new change.
- **Progress** is a better result than the best one so far, starting from the one before the first attempt. Better means that the check gets further, or that it gets as far with fewer failures. Everything that passed at the best result must still pass. A different error alone is not progress, and neither is a new idea about the cause.
- After an attempt with progress, the count is zero again. It is also zero after a person has said how to go on, and the next result is then the one to compare with.
- The count belongs to the problem. It goes on in a subagent and in a new session.

A round of the [agent's review](pull-requests.md#rounds) is not an attempt. If a check fails for the first time after the fix for a finding, that is a new problem with a count of zero.

This does not cover the changes that you try in work with a number as its goal, such as making something faster. They have [a limit of their own](measured-goals.md#when-to-stop).

### After three attempts

1. Start one new agent that uses the same model as you and has not seen your conversation. It works in the same worktree and keeps the changed code, but may undo your changes. Tell it the goal, the check, and for each attempt what was changed and what the check showed. Do not tell it what you think the cause is.
2. It makes one attempt and reports back. If the check passes, or there is progress and the count is zero again, you go on with the work.
3. If not, ask the person.

A problem gets a new agent only once, even after a person has answered. If its count reaches three again, or if you cannot start a new agent, ask the person at once.

### What to tell the person

Write a message in chat from which the person can decide without reading the session:

1. **The problem:** the goal, the check and the error.
2. **What you tried:** one line for each attempt, with its result. Keep causes that you have proven apart from guesses.
3. **Where the work is:** what is done and checked, and what is left.
4. **What you need:** the options, the risk and, last, your recommendation. If the person has to solve it, say how you will know that you can go on.

### Until the person has decided

- Go on with work that does not depend on the answer. Make no further attempt at that problem, and do not get around it, such as by turning off a test or [making a check weaker](quality-bar.md#weakening-a-check).
- When no work is left that does not depend on the answer, [stop as with any unfinished work](#stopping-with-unfinished-work) and wait. The issue stays `In progress`.
- Silence is not a yes, and neither is an answer that decides nothing. Then ask again, with a clearer question.

## Stopping with unfinished work

Each time you stop before the pull request is [ready to merge](merging.md#ready-to-merge), do this before you end your turn. Waiting for a person's answer counts as stopping, because you cannot know whether that person comes back to the same session. Waiting for a subagent or a command that starts you again by itself does not. This is for the agent that is responsible for the issue. A subagent reports to that agent instead, and commits or pushes only if it was told to.

Work that ends for good instead of waiting is [cancelled work](cancelled-work.md) and follows its own rules.

1. Put what a person has decided where it belongs, if it is not there yet: in `intent.md` while you write that file, otherwise in `spec.md`, or in the issue if the work has no `spec.md`. A yes has [a place of its own](work-documents.md#recording-a-yes).
2. Commit the work with a [progress note](commits.md#unfinished-work). This includes a `spec.md` or `plan.md` that waits for a yes.
3. Push the branch. This needs no draft pull request. If the name of the branch has no issue number, as in some [cloud sessions](cloud-sessions.md#pull-requests), add the name to the description of the issue, above the closing line.

- **If nothing is new** since the last note, do nothing.
- **If a person said not to push yet,** follow that, and say in chat that the work is only on this computer.
- **With an open pull request,** do the same, but do not repeat what the pull request or its comments show. Once it is ready to merge, no note is needed.
- **For a vulnerability that is fixed in private,** the note is a [comment on the advisory](vulnerability-reports.md#work-size-risk-and-documents), and so is what a person has decided.
- **For an [issue that is only a check](issues.md#an-issue-that-is-only-a-check),** the note is a comment on the issue, because there is no branch.

### Failed attempts

- **While a problem is open,** the note names every failed attempt at it. It also says [how far the count is](#when-a-problem-does-not-give-way) and whether the new agent has already tried. Once it is solved, name only an attempt that the next agent would probably repeat.
- Say what you tried and what you saw. Call a cause that you did not prove a guess.
- Repeat what still matters from the note before, because the next session starts from the last one.
- **When the work is finished,** put an attempt under [Tradeoffs](pull-requests.md#description) only if a person needs it for the decision or later work would probably repeat it. The others stay in the old commits.

## Continuing unfinished work

When a person asks you to go on with an issue, the status `In progress` does not stop you.

To go on with a [cancellation](cancelled-work.md#after-the-yes) that was not completed, start from the comment that [records the yes](work-documents.md#recording-a-yes), and not from these steps. First [check who wrote it](cancelled-work.md#after-the-yes). A sub-issue that clears up after it has a branch of its own and follows them as usual.

1. Find the branch by the number of the issue, with `git fetch origin` and `git branch -a --list '*/42-*'`. If there is none, look for a name in the description of the issue. [Enter its worktree](branches.md#starting) and get its newest commits.
2. Read the issue, the commits of the branch from the last one back, and `intent.md`, `spec.md`, `plan.md` and the pull request if they exist:

   ```bash
   git log origin/main..HEAD
   gh api 'repos/{owner}/{repo}/pulls?head={owner}:<branch>&state=all' --jq '.[] | [.number, .state, .title] | @tsv'
   ```

3. Treat a note as a claim. Compare it with the files and with `git status`, and run the checks that it names again before you rely on them.
4. Count a yes from a person only if `intent.md`, `spec.md`, `plan.md`, the issue, the pull request or the entry of an [exception to a check](quality-bar.md#exceptions) [records it](work-documents.md#recording-a-yes). A progress note is not enough. Otherwise ask that person.

For a vulnerability that is fixed in private, the [comments on the advisory](vulnerability-reports.md#work-size-risk-and-documents) take the place of the issue, `spec.md` and `plan.md` in these steps, and a yes in a progress note there counts. Find the branch in the private fork.

## Lasting lessons

Before you ask for review, ask yourself once: did this work show something that later work needs, and that the code, the tests and the tools do not already say? Often there is nothing. Then write nothing. A problem that the review finds later [has a search of its own](../REVIEW.md#finding-out-whether-a-problem-has-come-back).

| What it is | Where it goes | Who decides |
|---|---|---|
| A fact that belongs to this work | The document that already covers the subject, in the same pull request | A person, at the merge |
| Any other fact | A new issue | A person, by asking for the work |
| A new rule, or a rule whose meaning changes | A proposal in chat, and an issue if the person agrees. If a tool can check it, propose the check instead | A person, before you open the issue |

If you cannot tell a fact from a rule, treat it as a rule.

**Why:** Wongchon deletes the spec of a feature when its work is finished, so the tests and the old issues are what is left to explain it. A model cannot guess that. The lookup is narrow because history that fits the change helped in studies, while agents that chose it by themselves gained nothing in one. One search is a guess, and the trial project will test it. A test that passes before the change shows afterwards that nothing else broke, but it can also protect a fault, which is why one that nobody has confirmed says so. In one study, agents called 321 failures old or unrelated and had checked 23 of them. An agent stops after three attempts because more of them bring less and less in studies of small tasks, and only without progress because a long run is not a sign of failure by itself. A model cannot guess when a person wants to be asked. A new agent gets the code and a short list of the attempts, but not the conversation. The studies point both ways: with the same model, keeping the code was better than starting from nothing, but a stronger model did best without it, and in another study the full log helped more than notes. We keep the code and the same model, because the first of these results is the closest to this case and the new agent may still undo the changes. The three attempts, the second try for a temporary obstacle and the one attempt by a new agent are guesses, and the trial project will test them. The cost is that an agent can ask too early about a bug with a single test, which shows no progress until it passes. Before asking for review you read the whole diff once, and [check for five gaps](pull-requests.md#before-asking-for-review) that reviews kept finding. There is no general step for checking your own work again, because a separate reviewer helped more in the studies that we found. The cost is one more file to read for each issue. Where instructions for one kind of work go is in [documents/locations-names-and-agent-reading.md](../docs/research/documents/locations-names-and-agent-reading.md).

A progress note goes in a commit because that works with and without a `plan.md` or a pull request, stays next to the code and needs no cleaning up. Every stop counts, because an agent does not know which one is the last, and work on only one computer can be lost. In one study, notes saved the next agent 20% to 46% of its steps, but some agents trusted a note too much, so you check it first. Failed attempts have no file of their own, because it would go out of date. A person decides on new rules, because files with instructions tend to grow. No study that we found tests a commit as the place for notes, so the trial project will test it. The cost is a commit for each stop, and that unfinished work in a public repository can be read by everyone.

Only one agent at a time changes files because changes that are not committed can be overwritten, and Git cannot bring them back. Two agents can also make choices that do not fit together, even in different files. In one study with two requirements that contradict each other, two parallel agents met both in 16% of the cases, two agents in turn in 54%, and one agent alone in 62%. When the requirements fit together, two parallel agents met both in 57% of the cases and one agent alone in 86%. The gap to two agents in turn, 77%, could be chance. The evidence on building in parallel is mixed. On whole programs it sometimes scored higher, mostly at about three to four times the cost. In a study of single issues in existing repositories, where each run had a time limit, a mode of Claude Code that starts many subagents solved 59% instead of 83%. Two other coding agents that started only one or two on average gained nothing, but we do not know whether those subagents wrote files. That one or two that write would gain little is therefore a guess. No step asks for advice, because an advisor raised the result of a strong model by less than two points at about twice the cost. The cost is that large work takes longer unless it is split.

See [agents/repository-history-and-untested-code.md](../docs/research/agents/repository-history-and-untested-code.md), [agents/when-to-stop-trying.md](../docs/research/agents/when-to-stop-trying.md), [agents/workflow.md](../docs/research/agents/workflow.md), [agents/progress-notes-and-lasting-lessons.md](../docs/research/agents/progress-notes-and-lasting-lessons.md) and [agents/subagents-and-advice.md](../docs/research/agents/subagents-and-advice.md).
