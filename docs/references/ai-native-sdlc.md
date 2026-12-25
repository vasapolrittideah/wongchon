# AI-native software development lifecycle

## What the sources say

Wongchon is founded on two articles from Anthropic.

- The playbook describes six stages: Plan, Design, Build, Test, Deploy and Maintain. Pull request review belongs to Deploy.
- Agents do the work and humans review it. Agent work arrives as pull requests, and agents have no way to push to `main`.
- Start with two or three parallel agent sessions. Split work by files, run tasks that share files one after another, and add sessions only while review keeps up.
- `intent.md` records what is wanted, why, and under which constraints. It lives in version control and counts as accepted when it is merged. A spec, and then a plan, are built from it.
- When work is also tracked in another tool, choose one source of truth and link the copies.
- Small, bounded fixes can go straight to a pull request. The playbook does not say whether every change needs an `intent.md`.
- Give each project a single command that verifies the work, and keep hooks fast by checking only the changed file.

## Limits of the evidence

- This is a vendor's advice, not a measured comparison.
- The Test, Deploy and Maintain parts were read only as a summary, and the second article is not summarised here yet. Step 2.1 reads both in full.

## Sources

Read on 2026-12-24 by a research subagent.

- [The AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook)
- [The path to an AI-native SDLC: where and how to start](https://claude.com/resources/articles/the-path-to-an-ai-native-sdlc-where-and-how-to-start)

## Used by

- The purpose and structure in [README.md](../../README.md)
- The rules for large work in [conventions/issues.md](../../conventions/issues.md)
- Phases 2 to 4 of [ROADMAP.md](../../ROADMAP.md)
