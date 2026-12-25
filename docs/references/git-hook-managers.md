# Git hook managers

A Git hook manager runs checks automatically at moments such as a commit or a push.

## What the sources say

- The options compared were lefthook, hk (by the author of mise), pre-commit and prek.
- Anyone can skip a commit hook with `git commit --no-verify`. Hooks give quick feedback, but only CI can be the real gate.

## Limits of the evidence

- These notes do not record a detailed comparison, and nothing was installed or tested.
- Check versions again in step 1.6.

## Sources

Read on 2026-12-24 by a research subagent.

- [lefthook](https://github.com/evilmartians/lefthook)
- [hk](https://hk.jdx.dev/)
- [git-commit](https://git-scm.com/docs/git-commit)

## Used by

- Step 1.6 in [ROADMAP.md](../../ROADMAP.md), which sets up lefthook
