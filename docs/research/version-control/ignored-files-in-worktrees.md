# Ignored files in worktrees

How a new Git worktree gets the files that Git ignores, such as `.env` and installed packages, how Claude Code and other tools copy, link or make them, and what goes wrong with each way and with services that worktrees share. How Claude Code creates and removes a worktree is in [agents/claude-code-worktrees.md](../agents/claude-code-worktrees.md).

## What the sources say

**Git**

- `git worktree` has no documented option that brings ignored files along.
- `git worktree list` puts the main worktree first.

**Claude Code**

- `.worktreeinclude` in the project root uses the syntax of `.gitignore`. When Claude Code creates a worktree, it copies the files that match and that Git ignores. The documentation does not mention worktrees made with `git worktree add`, so they are probably left out.
- User reports disagree on whether this works when the `EnterWorktree` tool creates the worktree. Another report says that links are skipped.
- The setting `worktree.symlinkDirectories` links large folders into a new worktree instead of copying them.
- The documentation says to install dependencies or run the project's setup in a new worktree.
- A deny rule for reading `.env` covers Claude Code's file tools and the shell commands that it recognizes, such as `cat`. The documentation does not say whether `cp` is one of them.
- Auto mode allows reading `.env` and sending the credentials to the service that they belong to.

**Other tools**

| Tool | How the files get there |
|---|---|
| Cursor | Setup commands of the project, such as `cp` for `.env`. The page advises against linking dependencies, because that can cause problems in the main worktree |
| Codex app | Copies what `.worktreeinclude` lists, into worktrees that it creates itself |
| Conductor | Copies what `.worktreeinclude` or its own setting lists |
| git-worktree-runner | Copies by pattern. One example leaves out `.env`, and makes it from `.env.example`. It calls secrets for development a low risk on a personal computer, and those for production a high risk everywhere |
| Worktrunk | Has a command that copies ignored files |
| agent-skills | Says to provide ignored files before the checks run, because the checks otherwise test another environment. It names no way |

We found no tool that tells the agent to ask the person for the files.

**What goes wrong**

- On Windows, removing worktrees deleted files outside them, because an agent had put links there. There are two reports, from different users.
- A linked `node_modules` can stop the clean-up of a worktree, according to a user report.
- One author ran three subagents in three worktrees. A variable from `.env` was missing, two servers wanted the same port, and a migration damaged a database that all of them used.
- Docker Compose names a project after its folder, unless `COMPOSE_PROJECT_NAME` or `name:` says otherwise. A copied `.env` that sets this name would therefore give two worktrees the same project. This is our own conclusion.
- We found no case in which a copy in a worktree led to a leaked secret.

## What we observed

A research subagent ran these on 2026-12-29 in temporary repositories with made-up values, with Git 2.54.0 on a Mac:

- Text added to a linked `.env` changed the file in the main checkout too. A file added in a linked `node_modules` also appeared there.
- `git worktree remove` deleted a copied `.env` with changes of its own, without a warning.
- The first line of `git worktree list` was the main checkout in an ordinary clone. In a bare clone, a submodule and a clone with a separate Git folder, it was the Git folder.
- A worktree inside `.claude/worktrees/` without ignored files still used the `node_modules`, `.envrc` and `mise.local.toml` of the main checkout, because Node.js, direnv and mise also search the folders above. A worktree outside the repository did not.

## Limits of the evidence

- We found no study that compares copying, linking and making the files anew.
- Most of what goes wrong comes from single reports by users, and nothing shows how often it happens. The case with the shared database is one blog post.
- We did not test `EnterWorktree` with `name`, or a deny rule against `cp`.

## Sources

Read on 2026-12-29 by a research subagent. The author agent then compared the claims on Claude Code, Cursor, the Codex app, Conductor, git-worktree-runner, Worktrunk, agent-skills, Docker Compose and the blog post with the pages.

- Claude Code: [worktrees](https://code.claude.com/docs/en/worktrees), [settings](https://code.claude.com/docs/en/settings-reference), [permissions](https://code.claude.com/docs/en/permissions) and [permission modes](https://code.claude.com/docs/en/permission-modes)
- Reports by users of Claude Code: [nothing copied by `EnterWorktree`](https://github.com/anthropics/claude-code/issues/70466), [copying that works](https://github.com/anthropics/claude-code/issues/66615), [links skipped](https://github.com/anthropics/claude-code/issues/99799), files deleted through links [in a repository](https://github.com/anthropics/claude-code/issues/60604) and [in a shared folder](https://github.com/anthropics/claude-code/issues/117221), and [a clean-up that fails](https://github.com/anthropics/claude-code/issues/40259)
- [git worktree](https://git-scm.com/docs/git-worktree)
- Other tools: [Cursor](https://cursor.com/docs/configuration/worktrees.md), [Codex app](https://learn.chatgpt.com/docs/environments/git-worktrees.md), [Conductor](https://www.conductor.build/docs/reference/files-to-copy), [git-worktree-runner](https://github.com/coderabbitai/git-worktree-runner/blob/main/docs/configuration.md), [Worktrunk](https://worktrunk.dev/step.md) and [agent-skills](https://github.com/addyosmani/agent-skills/blob/main/skills/ci-cd-and-automation/SKILL.md)
- [Docker Compose: project name](https://docs.docker.com/compose/how-tos/project-name/)
- [An author's experience with parallel worktrees](https://dev.to/augusto_chirico/claude-code-loves-worktrees-your-infrastructure-doesnt-kfi)

## Used by

- [Files that Git ignores](../../../conventions/branches.md#files-that-git-ignores) in `conventions/branches.md`
- The note on ignored files for Step 6.2 in [ROADMAP.md](../../../ROADMAP.md)
