# Issue status

How GitHub's issue statuses work, when GitHub changes one by itself, and how others mark work as started.

## What the sources say

**GitHub's issue statuses**

- They have been in public preview since 23 November 2026. The values are fixed: Draft, Backlog, Todo, In progress, In review, Done, Not planned and Duplicate.
- `Draft` came on 21 December 2026. GitHub describes it for an issue that is still being refined, so that others know not to pick it up yet. It says that agents can create draft issues for a person to review before the work begins. Boards collapse its column.
- We found no limit by plan and no way to turn them off. A user reports the same.
- GitHub changes the status by itself in these cases:

| Event | New status |
|---|---|
| Issue opened or reopened | Backlog |
| A person is assigned | Todo |
| An agent such as Copilot is assigned | In progress |
| Draft pull request linked | In progress |
| Ready pull request linked, or a draft marked as ready | In review |
| Last ready pull request closed without merging, unlinked or made a draft | In progress |
| Issue closed | Done, Not planned or Duplicate, by the reason |

- Pushing a branch is not in the list, so GitHub cannot see work that has no pull request yet.
- The REST API can set a status. `gh issue` has no option for it. Setting Done closes the issue.
- `GITHUB_TOKEN` in GitHub Actions can set one.

**Reported problems**

- One team says that pull requests opened through the Claude GitHub App did not move their issues. Their agent now sets the status itself.
- Another says that assigning with `gh` left an issue in Backlog. This could not be reproduced.
- In nine public repositories, 113 open issues had a ready pull request, but only 38 were In review.

**How others mark work as started**

- Matt Pocock's skills assign the issue as the first step and skip issues that are assigned.
- BMAD takes only unassigned tickets and then adds an `in-progress` label. agent-skills has no rule for this.
- Labels and assignees cannot guarantee that only one agent takes an issue.

## What we observed

On 25 December 2026, with [issue 9](https://github.com/vasapolrittideah/wongchon/issues/9) of this repository:

- The new issue started as `Backlog`.
- `gh api -X PATCH` with `status="In progress"` worked, and the issue returned the new status straight away.
- A search for `status:"In progress"` did not find the issue seconds later. It did when we repeated it shortly after.
- Opening [pull request 10](https://github.com/vasapolrittideah/wongchon/pull/10) with `Closes #9`, using `gh` on a computer, moved the issue to `In review` without our help. The first check still showed `In progress`, and the next one a few seconds later showed `In review`.

## Limits of the evidence

- The preview can change, and we do not know when it ends.
- Outside contributors may explain many of the issues that were not In review.
- In a cloud session the command works, but GitHub [did not set `In review` by itself](../agents/claude-code-cloud-sessions.md#github-commands-in-a-cloud-session) there.
- Nothing we found prevents two agents that start at the same moment from taking the same issue.

## Sources

Read on 2026-12-25 by a research subagent.

- GitHub: [about issue statuses](https://docs.github.com/en/issues/tracking-your-work-with-issues/learning-about-issues/about-issue-statuses), [events that change them](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/issue-status-webhooks-and-workflows), [REST API for issues](https://docs.github.com/en/rest/issues/issues), [preview announcement](https://github.blog/changelog/2026-11-23-issue-statuses-and-repository-boards-are-in-public-preview/) and [Draft status](https://github.blog/changelog/2026-12-21-issue-timeline-preview-on-by-default-and-draft-issue-status)
- `gh`: [request for a status option](https://github.com/cli/cli/issues/14996)
- Reports from users: [no way to turn it off](https://github.com/community/community/discussions/212171#discussioncomment-20290438), [the Claude GitHub App](https://github.com/community/community/discussions/212171#discussioncomment-20582611) and [assigning with `gh`](https://github.com/community/community/discussions/212171#discussioncomment-19955267)
- Marking work as started: [Matt Pocock](https://github.com/mattpocock/skills/blob/main/skills/engineering/setup-matt-pocock-skills/issue-tracker-github.md), [BMAD](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/skills/method/bmad-agent-po/references/board.md) and [cadence, on two agents taking the same issue](https://github.com/cadence-workflow/cadence-ai-samples/issues/63)
- Claude Code: [cloud sessions](https://code.claude.com/docs/en/cloud-environments#github-proxy)

Boards that show these statuses are in [work-tracking/projects-and-boards.md](projects-and-boards.md).

## Used by

- The status rules in [conventions/issues.md](../../../conventions/issues.md#status)
- [Starting on an issue](../../../conventions/issues.md#starting-on-an-issue) in `conventions/issues.md`, and the note for Phase 8 in [ROADMAP.md](../../../ROADMAP.md)
