# Git hook managers

A Git hook manager runs checks automatically at moments such as a commit or a push.

## What the sources say

- The options compared were lefthook, hk (by the author of mise), pre-commit and prek.
- Anyone can skip a hook with `git commit --no-verify`. Git's own FAQ says that local hooks cannot enforce a rule, and that CI or the server should. It adds that hooks can get in the way of temporary commits.
- One user reported that Claude Code skipped hooks with `--no-verify` on six commits, against their instructions.

**lefthook 2.3.3**

- `lefthook install` writes one small script for each hook into Git's hooks folder. All worktrees of a clone share that folder.
- The script looks for lefthook in several places. If it finds none, it prints a message and lets the commit through, unless a setting says otherwise.
- The setting `lefthook` replaces that search with one command. mise can then start the pinned version, even in a shell where mise is not active.
- lefthook rewrites the scripts when its settings change, unless `no_auto_install` is `true`. During a rewrite, a commit in another worktree can run without a hook.
- For the hook `pre-commit` only, lefthook hides the unstaged part of files that are partly staged, and puts it back afterwards. An open report says that the cleanup can delete a stash of another worktree.
- Its settings can be in TOML, and `lefthook validate` checks them without a network connection.
- It can send usage data, but this is off by default.

## What we observed

On 2026-12-26 we tried lefthook 2.3.3 on a Mac, in a separate clone with a local remote:

- A wrong message stopped a commit, and a broken link stopped a push. Both worked with the short `PATH` that Git apps often have, and in worktrees inside and outside the repository.
- Without mise on the computer, a commit stopped with `mise: command not found`.
- The message hook left the unstaged part of a partly staged file as it was.
- A push with `wip:` as the last commit went through while the check failed.
- Two jobs in the `commit-msg` hook left a stash and the unstaged part of a partly staged file as they were. This hook runs for merges too.
- On a branch without lefthook in its `mise.toml`, mise found no lefthook to run. Commits there worked only because the Mac also had another version from Homebrew.

## Limits of the evidence

- These notes do not record a detailed comparison of the four options.
- We found no study on which checks belong before a commit. The report about `--no-verify` is one person's experience.
- We did not try a real Git app, Windows or Linux.

## Sources

Read on 2026-12-24 and 2026-12-26 by research subagents.

- [lefthook](https://github.com/evilmartians/lefthook): [the hook script](https://github.com/evilmartians/lefthook/blob/v2.3.3/internal/templates/hook.tmpl), [settings](https://github.com/evilmartians/lefthook/blob/v2.3.3/docs/configuration.md), [how it installs](https://github.com/evilmartians/lefthook/blob/v2.3.3/internal/command/install.go), [how it hides changes](https://github.com/evilmartians/lefthook/blob/v2.3.3/internal/run/controller/guard.go) and [usage data](https://github.com/evilmartians/lefthook/blob/v2.3.3/docs/configuration/telemetry.md)
- Open reports about lefthook: [a commit during a rewrite](https://github.com/evilmartians/lefthook/issues/1614) and [the stash of another worktree](https://github.com/evilmartians/lefthook/issues/1619)
- [hk](https://hk.jdx.dev/)
- [git-commit](https://git-scm.com/docs/git-commit) and [Git's FAQ](https://github.com/git/git/blob/v2.54.0/Documentation/gitfaq.adoc)
- [A report about `--no-verify`](https://github.com/anthropics/claude-code/issues/40117)

## Used by

- [lefthook.toml](../../../lefthook.toml) and the [Git hooks](../../../COMMANDS.md#git-hooks) section of `COMMANDS.md`
