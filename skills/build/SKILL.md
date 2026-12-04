---
name: build
description: Runs the build of the Issues of an approved plan of wongchon, 1 Issue at a time, up to a ready pull request for each Issue. Single mode builds 1 Issue and stops. Chain mode builds the next Issue after the owner merges each pull request, until the plan has no open Issue. Use when a change has an approved plan with open Issues, or when the user asks you to build an Issue or the rest of a plan.
---

# Build

## Overview

The build turns each Issue of an approved plan into 1 pull request (PR). It builds 1 Issue at a time, as the Build modes decision of the [roadmap](../../ROADMAP.md#decisions) states. You work up to the review of each PR, but you do not merge it.

Before you start, read these files:

- The [plan](../../docs/conventions/plans.md) and [GitHub Issue](../../docs/conventions/github-issues.md) conventions, which define the plan and its Issues
- The [branch name](../../docs/conventions/branch-names.md), [commit message](../../docs/conventions/commit-messages.md), [pull request](../../docs/conventions/pull-requests.md), and [GitHub label](../../docs/conventions/github-labels.md) conventions, which define how each Issue reaches its PR
- The Review roles section of `AGENTS.md`, which defines the review gate of each commit and each PR

## Modes

Ask the owner which mode to run, unless the request names it:

- Single mode builds 1 Issue in the steps of [Single mode](#single-mode), and stops.
- Chain mode runs single mode, waits for the owner to merge the PR, and then runs single mode for the next Issue. It stops when the plan has no open Issue, or when the owner tells it to stop.

Neither mode opens a PR on top of a PR that did not merge.

## Single mode

Do the steps in this order. If the owner must answer a question, stop your turn and wait for the answer.

1. Read the plan of the change in `docs/plans/`. If its status is not `Approved`, or if it has not merged, stop the skill, and tell the owner that the plan must be approved first.
2. Take the first Issue in the order of the plan that is open and whose blockers are closed. If no Issue is ready, tell the owner which Issues block the next one, and stop.
3. Run `python3 scripts/check_plan_issues.py <milestone>`, and stop if it fails. A small change has no milestone, so skip this step for it.
4. Create a short-lived branch from the current default branch, as the branch name conventions state. If `github.project` in `.wongchon/config.json` names a Project, move the Project item of the Issue to `In Progress`.
5. Read the Issue, the requirements of the spec that it names, and the code and the documents that it touches.
6. Build the Issue in slices with the [`incremental-implementation`](../incremental-implementation/SKILL.md) skill, and prove each slice with the [`test-driven-development`](../test-driven-development/SKILL.md) skill. Change only the files of the Issue. If you find work outside the Issue, create a follow-up Issue for it.
7. For each slice, stage the whole change, run each review role that the review guard names, and make a checkpoint commit, as `AGENTS.md` states.
8. Run the checks of `AGENTS.md` and each checkbox of Proof in the Issue.
9. Push the branch, and open a draft PR with `Closes #<number>.` in Related issues, as the pull request conventions state. The title of the PR does not need to repeat the title of the Issue.
10. Wait for CI. Mark the PR as ready when it meets each condition of a ready PR, and tell the owner that the PR is ready.
11. If the Checkpoints section of the plan has a result to observe after this task, check it, and tell the owner the result.
12. In single mode, stop. In chain mode, wait for the owner to merge the PR, and then start again at step 1.

After the last Issue of a milestone closes, close the milestone, as the GitHub Issue convention states.

## Rules

- Build 1 Issue at a time. Do not open a PR for an Issue while a PR of another Issue of the plan is open.
- If the content of a task changes, edit its Issue. To add, remove, or reorder a task, ask the owner first, as the Changes rules of the plan convention state.
- Do not merge a PR, and do not start the next Issue before the owner merges the PR of the previous Issue.
- Do not weaken a test or a check to make it pass. Fix the code, or ask the owner.

## Verification

Before you mark a PR as ready, make sure that each item is true:

- [ ] The PR builds exactly 1 Issue, and it changes only the files that the Issue names.
- [ ] Each checkbox of Proof in the Issue holds.
- [ ] Each commit has the approval stamps of its review roles.
- [ ] The PR has `Closes #<number>.` for its Issue, and it links a follow-up Issue for each piece of work that it leaves.
- [ ] CI passes, except a `Stage gate` failure that the pull request conventions allow.
