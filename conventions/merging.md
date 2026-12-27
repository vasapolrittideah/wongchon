# Merging

Squash merge is the only way to merge a pull request, so each one becomes a single commit on `main`.

## Before merging

- The pull request has been [reviewed](pull-requests.md#review), and every `(blocking)` comment is resolved.
- The branch [contains the latest `main`](branches.md#updating-from-main), and the check named `check` passes on its last commit.
- The title follows the [subject format](commits.md#subject), and the description matches the final code.
- The [acceptance criteria in the issue are ticked](issues.md#ticking-the-acceptance-criteria), except any that can only be checked after the merge.
- No line under Verification says `FAILED`. The one exception is a check that also fails on `main` and that this change does not make worse. The line must say so, the failure must have its own issue, and the human must accept it.
- The human knows about every `NOT TESTED` line and accepts it.

## Who merges

A human decides every merge. There are two ways to do it, and both must give the [same commit](#the-commit-on-main).

### A human merges on GitHub

When the pull request is ready, the agent [updates the branch](branches.md#updating-from-main) if `main` has moved, waits for the check, and tells the human that it can be merged.

The agent keeps watching the pull request while its session is open. When a session reopens, it checks the state first. After the merge, the agent [cleans up](#cleaning-up).

### An agent merges after a clear yes

**An agent never merges without a clear yes from a human in chat.** If there is any doubt, it asks.

1. Check that the local branch has nothing that was not pushed, with the two `git` commands under [Cleaning up](#cleaning-up).
2. If `main` has moved, [update the branch](branches.md#updating-from-main) and wait for the check. If `main` moves again after the yes, do the same and ask again, because the last commit has changed.
3. Sum up the pull request in chat: the link and title, the full ID of the last commit (`headRefOid`), Risks, every `FAILED` and `NOT TESTED` line, and open comments. Then ask whether to merge it.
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

## The ruleset on `main`

A GitHub ruleset named `main` applies these rules to everyone, including the owner of the repository:

| Rule | Setting |
|---|---|
| Changes to `main` | Only through a pull request |
| Required approvals on GitHub | 0, because an author cannot approve their own pull request |
| Required check | `check`, from GitHub Actions |
| Branch contains the latest `main` | Required |
| Who can bypass the ruleset | Nobody |

- If GitHub Actions is down, wait. Turning the ruleset off is a decision for the human, never for an agent.
- In a new project, turn the ruleset on after the workflow has reached `main`. Before that, pull requests wait for a check that never starts.
- GitHub's Free plan does not enforce rulesets in a private repository. Follow the same rules by hand there: update the branch, wait for the check, then merge.

**Why:** two pull requests can each pass the check and still break something together. Testing each one with the latest `main` finds that before the merge. An agent often works with the owner's account, so an exception for the owner would also be one for the agent.

## The commit on `main`

The repository is set to use the pull request title as the commit subject and to leave the body empty. GitHub adds the pull request number to the subject, and the co-authors to the body:

```text
feat: add a password reset link (#57)

Co-authored-by: Claude <noreply@anthropic.com>
```

- GitHub takes the co-author from the [checkpoint commits](commits.md#co-author-line), and writes `Co-authored-by` in its own spelling.
- Do not use `--subject` or `--body`, and do not edit the message on GitHub. The pull request number or the co-authors can be lost.

These two settings produce the message:

| Setting | Value |
|---|---|
| `squash_merge_commit_title` | `PR_TITLE` |
| `squash_merge_commit_message` | `BLANK` |

**Why:** you can commit as often as you like while working, and `main` still shows one commit per reviewed task. Undoing a task, or copying a fix to an older version, takes one commit. The number in the subject leads to the pull request, which explains the change in full.
