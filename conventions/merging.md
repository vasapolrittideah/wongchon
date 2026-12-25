# Merging

Squash merge is the only way to merge a pull request, so each one becomes a single commit on `main`.

## Before merging

- The pull request has been [reviewed](pull-requests.md#review), and every `(blocking)` comment is resolved.
- CI passes, if there is CI.
- The title follows the [subject format](commits.md#subject), and the description matches the final code.
- No line under Verification says `FAILED`. The one exception is a check that also fails on `main` and that this change does not make worse. The line must say so, the failure must have its own issue, and the human must accept it.
- The human knows about every `NOT TESTED` line and accepts it.

## Who merges

A human decides every merge. There are two ways to do it, and both must give the [same commit](#the-commit-on-main).

### A human merges on GitHub

The agent keeps watching the pull request while its session is open. When a session reopens, it checks the state first. After the merge, the agent cleans up:

1. Check that the local branch has nothing that was not pushed. Its last commit must be the last commit of the pull request:

   ```bash
   gh pr view 57 --json state,headRefOid
   ```

2. Switch to `main` and pull.
3. Delete the local branch with `git branch -D`, and the remote branch if it is still there. Git does not recognise a squashed branch as merged, so `git branch -d` refuses.

If the pull request was closed without merging, delete nothing and ask.

### An agent merges after a clear yes

**An agent never merges without a clear yes from a human in chat.** If there is any doubt, it asks.

1. Check that the local branch has nothing that was not pushed, as in step 1 above. `gh` deletes the branch without checking this.
2. Sum up the pull request in chat: the link and title, the full ID of the last commit (`headRefOid`), Risks, every `FAILED` and `NOT TESTED` line, and open comments. Then ask whether to merge it.
3. Wait for the answer. A yes covers one pull request in its current state. "OK" or "carry on" counts only as the answer to that question.
4. Merge the commit named in that summary. Do not look it up again, because it may have changed. GitHub does not accept a short ID here. This also deletes the remote and local branches:

   ```bash
   gh pr merge 57 --squash --delete-branch --match-head-commit <full-commit-id>
   ```

If the branch is open in a worktree, `gh` may keep the local branch and print how to delete it. If there are new commits, ask again. Never use `--admin` or `--auto`.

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
