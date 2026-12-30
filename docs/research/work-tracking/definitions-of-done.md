# Definitions of done

When other processes and tools for agents count work as done, what they do with a criterion that nobody can check, and whether a definition of done or a checklist helps an agent. What counts as evidence for a finished change is in [agents/evidence-that-a-change-works.md](../agents/evidence-that-a-change-works.md).

## What the sources say

**Where the end is**

- The Scrum Guide has one definition for the whole product. Work that does not meet it cannot be released or shown, and goes back to the backlog. A release is not part of the definition. The guide does not mention acceptance criteria.
- GitLab's definition for a merge request goes past the merge. Some points are checked only after it, such as that the change works in production without new errors.
- GitLab's definition for a whole feature lets work move to a follow-up with a clear scope and a reason.
- agent-skills has a list of 20 points for the whole project, beside the acceptance criteria of each task. Work needs both. The file first says that every change must meet the whole list, and later asks only for a part of it for a task or a feature. It does not say what to do with a point that does not apply. The only checker that it names is the person who approves.
- pstack ends most work with an open pull request. Its playbook for looking after one stops when it is ready to merge, and its playbook for shipping ends at the merge, which the agent confirms by reading the pull request again.
- superpowers ends a branch with a choice for the person: merge it, open a pull request or keep it. Merging includes removing the worktree and the branch.
- Claude Code has no definition of its own. With `/goal`, a person sets a condition, and a separate model decides after each turn whether it is met or impossible. That model sees only the conversation and runs nothing.

**A criterion that cannot be checked or is not met**

- We found no rule for a criterion that could once be checked and no longer can.
- The Scrum Guide names no way to waive the definition for an item.
- The OpenSSF Best Practices Badge has three levels. What a project must do has to be met. What it should do can be left out with a documented reason.
- The W3C Process asks a group to show that its requirements are met, or to explain why they were changed or deferred.
- In one step of GitLab's process, the check of existing data, the owners of the code decide whether it may follow later.
- What these have in common is a reason that others can see, and often someone named who decides. That is our reading, and no source says so.

**Whether a definition helps an agent**

- We found no study that tests a definition of done for a whole project.
- Agents do stop too early. In HandsOffBench, no run that the agent ended by itself had a full score, and the median was 71.3% (Figure 23). The authors propose a check of each requirement before the end, and did not test it.
- Checking the own work against a list of requirements did not help in SatisFix. An agent that did so solved 44.25% of the tasks of DeepSWE, the same as without it. SatisFix, which asks the agent about the choices that it made, reached 50.22% (Table 2, GPT-5.6-Luna, the mean of four runs).
- A separate judge helped an agent that sets up analysis tools. With a separate call to the same model, 89% of the tasks were done according to a check by hand, and 69% without a judge. With another model as the judge it was 80% (AnalysisBench, Table VI, DeepSeek-V3.2, one run).
- An enforced gate with a separate checker showed no gain on short tasks. 15 of 15 tasks passed the hidden tests with it, at 1.60 times the tokens of the plain setup, and also with written rules only, at 1.12 times. The plain setup already had general rules and passed 14 (Table 13 of the gate study, the second batch). The authors say that the tasks were too easy to show a difference.

**One long list or several places**

- The more instructions at once, the more are missed. In IFScale, Claude Opus 4 without extended thinking put 100% of the required words into a report at 50 instructions, 94.6% at 100 and 44.6% at 500 (results table for each model).
- In OctoBench, Claude Opus 4.5 met 85.64% of the single checks, but all checks of a task in only 28.11% of the tasks (Table 2, the average of three judges). A task had 32.7 checks on average (Table 1).
- The same content passed 42.0% of 410 trials as one file, and 46.1% as a short file with links to others (SkillJuror, Table 3). The difference is 4.1 points, with an interval of 6.0 points in both directions, so it can be chance.

## Limits of the evidence

- No study compares one definition of done with the same points in several files, or one end of the work with another.
- The process documents say what an organisation asks for, not whether it works. W3C and OpenSSF are about standards and whole projects, not about single issues.
- Of pstack, we read the playbooks under Sources and searched the rest by keyword.
- AnalysisBench ran each setup once, on 35 tasks. IFScale counts words in a report and tests models from 2025. OctoBench does not vary the number of checks.
- None of the results covers Opus 5.6 or Sonnet 5.6. All the studies are on arXiv, and we read only the parts named.

## Sources

Read on 2026-12-30 by a research subagent. The author agent compared every number and statement above with the page that it comes from.

- [Scrum Guide](https://scrumguides.org/scrum-guide.html), November 2020
- GitLab: [definition of done for a merge request](https://docs.gitlab.com/development/contributing/merge_request_workflow/#definition-of-done) and [for a feature](https://docs.gitlab.com/development/definition_of_done/)
- agent-skills: [definition of done](https://github.com/addyosmani/agent-skills/blob/abeb209c43eb9fff62ab078d48c16d8d11d6257c/references/definition-of-done.md)
- pstack: [opening a pull request](https://github.com/cursor/plugins/blob/af458a9b16b38f5777f6961c27cd628910380dfa/pstack/skills/poteto-mode/playbooks/opening-a-pr.md), [looking after one](https://github.com/cursor/plugins/blob/af458a9b16b38f5777f6961c27cd628910380dfa/pstack/skills/poteto-mode/playbooks/babysit.md) and [shipping](https://github.com/cursor/plugins/blob/af458a9b16b38f5777f6961c27cd628910380dfa/pstack/skills/poteto-mode/playbooks/shipping.md)
- superpowers: [finishing a development branch](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/finishing-a-development-branch/SKILL.md)
- Claude Code: [`/goal`](https://code.claude.com/docs/en/goal)
- OpenSSF: [criteria of the Best Practices Badge](https://github.com/coreinfrastructure/best-practices-badge/blob/main/docs/criteria.md)
- W3C: [Process Document of 18 August 2025](https://www.w3.org/policies/process/20250818/), section 6.3.7
- Research: [HandsOffBench](https://arxiv.org/html/2612.01122v1), [SatisFix](https://arxiv.org/html/2611.16289v1), [AnalysisBench](https://arxiv.org/html/2604.11270v3), [the gate study](https://arxiv.org/html/2612.31933v1), [IFScale](https://arxiv.org/html/2507.11538v1), [OctoBench](https://arxiv.org/html/2601.10343v2) and [SkillJuror](https://arxiv.org/html/2606.11543v1)

## Used by

- The rules on [when a pull request is ready to merge and when work is done](../../../conventions/merging.md#ready-to-merge)
- The rule on [ticking the acceptance criteria](../../../conventions/issues.md#ticking-the-acceptance-criteria)
- The table on the definition of done in [ADR-0003](../../decisions/0003-adapt-parts-of-agent-skills.md)
- The note on the two lists for Step 6.2 in [ROADMAP.md](../../../ROADMAP.md)
