# AI-native software development lifecycle

What Anthropic's two articles on building software with agents advise: the six stages, the file that each stage hands over, and who decides.

## What the sources say

Wongchon is founded on two articles from Anthropic.

- The playbook describes six stages: Plan, Design, Build, Test, Deploy and Maintain. Pull request review belongs to Deploy.
- Agents do the work and humans review it. Agent work arrives as pull requests, and agents have no way to push to `main`.
- Start with two or three parallel agent sessions. Split work by files, run tasks that share files one after another, and add sessions only while review keeps up.
- `intent.md` records what is wanted, why, and under which constraints. It lives in version control and counts as accepted when it is merged. A spec, and then a plan, are built from it.
- When work is also tracked in another tool, choose one source of truth and link the copies.
- Small, bounded fixes can go straight to a pull request. The playbook does not say whether every change needs an `intent.md`.
- Give each project a single command that verifies the work, and keep hooks fast by checking only the changed file.
- The second article advises running each step by hand first and automating what works reliably.

A stage hands over through a file in version control, which the next one reads first:

| Stage | Starts from | Result | Who decides |
|---|---|---|---|
| Plan | An idea, a ticket or an alert | `intent.md` | The product owner accepts or closes it |
| Design | The accepted intent | `spec.md`, with concerns marked | The product owner decides whether to build it |
| Build | The spec | `plan.md`, then the change and its tests | An engineer accepts the plan. Higher risk goes to a tech lead or an architect |
| Test | The change | Output of the tests and the build | Nobody separately. The evidence is read in the pull request |
| Deploy | The pull request | Review findings, the merge and the release | The code owner approves, and a release manager authorises production |
| Maintain | An alert, a ticket or a schedule | A new `intent.md` or a small pull request | The service owner or the engineer on call fixes it now, plans it or dismisses it |

## Limits of the evidence

- This is a vendor's advice, not a measured comparison.
- Both articles are written for larger companies, with roles that a solo developer does not have.
- A subagent read the whole text of both, but not the images or the PDF. What Wongchon takes from them is still to be decided in Step 2.1.

## Sources

Read on 2026-12-24 and again on 2026-12-25 by research subagents.

- [The AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook)
- [The path to an AI-native SDLC: where and how to start](https://claude.com/resources/articles/the-path-to-an-ai-native-sdlc-where-and-how-to-start)

## Used by

- The purpose and structure in [README.md](../../../README.md)
- The rules for large work in [conventions/issues.md](../../../conventions/issues.md)
- Phases 2 to 4 of [ROADMAP.md](../../../ROADMAP.md)
