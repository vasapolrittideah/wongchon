# Issue priority

Ways to show which issue comes first: GitHub's Priority field, labels, and the order in a milestone. It also covers whether priority values help.

## What the sources say

**GitHub's Priority field**

- The values are Urgent, High, Medium and Low. They can be renamed, added to or deleted.
- It is managed for the whole account, like issue types. Organisations have had it since July 2026 and personal accounts since November 2026. It is not a preview.
- By default, people outside the repository cannot see the values.
- The REST API can set it. `gh` has no option for it.

**Labels**

- Of 23 repositories we checked, six used labels for priority. lazygit, uv, agent-skills and Matt Pocock's skills are among those that do not.
- High values can stay open for a long time. In cli/cli, 42 of 55 open issues with `priority-2` were more than six months old.
- cli/cli, Kubernetes and BMAD write down what each level means. In Kubernetes, critical means dropping other work.

**Order without a value**

- Open issues in a milestone can be dragged into order. We found no way to read that order with the API.
- Matt Pocock's skills take the first sub-issue that is not blocked and not assigned.

**Does it help?**

- A study from 2023 reports that labels do little to help prioritise issues.
- We found no evidence that priority values help a small team.

## Limits of the evidence

- We read only a summary of the study's abstract. It covers labels, not the Priority field.
- We could not measure how many projects use the field, because its values are hidden from outsiders.
- The repositories were picked by hand.
- Taking the lowest issue number first is our own rule. It gives one clear answer, but a low number does not mean that an issue matters more.

## Sources

Read on 2026-12-25 by a research subagent.

- GitHub: [issue fields](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/managing-issue-fields), [fields for organisations](https://github.blog/changelog/2026-07-02-issue-fields-are-now-generally-available/), [fields for personal accounts](https://github.blog/changelog/2026-11-11-issue-types-and-fields-are-available-for-personal-accounts/), [REST API for field values](https://docs.github.com/en/rest/issues/issue-field-values) and [ordering a milestone](https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/about-milestones)
- `gh`: [request to set issue fields](https://github.com/cli/cli/issues/13948)
- Levels defined: [cli/cli](https://github.com/cli/cli/blob/trunk/docs/triage.md), [Kubernetes](https://github.com/kubernetes/community/blob/master/contributors/guide/issue-triage.md) and [BMAD](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/skills/method/bmad-agent-po/assets/bug-template.md)
- Choosing the next issue: [Matt Pocock](https://github.com/mattpocock/skills/blob/main/skills/engineering/setup-matt-pocock-skills/issue-tracker-github.md)
- Study: [labels and prioritising issues](https://doi.org/10.1109/ASE56229.2023.00044)

## Used by

- The rule for choosing the next issue in [conventions/issues.md](../../../conventions/issues.md#choosing-the-next-issue)
