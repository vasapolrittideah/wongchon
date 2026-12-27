# Task trackers outside GitHub

What Jira, ClickUp and Linear offer that GitHub Issues does not, how they connect to GitHub, and when a team may need one.

## What the sources say

**What they add**

- Jira, ClickUp and Linear offer more for people who do not write code, for customer requests, for work across several repositories, and for reports.
- We found no evidence that a team of up to five needs one. We also found small teams that choose Linear and work well with it.

**Connection to GitHub**

- Linear can sync issues with GitHub, in one direction or both. Its list of synced fields does not include milestones, issue types or Blocked by.
- Atlassian's app links branches, commits and pull requests to Jira. Its pages do not mention syncing issues, which other companies sell as an add-on.
- ClickUp links branches, commits and pull requests by task ID.
- `Closes #42` closes only GitHub issues. Linear uses its own form, such as `Fixes ENG-123`.
- One project had duplicates while it moved from Linear to GitHub, and warned that cancelling many issues in Linear could close real ones on GitHub.

**Teams that moved**

- cmsy moved to GitHub Issues because every agent can use `gh`, while Linear's connection was not always available.
- Cotera, with six engineers, moved to Linear. Its trouble with GitHub began at around 300 issues.
- Dexter and Rue keep their issues in Linear and work with agents.

**Similar tools**

- agent-skills and BMAD let each project choose its tracker. Both keep one place as the working source.

**Signs that a team has outgrown GitHub Issues**

- From Cotera: hundreds of open issues, with search and sorting a daily complaint, and work spread over several repositories.
- Our own reading: people without a GitHub account change work every week, requests must be traced back to each customer, or a contract asks for controls that GitHub lacks.

## Limits of the evidence

- Much of what the trackers offer comes from the companies that sell them. Cotera sells services related to Linear.
- The accounts of moving are single stories. Our search favoured moves to GitHub, so it shows no trend.
- We could not read ClickUp's help page, so we do not know whether it can sync issues.
- We found little about ClickUp, and no detailed account of a small team leaving Jira.
- We did not test any tracker or sync.

## Sources

Read on 2026-12-25 by a research subagent.

- GitHub: [linking a pull request to an issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue)
- Companies that sell trackers: [Linear](https://linear.app/docs/github.md), [Jira](https://support.atlassian.com/jira-cloud-administration/docs/integrate-with-github/), [an add-on that syncs Jira](https://marketplace.atlassian.com/apps/794321141/github-issues-sync-for-jira) and [ClickUp](https://clickup.com/integrations/github)
- Moved to GitHub Issues: [Frapp](https://github.com/frapplive/Frapp/issues/680) and [cmsy](https://github.com/farhantawfeeq56/cmsy/issues/29)
- Using Linear: [Cotera](https://cotera.co/articles/linear-vs-github-issues-comparison), [Dexter](https://github.com/cvburgess/dexter/blob/main/AGENTS.md) and [Rue](https://github.com/rue-language/rue/blob/trunk/AGENTS.md)
- Similar tools: [agent-skills](https://github.com/addyosmani/agent-skills/blob/main/skills/planning-and-task-breakdown/SKILL.md) and [BMAD](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/plan/set-up-the-ticket-tree.md)

## Used by

- The rule on where work is tracked in [conventions/issues.md](../../../conventions/issues.md#where-work-is-tracked)
