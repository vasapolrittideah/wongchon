# Dependency updaters

A dependency updater opens pull requests when a newer version of a library or tool is available.

## What the sources say

- The options compared were Renovate and Dependabot.
- Renovate can update the tool versions in `mise.toml` and `mise.lock`. Dependabot did not support mise.
- The hosted version of Renovate is a third-party app that needs access to the repository, so the owner must approve it.

## Limits of the evidence

- The page behind the Dependabot finding was not recorded. Check it again in step 1.6.
- Nothing was installed or tested.

## Sources

Read on 2026-12-24 by a research subagent.

- [Renovate: mise manager](https://docs.renovatebot.com/modules/manager/mise/)

## Used by

- Step 1.6 in [ROADMAP.md](../../ROADMAP.md), which sets up Renovate
