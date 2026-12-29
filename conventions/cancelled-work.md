# Cancelled work

Work is cancelled when a person decides that it ends before it is finished, such as when it turns out that the idea cannot work. This file says what happens then to its issues, documents, branches and worktrees. It covers work of every [size](issues.md#work-size).

**Only a person cancels work.** An agent can propose it, and then waits for the [yes](#the-question).

These are not cancelled work:

- **A pause.** Somebody will go on later, so everything stays. Follow the rules for [stopping with unfinished work](agent-workflow.md#stopping-with-unfinished-work). If you cannot tell whether a person means a pause or a cancellation, ask, and close and delete nothing until then.
- **Large work of which every part is merged,** with only the documents left to delete. It is finished. Do its last sub-issue as usual.
- **One part of large work that is dropped while the others go on.** Close its sub-issue as not planned after a yes, and correct `spec.md` in the pull request of a sub-issue that goes on. That correction [needs a yes](work-documents.md#departing-from-them) if it changes a requirement. For the branch of the dropped part, follow [the steps below](#removing-a-branch-and-its-worktree).

## Before the question

Find out what there is. Only read, and change nothing yet, except that you commit and push [your own unfinished work](agent-workflow.md#stopping-with-unfinished-work).

1. **The issues:** the parent, every sub-issue with its state, and other issues that wait for one of them. The first command lists the sub-issues, the second the issues that wait for one issue:

   ```bash
   gh api --paginate 'repos/{owner}/{repo}/issues/40/sub_issues' --jq '.[] | [.number, .state, .state_reason, .status.name, .title] | @tsv'
   gh api --paginate 'repos/{owner}/{repo}/issues/42/dependencies/blocking' --jq '.[] | [.number, .state, .title] | @tsv'
   ```

2. **The merged parts:** what each merged sub-issue put on `main`, whether something else uses it, and whether it has been released.
3. **The branches and worktrees** of every sub-issue that is still open, and their pull requests:

   ```bash
   git fetch origin
   git worktree list
   git branch -a --list '*/42-*'
   git log --oneline origin/main..<branch>
   git -C <worktree> status --short --ignored
   ```

4. **Other sessions:** a sub-issue with the status `In progress` or `In review` that is not yours can have a session that is still working on it.

## The question

Ask once for the whole cancellation. Show these points, and leave out one that has nothing to say:

1. **The issues** that you will close.
2. **Each merged part,** and whether you propose to keep it or to take it out. Propose to keep it only if it is useful without the rest. If a part has been released, say what its users will notice. The person decides for each part.
3. **Each branch and worktree** that you will delete, with the ID of the last commit, and what is lost:
   - Commits that a pull request contains can still be read there, even after it is closed. Without a pull request, they can be lost for good.
   - Files that are not committed, and ignored files that no command can make again, such as `.env`, are lost for good. Name each one. An [unchanged copy that you made](branches.md#files-that-git-ignores) does not count.
4. **Sessions that may still be working** on a part. Ask the person to stop them.
5. **Other work** that waits for a cancelled issue, because what it waits for will not come.

**The yes covers only what the question names.** It also covers closing the parent issue later. The merge of each pull request [needs its own yes](merging.md#who-merges).

## After the yes

Do these in this order:

1. **Record it in a comment** on the parent issue, or on the issue itself if it has no parent, before you close or delete anything. Say who cancelled the work and when, why, what was learned, and for each merged part whether it stays. If code of a branch without a pull request still matters, put the important lines in the comment, and no link to a commit. End with the [closing lines](../REVIEW.md#closing-lines) that name the person.
2. **Close the open pull requests** of the work without merging them. Do this before you close the issues, because GitHub [sets the status of a linked issue](issues.md#status) when its pull request is closed:

   ```bash
   gh pr close 57 --comment "$(cat comment.md)"
   ```

   The text in `comment.md` links to the comment from step 1. Leave out `--delete-branch`, because the worktree still uses the branch.
3. **Close every open sub-issue** as not planned, with the same text. Closing the parent does not close them. A sub-issue that was merged stays closed as completed, even if its part will be taken out:

   ```bash
   gh issue close 42 --reason "not planned" --comment "$(cat comment.md)"
   ```

4. **[Remove the branches and worktrees](#removing-a-branch-and-its-worktree)** that the question named.
5. **Open the sub-issues for what is still on `main`,** if there is something:
   - one for each merged part that is taken out. It follows all the usual steps for a sub-issue that builds a part, with its own [risk level](issues.md#risk-level)
   - one that [deletes the documents](#deleting-the-documents), if `intent.md` or `spec.md` is on `main`. It is [blocked by](issues.md#work-that-waits-for-other-work) the others, which may still need the documents

   Each one gets [a session of its own](issues.md#one-issue-in-each-session).
6. **Close the parent issue last,** as not planned, when all its sub-issues are closed. Until then, it shows that something is left to do. First add a comment that says what was taken out and links to the pull requests. The yes in the comment from step 1 is enough, also in a new session. Tick a criterion only if a person [confirmed it](issues.md#ticking-the-acceptance-criteria).

Work without a parent issue skips steps 3, 5 and 6. Close its issue as not planned after step 2.

GitHub counts a sub-issue that was closed as not planned as completed, so a cancelled parent can show 100%. Only the comments say what happened.

## Deleting the documents

The sub-issue for this deletes the whole folder in `docs/active-work/` in a pull request of its own. Before that, go through `intent.md` and `spec.md` point by point, as for [finished work](work-documents.md#deleting-them), with these differences:

- **What describes a merged part that stays** moves as usual, such as to a test.
- **What describes only something that was not built, or that was taken out,** does not move. Say under [Verification](pull-requests.md#verification) in one bullet which points these are.
- **Work that is not done** gets no new issue, unless the person asks for one.
- **The reason for the cancellation** is in the comment on the parent issue. Write a decision record too only if the decision meets the [test](../AGENTS.md#documents) for one.

The links in the parent issue then change to the [last versions of the files](pull-requests.md#link-to-specmd), as usual.

## Removing a branch and its worktree

This is for a branch that is not merged, after a yes that names it. For a merged one, follow [Cleaning up](merging.md#cleaning-up).

1. **Wait until no other session works in the worktree.** The person has to say so. That a session looks idle is not enough.
2. **Compare the branch with the question.** Its last commit, here and on GitHub, must be the one that the question named, and no file may be new:

   ```bash
   git fetch origin
   git rev-parse feat/42-reset-password-link origin/feat/42-reset-password-link
   git -C .claude/worktrees/42-reset-password-link status --short --ignored
   ```

   If anything is there that the question did not name, delete nothing of this branch and ask again.
3. **Commit the files that are not committed,** if the question named some. Git then removes the worktree without `--force`, which you never use. Do not push this commit.
4. **Remove what was made for this issue outside the worktree,** such as a database, if you know that it was made only for this issue. Otherwise ask.
5. **Leave the worktree** if you are in it. In Claude Code, call the `ExitWorktree` tool with `keep`.
6. **Remove all three** from the main checkout. Leave out the last command if the branch is not on GitHub:

   ```bash
   git worktree remove .claude/worktrees/42-reset-password-link
   git branch -D feat/42-reset-password-link
   git push origin --delete feat/42-reset-password-link
   ```

## Special cases

- **`intent.md` is not merged yet.** Nothing is on `main`, so there is no sub-issue for the documents. Close the parent issue straight after its sub-issue.
- **Only `intent.md` is merged.** The sub-issue for the documents deletes that one file. The outcome that nobody built does not move.
- **Medium and small work.** Its documents are only on its branch and go with it.
- **Nothing was started.** Comment, and close the issue as not planned after a yes.
- **A [prototype](prototypes.md#special-cases) showed that the idea cannot work.** The comment also holds the question and the result of the prototype.
- **The person wants the work after all.** Open a new issue that links to the old one, and do not reopen the old one. The branch of a closed pull request can be restored on the page of that pull request.
- **A vulnerability that is fixed in private.** This file does not apply. The maintainer decides about the [advisory](vulnerability-reports.md#recording-it-in-a-draft-advisory).

**Why:** agents tend to [follow a document that is out of date](../docs/research/documents/requirements-after-a-merge.md), so the documents of cancelled work cannot stay on `main`. They get a sub-issue of their own, because each issue then still has one pull request that does what the issue says. The cost is one more issue and one more session. A person decides about each merged part, because code that nobody uses can do harm much later, while some of it is useful by itself. The projects that we looked at did both. There is one question, because people tend to approve without reading when they are asked often. The cost is that a long question can hide a point, so each branch and what is lost with it is named. The reason goes in a comment, because GitHub does not show why a parent with cancelled sub-issues looks complete. We found no study on work that was cancelled halfway, so these rules are guesses that the trial project will test. See [work-tracking/cancelled-work.md](../docs/research/work-tracking/cancelled-work.md).
