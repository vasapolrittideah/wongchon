# Claude Code worktrees

How Git worktrees keep the work of several Claude Code sessions apart: how one is created, what Claude Code then blocks, how it is removed, and what can be lost.

## What the sources say

**Git**

- A worktree is an extra folder with a branch of its own, connected to the same repository.
- Git refuses to check out a branch that another worktree already has, unless `--force` is used. Nothing stops two sessions from sharing one folder.
- `git worktree remove` refuses a worktree with changed or untracked files, unless `--force` is used.

**Creating a worktree with Claude Code**

- `claude --worktree <name>` starts a session in `.claude/worktrees/<name>/`, on a branch named `worktree-<name>`.
- The `EnterWorktree` tool moves a running session. With `name` it creates a worktree. With `path` it enters one that exists, and asks for approval if that is outside `.claude/worktrees/`.
- The tool's own description, in version 2.1.358, tells Claude to use it only when the person or project instructions such as `CLAUDE.md` ask for a worktree. The documentation does not mention this.
- A new worktree starts from the default branch on the remote. Claude Code fetches first only if the last fetch was more than 24 hours ago.
- Ignored files are not copied, unless `.worktreeinclude` lists them. How they get into a worktree is in [version-control/ignored-files-in-worktrees.md](../version-control/ignored-files-in-worktrees.md).
- In the desktop app, each session has a Worktree option, which is off by default. It can be on by default for a saved local or SSH environment, and then applies to the sessions started from that environment. We found no single setting for every session.
- A cloud session runs in its own virtual machine, which clones the repository.
- A session loads `CLAUDE.md` from the folder where it starts. One that starts in the main checkout reads the version there, even if `main` on GitHub is newer.

**What Claude Code blocks**

- After `--worktree` without `--tmux`, or `EnterWorktree`, Claude Code blocks its editing tools from changing the main checkout. It also blocks shell commands that run there, and Git commands that it can see are pointed there.
- Shell commands without Git, such as `cp`, can still write there. So can a script that runs Git.
- An ordinary session that was never moved into a worktree has none of these limits.
- A background session is different: Claude Code refuses its edits in the main checkout until it calls `EnterWorktree`. The setting `worktree.bgIsolation` can turn this off. A session that was moved to the background after it started keeps editing where it was.
- The setting `permissions.blockWritesOutsideWorkingDirectories` makes `EnterWorktree` unavailable, so the two cannot be combined.

**Removing a worktree**

- `ExitWorktree` does not remove a worktree that was entered with `path`, according to its description.
- Claude Code regularly removes old worktrees that it created for subagents and background sessions. It leaves alone those that a person created with `git worktree add` outside `.claude/worktrees/`.
- The desktop app can delete a session's worktree when the session is archived. A person does that, or the app does it after a merge if the setting for auto-archiving is on. Ignored files, such as `.env`, do not count as work to keep. If the pull request that Claude opened is merged, neither do untracked files. A worktree with other uncommitted changes stays, but for a local session the app deletes it about 30 days after the session was archived or last opened.
- `gh pr merge --delete-branch` depends on where it runs. In the worktree of the branch, it deletes the remote branch, keeps the local one and prints how to finish. From another folder, it removes the worktree and the local branch too. This comes from the source code of `gh` 2.108.0.

## What we observed

We ran these on December 27, 2026, with Git 2.54.0 on a Mac, in temporary clones of this repository:

- In a worktree, `git switch main` failed while the main checkout was on `main`, and `git branch -D` failed while the branch was open in a worktree.
- `git worktree remove` refused a worktree with an untracked file. It removed one that had only ignored files, and deleted them without a warning.
- `mise run check` passed in a worktree inside `.claude/worktrees/`, without another setup.
- `EnterWorktree` entered a worktree that `git worktree add` had created in `.claude/worktrees/`.

Two sessions also shared one checkout of this repository that day. One saw files change that it had not touched.

## Limits of the evidence

- We did not test what Claude Code blocks, when the desktop app deletes a worktree or how `gh` behaves after a merge. What was left a few minutes after archiving is in [agents/claude-code-session-archiving.md](claude-code-session-archiving.md#what-we-observed).
- The documentation does not say whether the regular removal can reach a worktree that was created with `git worktree add` inside `.claude/worktrees/`. Nor does it say whether the desktop app deletes such a worktree when it archives a session. Pushing the branch protects committed work.
- How often an agent forgets a written rule to use a worktree is not known.

## Sources

Read on 2026-12-27, mostly by research subagents.

- Claude Code: [worktrees](https://code.claude.com/docs/en/worktrees), [tools reference](https://code.claude.com/docs/en/tools-reference), [desktop](https://code.claude.com/docs/en/desktop), [settings](https://code.claude.com/docs/en/settings), [hooks](https://code.claude.com/docs/en/hooks), [agent view](https://code.claude.com/docs/en/agent-view), [memory](https://code.claude.com/docs/en/memory) and [cloud sessions](https://code.claude.com/docs/en/claude-code-on-the-web)
- [git worktree](https://git-scm.com/docs/git-worktree)
- [Source of `gh pr merge`](https://github.com/cli/cli/blob/v2.108.0/pkg/cmd/pr/merge/merge.go)

## Used by

- The worktree rule in [conventions/branches.md](../../../conventions/branches.md#one-worktree-for-each-branch)
- The cleanup steps in [conventions/merging.md](../../../conventions/merging.md#cleaning-up)
- The note on worktrees for Step 5.3 in [ROADMAP.md](../../../ROADMAP.md)
