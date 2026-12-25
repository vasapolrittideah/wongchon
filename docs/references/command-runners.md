# Command runners

A command runner keeps a project's common commands in one place, so that people, agents and CI all run the same ones.

## What the sources say

- The options compared were mise, just, Task and Make.
- mise also pins the versions of a project's tools, and `mise.lock` records them.
- mise published ten security advisories between June and October 2026, so its own version needs to stay current.

## Limits of the evidence

- These notes cover mise in more detail than the other options.
- Versions and advisories change quickly. Check them again in step 1.6.

## Sources

Read on 2026-12-24 by a research subagent.

- [mise](https://github.com/jdx/mise), its [security advisories](https://github.com/jdx/mise/security/advisories) and [mise.lock](https://mise.jdx.dev/dev-tools/mise-lock.html)
- [just](https://github.com/casey/just)
- [Task](https://github.com/go-task/task)

## Used by

- Step 1.6 in [ROADMAP.md](../../ROADMAP.md), which sets up mise
