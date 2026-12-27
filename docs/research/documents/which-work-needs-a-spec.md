# Which work needs a spec

How published processes decide which work needs a document before the code, such as a spec or a design document, how they tell small work from large work, and what a middle size needs.

## What the sources say

**Sizes and their documents**

| Source | Sizes and documents | What decides the size |
|---|---|---|
| superpowers | A change shown whole in the chat: none. A small change: a short design document. A project: a full one | The agent says how big the work is, and the person can override it |
| BMAD-METHOD v7 | Story, epic, initiative and program. A product requirements document or an architecture is added only when the work raises a question that it answers | What a person can check in one sitting, and how many capabilities it covers. Not team size or deadlines |
| OpenSpec | Lite spec by default, full spec for higher risk | Several teams or repositories, a change to an API or contract, a migration, security or privacy, or ambiguity that would be expensive |
| Kiro | Quick Spec makes the same three documents as a full spec, but without an approval between them | How well the feature is understood |
| agent-skills | None, or a spec | Several files or modules, unclear requirements, or more than 30 minutes of work |
| pstack | None, or one plan with a section for each pull request | No plan for one or two files with an obvious approach |
| Matt Pocock's skills | Build at once, or write a spec and split it into tickets | Whether the build takes several sessions |
| Google, described by Malte Ubl | None, a mini design document of 1 to 3 pages, or one of about 10 to 20 pages | Whether the solution is ambiguous. Without trade-offs, a document has little value |
| Rust's compiler team | A pull request, a proposal in an issue, or an RFC | The proposal in an issue suits most proposals that end users do not notice. An RFC is for significant changes |
| GitLab | A regular light process, or a design document | A complex thing that the team has done many times before may not need the document |

**What the criteria have in common**

- We compared 17 processes. Uncertainty about the solution and the breadth of the change, such as the number of files or teams, were the most common criteria, in 13 each. The count is our own reading, and some cases were hard to assign.
- None used the number of pull requests as its only test. pstack and Pocock come closest.
- Six used risk, such as security or stability, to decide whether a document is needed.
- An agent can check some criteria, such as whether a change touches an API or a schema. Others, such as whether the solution is ambiguous, take judgement.
- The limits disagree. pstack skips the plan for one or two files, while agent-skills wants a spec for several files or half an hour of work.

**A middle size**

- Many of the processes have one. It is usually one short document, or the same documents with fewer approvals. Rust's compiler team uses an issue.
- superpowers tells the agent to stop and move up one size when the work grows.

**What people do**

- A study of spec-driven development interviewed 21 practitioners and looked at Reddit discussions and 266 repositories. Most wrote specs for some work only. They commonly skipped them for small tasks, bugs and scripts that are used once.
- Each person in that study had their own threshold, and nobody described a rule for the whole team.
- One team in the same study reported that work with specs used two to three times the tokens and took about twice as long.

## Limits of the evidence

- We found no study that tests whether a spec helps for work of a certain size. Nearly every threshold is the opinion of its author.
- The figure on tokens is one team's post on Reddit, quoted in the study.
- RFC processes serve many outside contributors, so they fit a solo developer poorly.
- The tools change often. BMAD-METHOD has changed its sizes several times, and we found no data behind the changes.
- Nothing was installed or run.

## Sources

Read on 2026-12-27 by a research subagent. The author agent checked the main statements in the table and in the study against the original pages. It did not check the count over 17 processes again.

- Agent tools: [superpowers](https://github.com/obra/superpowers/blob/main/skills/brainstorming/SKILL.md), [BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/plan/plan-the-work.md), [OpenSpec](https://github.com/Fission-AI/OpenSpec/blob/main/docs/concepts.md), [Kiro's Quick Spec](https://kiro.dev/docs/specs/quick-spec/), [agent-skills](https://github.com/addyosmani/agent-skills/blob/main/skills/spec-driven-development/SKILL.md), [pstack](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/multi-phase-plan.md) and [Matt Pocock's skills](https://github.com/mattpocock/skills/blob/main/skills/engineering/ask-matt/SKILL.md)
- Before agents: [Design Docs at Google](https://www.industrialempathy.com/posts/design-docs-at-google/), [proposals to Rust's compiler team](https://forge.rust-lang.org/compiler/proposals-and-stabilization.html) and [GitLab's architecture workflow](https://handbook.gitlab.com/handbook/engineering/architecture/workflow/)
- Also in the count of 17: [spec-kit](https://github.com/github/spec-kit/blob/main/docs/quickstart.md), an [archived page of Claude Code's best practices](https://web.archive.org/web/20260528171404/https://code.claude.com/docs/en/best-practices.md), [React's RFCs](https://github.com/reactjs/rfcs/blob/main/README.md), [Kubernetes enhancements](https://github.com/kubernetes/enhancements/blob/master/keps/README.md), [Uber's levels](https://newsletter.pragmaticengineer.com/p/rfcs-and-design-docs), [Shape Up](https://basecamp.com/shapeup/1.2-chapter-03) and [one engineer's advice on design documents](https://mmapped.blog/posts/31-effective-design-docs)
- Study: [spec-driven development as prescribed and as practiced](https://arxiv.org/html/2608.25202v4)

What the AI-native SDLC playbook says about `intent.md` and `spec.md` is in [agents/ai-native-sdlc.md](../agents/ai-native-sdlc.md). The size of an issue is in [work-tracking/issue-content.md](../work-tracking/issue-content.md).

## Used by

- The sizes of work in [decision record 0001](../../decisions/0001-adapt-the-two-ai-native-sdlc-articles.md)
