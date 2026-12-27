# Merging

Squash merge is the only way to merge a pull request, so each one becomes a single commit on `main`. The [repository settings](repository-settings.md#general-settings) turn off the other ways.

## Before merging

- The pull request has been [reviewed](pull-requests.md#review). Every comment has been [answered and resolved](pull-requests.md#comments), including the `(non-blocking)` ones.
- No reviewer's "Request changes" is still open. That reviewer has approved since, or a person with write access has decided to dismiss the review. An agent never dismisses one without [asking first](../AGENTS.md#when-to-ask).
- The branch [contains the latest `main`](branches.md#updating-from-main), and the check named `check` passes on its last commit.
- The title follows the [subject format](commits.md#subject), and the description matches the final code.
- The [acceptance criteria in the issue are ticked](issues.md#ticking-the-acceptance-criteria), except any that can only be checked after the merge.
- No line under Verification says `FAILED`. The one exception is a check that also fails on `main` and that this change does not make worse. The line must say so, the failure must have its own issue, and the human must accept it.
- The human knows about every `NOT TESTED` line and accepts it.

## Who merges

A human decides every merge. There are two ways to do it, and both must give the [same commit](#the-commit-on-main). The one exception is the fix for a [vulnerability that was reported in private](vulnerability-reports.md#fixing-it-in-private). The maintainer merges it on the page of the advisory, where GitHub runs no check.

### A human merges on GitHub

When the pull request is ready, the agent [updates the branch](branches.md#updating-from-main) if `main` has moved, waits for the check, and tells the human that it can be merged.

The agent keeps watching the pull request while its session is open. When a session reopens, it checks the state first. After the merge, the agent [cleans up](#cleaning-up).

### An agent merges after a clear yes

**An agent never merges without a clear yes from a human in chat.** If there is any doubt, it asks.

1. Check that the local branch has nothing that was not pushed, with the two `git` commands under [Cleaning up](#cleaning-up).
2. If `main` has moved, [update the branch](branches.md#updating-from-main) and wait for the check. If `main` moves again after the yes, do the same and ask again, because the last commit has changed.
3. Sum up the pull request in chat: the link and title, the full ID of the last commit (`headRefOid`), Risks, and every `FAILED` and `NOT TESTED` line. Then ask whether to merge it.
4. Wait for the answer. A yes covers one pull request in its current state. "OK" or "carry on" counts only as the answer to that question.
5. Merge the commit named in that summary. Do not look it up again, because it may have changed. GitHub does not accept a short ID here. Run the command in the [worktree](branches.md#one-worktree-for-each-branch) of the branch, where it deletes only the remote branch:

   ```bash
   gh pr merge 57 --squash --delete-branch --match-head-commit <full-commit-id>
   ```

6. [Clean up](#cleaning-up).

If there are new commits, ask again. Never use `--admin` or `--auto`.

### Cleaning up

After either kind of merge, the agent removes the [worktree](branches.md#one-worktree-for-each-branch) and the branch:

1. Check that the pull request is merged, with `gh pr view 57 --json state`, and that the local branch has nothing that was not pushed. The pull request must contain its last commit, but can also have a newer one from an update on GitHub. The second `git` command fails if something is missing:

   ```bash
   git fetch origin pull/57/head
   git merge-base --is-ancestor <local-branch> FETCH_HEAD
   ```

2. List what is left in the worktree, with `git status --short --ignored`. Git deletes ignored files without a warning, so ask first if there is one that no command can make again, such as `.env`.
3. Leave the worktree. In Claude Code, call the `ExitWorktree` tool with `keep`, because it does not remove a worktree that Git created.
4. From the main checkout, remove the worktree and then the local branch:

   ```bash
   git worktree remove .claude/worktrees/42-reset-password-link
   git branch -D feat/42-reset-password-link
   ```

   Git refuses to remove a worktree that has changed or new files. Ask then, and never use `--force`. `git branch -d` refuses because Git does not recognise a squashed branch as merged.
5. Delete the remote branch if it is still there.
6. Check any acceptance criterion that was [left for after the merge](issues.md#ticking-the-acceptance-criteria).

Do not update `main` in the main checkout, because a person or another session may be using that folder. Tell the person in chat to run `git pull --ff-only` there when it is on `main`. A new session that starts in that folder reads `AGENTS.md` from it, so it follows the old rules until then.

If the pull request was closed without merging, delete nothing and ask.

### Archiving the sessions

A session [works on one issue only](issues.md#one-issue-in-each-session), so nobody needs it once that issue is finished. An issue is finished when its pull request is merged, the issue is closed, every acceptance criterion is ticked and the [clean-up](#cleaning-up) is done. Until then, do not offer to archive anything.

1. Find every session that worked on the issue, by its pull request, branch and title. A session can be linked to the pull request of another issue, so do not go by that alone. Claude Code's desktop app lists only the 20 most recent sessions unless you ask for more. It leaves out the current session, and those in the cloud, the terminal or VS Code.
2. Find the side sessions that could be archived too. In the desktop app, these are nested under another session, because that session started them or because a person placed them there. They are archived with it if they share its worktree, or are idle and have no open pull request. The app does not know whether their work is done. We have not tested this for one that a person placed there.
3. If a side session belongs to other work that is not finished, move it to the top level and leave it out. If you cannot move it, tell the human in step 5 that its work is not finished and that it may be archived too.
4. If any of these sessions has a worktree that the clean-up did not cover, check what is left in it first. Archiving can delete the worktree, including ignored files such as `.env`.
5. Ask the human once, in chat, whether to archive these sessions. Name each one, including the current session and the side sessions, and every file that would be lost. List separately any session that you cannot place, and say which kinds you could not see.
6. **Archive nothing without a clear yes from the human in chat.** In some permission modes, Claude Code archives without asking. Check first that none of them still waits for an answer. The desktop app refuses to archive a session whose question from a tool is open, but one that asked in plain text has ended its turn and probably looks idle to the app. Archive the current session last, because that ends it.

If you have no tool for archiving, tell the human which sessions to archive by hand. If the answer is no, do not ask again.

The desktop app can also archive a session by itself when its pull request merges or closes. Do not rely on that setting for this, because it does not wait for the clean-up or for a criterion that is checked after the merge.

**Why:** finished sessions hide the ones that still need attention. The agent asks first because someone may still want to continue the conversation. See [claude-code-session-archiving.md](../docs/research/claude-code-session-archiving.md).

## The ruleset on `main`

A GitHub ruleset named `main` applies these rules to everyone, including the owner of the repository:

| Rule | Setting |
|---|---|
| Changes to `main` | Only through a pull request |
| Required approvals on GitHub | 0, because the [agent uses the person's account](pull-requests.md#the-account-that-the-agent-uses) and an author cannot approve their own pull request |
| Cancel an approval after new commits | Off. GitHub requires no approval, so it would change nothing. Our own rule for [new commits](pull-requests.md#new-commits-after-a-review) still applies |
| Approval of the last push by someone else | Off, because it could stop a person who works alone from ever merging |
| Unresolved comments on a line or a file | Block the merge |
| Required check | `check`, from GitHub Actions |
| Branch contains the latest `main` | Required |
| Who can bypass the ruleset | Nobody |

- The ruleset of this repository does not block unresolved comments yet. [Issue 94](https://github.com/vasapolrittideah/wongchon/issues/94) adds the setting. Until then, check them by hand.
- The ruleset does not see comments on the main page of a pull request, so always check by hand that they are answered.
- If GitHub Actions is down, wait. Turning the ruleset off is a decision for the human, never for an agent.
- In a new project, turn the ruleset on after the workflow has reached `main`. Before that, pull requests wait for a check that never starts.
- GitHub's Free plan [has no rulesets in a private repository](../docs/research/github-free-private-repositories.md). Follow the same rules by hand there: update the branch, wait for the check, resolve every comment, then merge.

**Why:** two pull requests can each pass the check and still break something together. Testing each one with the latest `main` finds that before the merge. An agent often works with the owner's account, so an exception for the owner would also be one for the agent. Requiring no approval is the only number that works for both one person and a team. The cost is that GitHub does not stop someone in a team from merging without a review. Blocking on unresolved comments makes it harder to forget a finding. It does not stop an agent from resolving a comment too early, because GitHub does not check who wrote it. See [pull-request-approvals-and-unresolved-comments.md](../docs/research/pull-request-approvals-and-unresolved-comments.md).

## The commit on `main`

The repository is set to use the pull request title as the commit subject and to leave the body empty. GitHub adds the pull request number to the subject, and the co-authors to the body:

```text
feat: add a password reset link (#57)

Co-authored-by: Claude <noreply@anthropic.com>
```

- GitHub takes the co-author from the [checkpoint commits](commits.md#co-author-line), and writes `Co-authored-by` in its own spelling.
- Do not use `--subject` or `--body`, and do not edit the message on GitHub. The pull request number or the co-authors can be lost.

Two of the [repository settings](repository-settings.md#general-settings) produce this message.

**Why:** you can commit as often as you like while working, and `main` still shows one commit per reviewed task. Undoing a task, or copying a fix to an older version, takes one commit. The number in the subject leads to the pull request, which explains the change in full.
