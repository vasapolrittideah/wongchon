---
name: plan
description: Runs the first part of the build stage of wongchon for 1 change. It splits the approved spec into tasks, writes the plan in docs/plans/, creates 1 GitHub Issue for each task, and opens the pull request whose approval is the gate of the build stage. Use when a change has an approved spec and no plan, when the owner asks for a small change, or when the user asks you to write, change, or approve a plan.
---

# Plan

## Overview

The plan turns an approved spec into ordered tasks. Each task is 1 GitHub Issue and 1 pull request (PR). The owner approves the plan when they merge its PR, and that approval is the gate of the build stage. You work up to the gate, but you do not pass it. The [`build`](../build/SKILL.md) skill builds the Issues after the merge.

Before you start, read these files:

- The [plan](../../docs/conventions/plans.md) convention, which defines the file, the sections, the status, and the changes of a plan
- The [GitHub Issue](../../docs/conventions/github-issues.md) convention, which defines the Issues, the milestone, the Project, and the `Blocked by` links
- The [branch name](../../docs/conventions/branch-names.md), [commit message](../../docs/conventions/commit-messages.md), [pull request](../../docs/conventions/pull-requests.md), and [GitHub label](../../docs/conventions/github-labels.md) conventions, which define how the plan reaches the gate

## Steps

Do the steps in this order. If the owner must answer a question, stop your turn and wait for the answer.

1. Read the spec of the change in `docs/specs/`. If its status is not `Approved`, or if it has not merged, stop the skill, and tell the owner that the design stage must end first. For a small change, read the request of the owner instead, and follow the [Small changes](../../docs/conventions/plans.md#small-changes) rules of the plan convention.
2. Read the Issues that joined the change at the triage of the intent stage, and the code and the documents that the change touches.
3. Split the work into tasks with the [`planning-and-task-breakdown`](../planning-and-task-breakdown/SKILL.md) skill. Make each task 1 PR. If 2 tasks change or create the same file, make the later task depend on the earlier task.
4. Create a short-lived branch from the current default branch, as the branch name conventions state.
5. Write the plan with the status `Draft`, and write each task in full, as the Tasks rules of the plan convention state.
6. Commit the plan, push the branch, and open a draft PR, as the pull request conventions state. In Related artifacts, link the intent, the spec, and the plan.
7. Tell the owner the tasks and their order, and ask whether the owner agrees with them. If the owner asks for changes, edit the plan, commit, and push, and ask again.
8. After the owner agrees, create the Issues, as the GitHub Issue convention states:
   1. For a change with a spec, create the milestone of the change, with the link of the plan on `main` as its description.
   2. Create 1 Issue for each task, with its labels and its milestone. For each Issue that joined the change at the triage, add the milestone and the sections of a task Issue.
   3. Add the `Blocked by` links of the order, with `gh issue edit <number> --add-blocked-by <number>`.
   4. If `github.project` in `.wongchon/config.json` names a Project, add each Issue to it with the status `Todo`.
9. Run `python3 scripts/check_plan_issues.py <milestone>`, and fix each failure in the Issues. A small change has no milestone, so skip this step for it.
10. Replace the tasks of the plan with the links to the Issues, commit, and push. In Related issues of the PR, write `Refs #<number>.` for each Issue.
11. Mark the PR as ready when it meets each condition of a ready PR. The `Stage gate` job fails until the plan is `Approved`, and the pull request conventions allow this failure in a ready PR. Tell the owner that the PR is ready, and ask them to review the plan.
12. If the owner approves the plan in the chat or in a review of the PR, change the status to `Approved`. Commit and push the change. Tell the owner that the PR is ready to merge when CI passes.
13. Stop the skill. The owner merges the PR. The `build` skill starts from the approved plan after the merge.

## Changes to an approved plan

If the content of a task changes during the build, edit its Issue. To add, remove, or reorder a task, ask the owner first. Then edit the plan, the Issues, and their `Blocked by` links in the PR of the task that found the change, as the Changes rules of the plan convention state. Run step 9 again after the edit.

## Rules

- Write in the plan only the order of the tasks, the checkpoints, the risks, and the open questions. Each Issue holds the details of its task.
- Change the status to `Approved` only after each Issue exists and the owner approves the plan. A reply such as "sounds good" or "whatever you think" is not an approval. Ask the owner whether they approve the plan.
- Do not change the plan or the Issues of another change.
- Do not merge the PR. Only the owner merges it.
- Do not build a task in this skill, also when the owner approves the plan.

## Verification

Before you change the status to `Approved`, make sure that each item is true:

- [ ] The file is `docs/plans/<change name>.md`, with the change name of the intent, or of the small change.
- [ ] The plan has each section of the template of the plan convention that has content, in the template order.
- [ ] Each requirement of the spec belongs to at least 1 task.
- [ ] Each task is 1 Issue that follows the GitHub Issue convention, and the plan links each Issue in the order of the build.
- [ ] `scripts/check_plan_issues.py` passes for the milestone of the change.
- [ ] A small change has 1 Issue and no milestone.
- [ ] The owner agreed with the tasks before the Issues existed, and approved the plan after the Issues existed.
