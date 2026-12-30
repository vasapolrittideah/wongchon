# Pull request size and drafts

How large a pull request should be, according to guides, tools and studies, and how draft pull requests work on GitHub.

## What the sources say

**Size**

- Google asks for one self-contained change. It calls 100 lines usually reasonable and 1,000 usually too large, and cites no data. Microsoft's playbook says there is no right size.
- The often repeated 200 to 400 lines comes from a 2006 study of 2,500 reviews in one product group, written by the vendor of a review tool. It measured defects found per line.
- In an experiment with 28 people, splitting a mixed change led to fewer false alarms. The number of defects found did not differ significantly.
- Across 845,316 pull requests, size and time to merge were only weakly related.
- Of 567 pull requests made with Claude Code, 40% had several purposes, against 12% of those made by humans.
- In about 110,000 pull requests, the median was 376 changed lines for Claude and about 60 for humans.
- agent-skills calls 100 lines good, 300 acceptable and 1,000 a reason to split. BMAD sets 200 to 400 as ideal and 800 as the maximum.
- Prow and Danger label or warn about a large pull request by default. Prow skips generated files. Google counts a deleted file as about one line.

**Drafts**

- GitHub does not allow a draft to be merged. Drafts have been available in every repository since May 2025.
- By default, workflows run on drafts too, and marking one ready does not start a new run.
- Tools differ. pstack never opens a draft, Copilot opens one when it is given an issue, and Claude Code's background sessions open one when the task calls for it.

## Limits of the evidence

- No source proves a best number. Our 400 lines is a starting value.
- We found no source on measuring the size of documents, or on counting moved files.
- We found no study that compares drafts with pull requests opened as ready.
- That marking a draft ready starts no new run is our reading of the documented defaults. We did not test it.

## Sources

Read on 2026-12-25 by research subagents.

- Guides: [Google on small changes](https://github.com/google/eng-practices/blob/master/review/developer/small-cls.md), [Microsoft's playbook](https://github.com/microsoft/code-with-engineering-playbook/blob/main/docs/code-reviews/pull-requests.md)
- Research: [the 2006 study](https://static1.smartbear.co/support/media/resources/cc/book/code-review-cisco-case-study.pdf), [splitting changes](https://arxiv.org/pdf/1805.10978), [size and time to merge](https://ar5iv.labs.arxiv.org/html/2203.05045), [Claude Code pull requests](https://arxiv.org/html/2509.14745), [median sizes](https://arxiv.org/html/2604.00917)
- Projects: [agent-skills](https://github.com/addyosmani/agent-skills/blob/main/skills/code-review-and-quality/SKILL.md), [BMAD](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/CONTRIBUTING.md), [Prow](https://github.com/kubernetes-sigs/prow/blob/main/pkg/plugins/size/size.go), [Danger](https://github.com/danger/danger/blob/master/lib/assets/DangerfileTemplate)
- Drafts on GitHub: [behaviour](https://github.com/github/docs/blob/main/content/pull-requests/reference/pull-requests.md), [availability](https://github.blog/changelog/2025-05-01-draft-pull-requests-are-now-available-in-all-repositories), [workflow triggers](https://github.com/github/docs/blob/main/content/actions/reference/workflows-and-actions/events-that-trigger-workflows.md)
- Drafts in agent tools: [pstack](https://github.com/cursor/plugins/tree/main/harness/pstack/claude-code/skills/poteto-mode), [Copilot](https://github.com/github/docs/blob/main/content/copilot/how-tos/use-copilot-agents/cloud-agent/use-cloud-agent-on-github.md), [Claude Code](https://code.claude.com/docs/en/agent-view.md)

## Used by

- The [size](../../../conventions/pull-requests.md#size) and [draft](../../../conventions/pull-requests.md#drafts) rules in `conventions/pull-requests.md`
- The note for step 6.2 in [ROADMAP.md](../../../ROADMAP.md)
- [COMMANDS.md](../../../COMMANDS.md) and [pull-request-checks.yml](../../../.github/workflows/pull-request-checks.yml), for the check that also looks for a `plan.md` in a draft
