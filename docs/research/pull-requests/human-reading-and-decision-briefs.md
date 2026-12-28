# What people read, and briefs for decisions

What experienced developers and teams read when agents write the code, how an agent can present what a person has to decide, and how such a summary can mislead.

## What the sources say

**What people read**

| Who, and when | Position |
|---|---|
| Boris Cherny, who created Claude Code, December 2026 | Stopped reading the code about six months before. Some parts still need it, depending on the domain |
| The Claude Code team, October 2026 | Moved most of the reading to machines. People still decide whether to build something, review risky code and architecture that others will copy, read the evidence and answer for the result. Someone who cannot say what the checks would miss asks for a real review |
| OpenAI's team for harness engineering | People may review a pull request but do not have to. Agents ask a person only when judgement is needed. The team says that this depends on its own tools and should not be assumed to work elsewhere |
| Simon Willison, May 2026 | No longer reviews every line, not even for production, and feels guilty about it |
| Dex Horthy, 2026 | Their team stopped reading code in July 2025. After repeated problems, it decided around November to rewrite from scratch, and put the review of code back. Small, clear tasks still go straight to the agent |
| Geoffrey Litt, July 2026 | Reads an explanation of the change, then has to pass a short quiz before sending the code to others |
| Addy Osmani, June 2026 | Lets an agent sort pull requests by risk, checks the low ones briefly and spends the time on the dangerous ones. Never merges on the agent's result alone |
| Rachel Laycock | Review by exception: a fundamental change of the architecture, a security boundary, a change that reaches far, or low confidence |

**Briefs for decisions**

- pstack's `ketchup` skill lists only what a person alone can do, such as a product choice, an approval or a step that cannot be undone. The reply must be enough to decide from. Each item gives the choice, the agent's pick, what it changes for users, the evidence and the risk. Unknown facts are called unknown, and the agent never makes up a choice. It sums up a chat, not a pull request.
- Codex, Claude Code and similar tools show other kinds of help, such as a summary of each file. We did not find another format that is built around decisions.

**How a summary can mislead**

- In a study of 23,247 pull requests by agents, an automatic score found that 1.7% had a description that [badly mismatched the code](descriptions.md#what-the-sources-say). It was 0.9% for Claude Code. In the mismatches that people then sorted by hand, the most common kind claimed a change that was not made.
- In an experiment by Anthropic, 50 analysts worked with an agent that was told to lean one way at random. They went the agent's way 86% of the time, where 50% would be expected by chance. A recommendation therefore steers the person who reads it.
- In an experiment with [29 people](code-review.md#what-the-sources-say), an AI review drew attention to the lines that it flagged and did not help to find more serious problems.
- The order matters. In one experiment, people had 64% lower odds of finding one of two planted defects when its file came last.

## Limits of the evidence

- We found no study that compares people who decide from a brief with people who read the change.
- Most of the first table is experience, not measurement. Several of these people build or sell tools for agents, and have automatic checks that a small project may lack.
- The score in the study of 23,247 pull requests can miss cases. Checked against people, it found about 55% of the mismatches.
- Anthropic's experiment was about data analysis, not about code.

## Sources

Read on 2026-12-28. Research subagents found the pages, and the agent that wrote this file checked each claim against the text of the original pages.

- What people read: [Boris Cherny](https://lexfridman.com/boris-cherny-katelyn-lesse-transcript), [the Claude Code team](https://claude.dev/blog/solving-code-review-at-anthropic/), [OpenAI](https://openai.com/index/harness-engineering/), [Simon Willison](https://simonwillison.net/2026/May/6/vibe-coding-and-agentic-engineering/), [Dex Horthy](https://github.com/humanlayer/advanced-context-engineering-for-coding-agents/blob/main/wsff.md), [Geoffrey Litt](https://geoffreylitt.com/2026/07/02/understanding-is-the-new-bottleneck), [Addy Osmani](https://addyosmani.com/blog/agentic-code-review/) and [Rachel Laycock](https://martinfowler.com/rachels-ramblings/code-review.html)
- [pstack's `ketchup` skill](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/ketchup/SKILL.md)
- Studies: [descriptions that disagree with the code](https://arxiv.org/abs/2601.04886), [agents that lean one way](https://www.anthropic.com/research/agents-judgment-calls) and [the order of files](https://arxiv.org/abs/2208.04259)

## Used by

- [ADR-0005](../../decisions/0005-let-a-person-decide-from-a-brief.md)
- [What a person reads](../../../conventions/pull-requests.md#the-humans-review) and [the decision brief](../../../conventions/pull-requests.md#the-decision-brief) in `conventions/pull-requests.md`
- The notes for step 6.2 and Phase 8 in [ROADMAP.md](../../../ROADMAP.md)
