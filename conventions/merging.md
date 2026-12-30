# Merging

Squash merge is the only way to merge a pull request, so each one becomes a single commit on `main`. The [repository settings](repository-settings.md#general-settings) turn off the other ways.

## Ready to merge

A pull request is **ready to merge** when the agent has done its part and only the decision of a person is left. Check every point on the last commit before you say so. A point with a condition applies only to such work. For the pull request of a release, [releases.md](releases.md#preparing) says which points it leaves out.

1. **The change is finished.** Everything under [Before asking for review](pull-requests.md#before-asking-for-review) was checked, and repeated after each fix as that section says. This covers the tests, the evidence and each yes that the work needed.
2. **The [agent's review](pull-requests.md#the-agents-review) has ended,** with its look at [security](../REVIEW.md#security), unless the change skips that review. [Late fixes](pull-requests.md#late-fixes) were checked where the rules ask for it. If a person asked for a [review command](pull-requests.md#review-commands), its findings are posted.
3. **Every comment has been [answered and resolved](pull-requests.md#comments),** including the `(non-blocking)` ones. The only ones that may stay open are those that the rules [leave to the person](#what-the-person-decides).
4. **No reviewer's "Request changes" is open.** That reviewer has approved since, or the review was dismissed because a person with write access decided so. An agent never dismisses one without [asking first](../AGENTS.md#when-to-ask). See [pull-requests/approvals-and-unresolved-comments.md](../docs/research/pull-requests/approvals-and-unresolved-comments.md).
5. **The branch [contains the latest `main`](branches.md#updating-from-main), and the check named `check` passes** on its last commit. You have corrected [what the new commits made wrong](branches.md#what-the-new-commits-made-wrong) in your own work. For a [vulnerability fixed in private](#a-vulnerability-that-is-fixed-in-private), where it cannot run, that section says what to do instead.
6. **The title follows the [subject format](commits.md#subject),** and the description matches the final code.
7. **Every acceptance criterion in the issue is [ticked](issues.md#ticking-the-acceptance-criteria),** or stays open for one of the reasons given there.
8. **No line under Verification says `FAILED`.** The one exception is a check that is not part of the check named `check`, such as one done by hand, if it also fails on `main` and this change does not make it worse. The line must say so, and the failure must have its own issue. For a failure in `mise run check`, [fix `main` first](#when-mise-run-check-fails-on-main), unless the change is a [vulnerability fixed in private](#a-vulnerability-that-is-fixed-in-private).
9. **The [decision brief](pull-requests.md#the-decision-brief) fits the last commit.** It names every `(blocking)` comment that the person has to settle from it, and every `NOT TESTED` and `FAILED` line. This includes every criterion that stays open, because each one has such a line.

GitHub enforces only a part of this list, with the [ruleset on `main`](repository-settings.md#the-ruleset-on-main).

### What the person decides

- **Every open comment first.** A `(blocking)` one is open if the two agents disagree about it, if it is left after the last [round](pull-requests.md#rounds) or the check of [late fixes](pull-requests.md#late-fixes), or if it is a wrong finding of a [review command](pull-requests.md#review-commands). The person settles it from the brief. The agent writes the answer under it, with `Requested by` in the [closing lines](../REVIEW.md#closing-lines), and resolves it. If the person asks for a fix, that is a late fix. A comment by a person on a line or a file stays open until [that person confirms the answer](pull-requests.md#comments). The brief does not name it, so ask for it in chat when you say that the pull request is ready. A yes to the merge does not take its place, but still counts after the confirmation if no commit was added. Nothing is merged while a comment is open.
- **Then the merge.** With the yes, the person also accepts every `NOT TESTED` line, every criterion that stays open and a `FAILED` line from point 8, as the brief names them.
- **In a team,** another person [reviews](pull-requests.md#the-humans-review) before that.

**After a [rollback](rollbacks.md#after-a-rollback)** in a project that deploys each merge, merge only the revert or the fix while automatic deployments are on. Other pull requests wait, because their merge would bring the bad change back.

## Done

The work on an issue is **done** when nothing is left to do for it:

1. **The pull request is merged, and the issue is closed.**
2. **Every acceptance criterion is settled.** It is ticked, or it stays open for one of the [reasons in the issue rules](issues.md#ticking-the-acceptance-criteria) and what they ask for has been done, such as an issue for a check that is only possible later.
3. **The [clean-up](#cleaning-up) is finished.**

Some work ends in another way:

| Work | Ready to merge | Done |
|---|---|---|
| A [parent issue](issues.md#parent-issues-and-sub-issues) | Never, because it has no pull request. Each sub-issue follows the two lists above | Every sub-issue is closed, the documents are deleted, every criterion is ticked or [accepted by the person as open](issues.md#ticking-the-acceptance-criteria), and the person has closed the issue |
| An [issue that is only a check](issues.md#an-issue-that-is-only-a-check) | Never, because it has no pull request | The result is in a comment, the issue for the check is closed, and one of these is true: the box in the first issue is ticked, an issue for the fix is open, or a person has decided about a criterion that nobody can check |
| A change [without an issue](issues.md#when-an-issue-is-required) | The points on an issue and its criteria do not apply | It is merged, and the clean-up is finished. A bot removes its own branch |
| A [vulnerability that is fixed in private](vulnerability-reports.md#fixing-it-in-private) | The advisory takes the place of the issue, and its comments hold the acceptance criteria, if there are any. Each one is checked but not ticked, because [these comments are not edited](vulnerability-reports.md#work-size-risk-and-documents) | It is merged, the clone is deleted, the advisory is published, and the issues that [waited for that](pull-requests.md#outdated-statements-in-an-open-issue) are corrected |
| A [release](releases.md) | The points on the agent's review, on an issue and on the decision brief can fall away, [as its rules say](releases.md#preparing) | The version is [published](releases.md#publishing-and-checking), its milestone is closed, and the clean-up is finished |
| [Cancelled work](cancelled-work.md) | Never | Never. It ends when its issue is closed and its branch and worktree are removed |

**A release is not part of either point for the work on an issue.** Only the advisory of a fix in private can have to wait for one, because it is published [when people can get the fix](vulnerability-reports.md#fixing-it-in-private). One release can cover several issues, and [handoffs.md](handoffs.md#the-handoffs) says how to see whether a closed issue has reached users.

**Why:** the rules used "finished" for four different moments, from before the review to after the clean-up. An agent could then stop too early, or say that work was over while a check was still ahead. There are two points because the second needs the decision of a person, and the first does not. "Ready to merge" therefore holds nothing that waits for the person who decides the merge. Another person who reviews can still hold it up. Both lists stand here, and not in a file of their own, because an agent reads this file for every issue anyway. In several benchmarks, agents stopped too early, but we found no study that tests a definition of done, and checking the own work against a list did not help in the closest one. The lists therefore do not replace the review by another agent and the decision of a person. That they help at all is a guess that the trial project will test. The cost is about 5,600 characters more in this file. See [work-tracking/definitions-of-done.md](../docs/research/work-tracking/definitions-of-done.md).

## When `mise run check` fails on `main`

`mise run check` can fail for a reason that has nothing to do with the work on a branch, such as a date in a test that has passed. A branch with that failure cannot be merged until `main` is fixed, so the fix comes first, in an issue and a pull request of its own. This is the same in a repository [without a ruleset](repository-settings.md#without-a-ruleset).

An agent that meets such a failure does this:

1. **Show that `main` fails too.** Run the check on the latest `main` in a temporary worktree, and compare the failures. If the check needs a file that Git ignores, [provide it](branches.md#files-that-git-ignores) there too, because a failure that comes only from a missing file is not the same failure. If the check uses a database that your branch has changed, give the temporary worktree another one, or your own change can make `main` fail too. Run this in the worktree of your branch:

   ```bash
   git fetch origin main
   git worktree add --detach ../42-main origin/main
   # Provide the ignored files that the check needs in ../42-main
   mise -C ../42-main run --continue-on-error check
   # Remove what you made only for this check, such as a database
   git worktree remove ../42-main
   ```

   Go on with these steps only if you see the same failure there. If `main` passes and your branch does not contain the latest `main`, [update the branch](branches.md#updating-from-main) and run the check again, because the failure may already be fixed.
2. **Find the issue for it, or open one.** One issue covers everything that makes the check fail on `main`, because a fix for only a part could not be merged. One failure can hide another, so add any that shows up later to the same issue. Open the issue even if the fix is [only a typo or a broken link](issues.md#when-an-issue-is-required), so that other work can wait for it.
3. **Mark your own issue as [blocked by](issues.md#work-that-waits-for-other-work) it,** with `gh issue edit 42 --add-blocked-by 43`. Tell the person, and offer to [start a new session](issues.md#one-issue-in-each-session) for the fix. Do not fix it on your branch.
4. **Go on with your own work and commit it,** but do not ask for a review or a merge yet. The [check before a push](../COMMANDS.md#git-hooks) stops a normal push, and you must not skip it. When you [stop](agent-workflow.md#stopping-with-unfinished-work), push it as unfinished work, which that check lets through.
5. **After the fix is merged,** [update your branch from `main`](branches.md#updating-from-main) and run the check again.

Every other open branch waits for the same fix and is then updated in the same way, by whoever works on it. Leave those branches alone.

**Why:** the ruleset and the Git hook let nothing through while the check fails, and letting old failures pass would also let new ones through. A fix inside other work would mix two purposes, and several branches could each fix the same thing. The cost is that all work waits for the fix, and a branch can go over its [two days](branches.md).

### A vulnerability that is fixed in private

A fix for a [vulnerability in private](vulnerability-reports.md#fixing-it-in-private) does not wait for `main`. The agent does this instead:

1. Show that `main` fails too, as in step 1 above, but take `main` from the repository itself, because the one in the private fork may be out of date. Fetch it with `git fetch https://github.com/OWNER/REPO.git main`, and use `FETCH_HEAD` in place of `origin/main`. If that `main` passes and your branch does not contain it, merge `FETCH_HEAD` into the branch and run the check again, because the failure may already be fixed.
2. Find or open the issue for the failure, as in step 2 above, and do not mention the vulnerability or the private fix there. If the failure itself would show the weakness, open no issue. Put it in a [comment on the advisory](vulnerability-reports.md#work-size-risk-and-documents) instead, and tell the maintainer in chat.
3. Run `mise run --continue-on-error check` on the branch with the fix as well, and compare the two results. A command such as `lint` can be a list that stops at the first failure, so run the rest of that list in `mise.toml` one by one. Fix every failure that is not on `main`, and write `NOT TESTED` for anything that you could not run.
4. Write the failure that is also on `main` as `FAILED` under [Verification](pull-requests.md#verification), and say that `main` has it too. The maintainer decides at the merge whether to accept it.

If the check before a push stops the push to the private fork, push the work as [unfinished work](commits.md#unfinished-work), with an empty commit if nothing is left to commit. The [one commit](vulnerability-reports.md#one-commit-before-the-merge) before the merge has a way of its own. The review goes on as usual.

**Why:** the check cannot run for such a fix, which is merged [past the ruleset](vulnerability-reports.md#merging-past-the-ruleset) in any case, and a vulnerability that stays open can do more harm than an old failure. The cost is that the old failure can still hide a new one, such as one that comes later in the same test.

## Who merges

A human decides every merge. There are two ways to do it, and both must give the [same commit](#the-commit-on-main). The one exception is the fix for a [vulnerability that is fixed in private](vulnerability-reports.md#fixing-it-in-private). The maintainer merges it on the page of the advisory, where GitHub runs no check, and [past the ruleset](vulnerability-reports.md#merging-past-the-ruleset). How others match the approval of a person to the risk is in [pull-requests/code-review.md](../docs/research/pull-requests/code-review.md).

For a [release](releases.md#what-the-yes-covers), one yes covers the merge and every step after it. The [release brief](releases.md#the-release-brief) takes the place of the decision brief, and the clean-up comes last.

### A human merges on GitHub

When everything else for [Ready to merge](#ready-to-merge) is true, the agent [updates the branch](branches.md#updating-from-main) if `main` has moved, waits for the check, and gives the human the link and a [decision brief](pull-requests.md#the-decision-brief) that fits the last commit.

The agent keeps watching the pull request while its session is open. When a session reopens, it checks the state first. After the merge, the agent [cleans up](#cleaning-up).

### An agent merges after a clear yes

**An agent never merges without a clear yes from a human in chat.** If there is any doubt, it asks.

1. Check that the local branch has nothing that was not pushed, with the two `git` commands under [Cleaning up](#cleaning-up).
2. If `main` has moved, [update the branch](branches.md#updating-from-main) and wait for the check. If `main` moves again after the yes, do the same and ask again, because the last commit has changed. For a release, [prepare it again](releases.md#what-the-yes-covers) instead, because the version would hold more.
3. Check that the commit in the first line of the [decision brief](pull-requests.md#the-decision-brief) is the last commit of the pull request (`headRefOid`), and that the brief calls no finding open that has been fixed since, such as in the description, where a fix makes no commit. If either is wrong, bring the brief up to date first, as that section says. Then give the person the brief in chat, with the link and title of the pull request. Settle anything else that it asks first. Then ask whether to merge it.
4. Wait for the answer. A yes covers one pull request in its current state. "OK" or "carry on" counts only as the answer to that question.
5. Merge the commit named in that brief. Do not look it up again, because it may have changed. GitHub does not accept a short ID here. Run the command in the [worktree](branches.md#one-worktree-for-each-branch) of the branch, where it deletes only the remote branch:

   ```bash
   gh pr merge 57 --squash --delete-branch --match-head-commit <full-commit-id>
   ```

6. [Clean up](#cleaning-up).

If there are new commits, ask again. Never use `--admin` or `--auto`.

### Cleaning up

For a vulnerability that is fixed in private, the agent [deletes the clone](vulnerability-reports.md#deleting-the-clone) of the private fork, with checks of its own. After any other merge, it removes the [worktree](branches.md#one-worktree-for-each-branch) and the branch:

1. Check that the pull request is merged, with `gh pr view 57 --json state`, and that the local branch has nothing that was not pushed. The pull request must contain its last commit, but can also have a newer one from an update on GitHub. The second `git` command fails if something is missing:

   ```bash
   git fetch origin pull/57/head
   git merge-base --is-ancestor <local-branch> FETCH_HEAD
   ```

2. List what is left in the worktree:

   ```bash
   git status --short --ignored=matching --untracked-files=all
   ```

   This shows an ignored folder only as one line. List the files in it, unless a command can make the whole folder again, such as `node_modules`.

   Git deletes ignored files without a warning, so ask first if there is one that no command can make again, such as `.env`. The exception is a [copy that you made](branches.md#files-that-git-ignores) and that is still the same as the original, which `cmp .env <main-checkout>/.env` shows by printing nothing. Then remove what you [made for this issue outside the worktree](branches.md#files-that-git-ignores), such as a database, while you can still look up its name.
3. Leave the worktree. In Claude Code, call the `ExitWorktree` tool with `keep`, because it does not remove a worktree that Git created. See [agents/claude-code-worktrees.md](../docs/research/agents/claude-code-worktrees.md).
4. From the main checkout, remove the worktree and then the local branch:

   ```bash
   git worktree remove .claude/worktrees/42-reset-password-link
   git branch -D feat/42-reset-password-link
   ```

   Git refuses to remove a worktree that has changed or new files. Ask then, and never use `--force`. `git branch -d` refuses because Git does not recognise a squashed branch as merged.
5. Delete the remote branch if it is still there.
6. Check any acceptance criterion that was [left for after the merge](issues.md#ticking-the-acceptance-criteria). If the check is not possible yet, open an [issue for it](issues.md#an-issue-that-is-only-a-check).
7. If a next version is planned, [add the issue to its milestone](milestones.md#what-goes-in-it), and rename the milestone if the change [makes the number higher](version-numbers.md#what-is-merged-leads).

Do not update `main` in the main checkout, because a person or another session may be using that folder. Tell the person in chat to run `git pull --ff-only` there when it is on `main`. A new session that starts in that folder reads `AGENTS.md` from it, so it follows the old rules until then.

If the pull request was closed without merging, delete nothing and ask. After a yes, follow the steps for [removing a branch that is not merged](cancelled-work.md#removing-a-branch-and-its-worktree).

### Archiving the sessions

A session [works on one issue only](issues.md#one-issue-in-each-session), so nobody needs it once the work on that issue is [done](#done), or once cancelled work has ended, as the table there says. Until then, do not offer to archive anything.

1. Find every session that worked on the issue, by its pull request, branch and title. A session can be linked to the pull request of another issue, so do not go by that alone. Claude Code's desktop app lists only the 20 most recent sessions unless you ask for more. It leaves out the current session, and those in the cloud, the terminal or VS Code.
2. Find the side sessions that could be archived too. In the desktop app, these are nested under another session, because that session started them or because a person placed them there. They are archived with it if they share its worktree, or are idle and have no open pull request. The app does not know whether their work is done. We have not tested this for one that a person placed there.
3. If a side session belongs to other work that is not done, move it to the top level and leave it out. If you cannot move it, tell the human in step 5 that its work is not done and that it may be archived too.
4. If any of these sessions has a worktree that the clean-up did not cover, check what is left in it first. Archiving can delete the worktree, including ignored files such as `.env`.
5. Ask the human once, in chat, whether to archive these sessions. Name each one, including the current session and the side sessions, and every file that would be lost. List separately any session that you cannot place, and say which kinds you could not see.
6. **Archive nothing without a clear yes from the human in chat.** In some permission modes, Claude Code archives without asking. Check first that none of them still waits for an answer. The desktop app refuses to archive a session whose question from a tool is open, but one that asked in plain text has ended its turn and probably looks idle to the app. Archive the current session last, because that ends it.

If you have no tool for archiving, tell the human which sessions to archive by hand. If the answer is no, do not ask again.

The desktop app can also archive a session by itself when its pull request merges or closes. Do not rely on that setting for this, because it does not wait for the clean-up, which includes the criteria that are checked after the merge.

**Why:** sessions whose work is done hide the ones that still need attention. The agent asks first because someone may still want to continue the conversation. See [agents/claude-code-session-archiving.md](../docs/research/agents/claude-code-session-archiving.md).

## The commit on `main`

The repository is set to use the pull request title as the commit subject and to leave the body empty. GitHub adds the pull request number to the subject, and the co-authors to the body:

```text
feat: add a password reset link (#57)

Co-authored-by: Claude <noreply@anthropic.com>
```

- GitHub takes the co-author from the [checkpoint commits](commits.md#co-author-line), and writes `Co-authored-by` in its own spelling.
- Do not use `--subject` or `--body`, and do not edit the message on GitHub. The pull request number or the co-authors can be lost.

Two of the [repository settings](repository-settings.md#general-settings) produce this message. They do not apply to a [vulnerability that is fixed in private](vulnerability-reports.md#one-commit-before-the-merge). Its commit always has the subject `Merge commit from fork`. See [security/private-vulnerability-reporting.md](../docs/research/security/private-vulnerability-reporting.md).

**Why:** you can commit as often as you like while working, and `main` still shows one commit per reviewed task. Undoing a task, or copying a fix to an older version, takes one commit. The number in the subject leads to the pull request, which explains the change in full. See [pull-requests/merge-methods.md](../docs/research/pull-requests/merge-methods.md).
