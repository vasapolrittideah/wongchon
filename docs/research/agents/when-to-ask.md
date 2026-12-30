# When agents stop and ask

When an agent should stop for a person and when it should go on, how carefully people answer, and how questions are asked. How agents behave when they do not know something is in [agents/guessing-and-uncertainty.md](guessing-and-uncertainty.md), and when they stop trying to solve a problem is in [agents/when-to-stop-trying.md](when-to-stop-trying.md).

## What the sources say

**When to stop**

| Source | Stops for |
|---|---|
| superpowers | An irreversible or destructive step, and three more named cases. Everything else is decided and written down as a ruling, with the reason and what it costs if it is wrong |
| agent-skills, `/build auto` | One yes to the whole plan. After that, risky or irreversible work, such as permissions, payments, secrets or anything that `git revert` cannot undo, and problems that it cannot settle |
| pstack, when it runs by itself | Irreversible steps, choices about the product or taste that no experiment can settle, and real dead ends |
| Anthropic's guide for Claude Fable 5.2 | Risky or irreversible steps. It advises naming the steps that need no approval, because telling the model to act more freely is too vague |

- superpowers changed its rule after one session waited almost nine hours for an answer to something that the agent could have decided.
- Anthropic tested a text that tells Claude Sonnet 5.6 to choose the sensible option and say what it chose. The model stopped much less often, but guessed more often when it should have asked, and made edits that nobody had asked for.
- In a test by Anthropic, one broad rule about messages made Claude Fable 5.2 hold back about half of its routine messages.

**How carefully people answer**

- Anthropic reports that users of Claude Code approve 97% of permission prompts, but reject 39% of the plans that they are shown.
- In an experiment by Anthropic, 1,053 paid testers each met one dangerous command among the prompts. They stopped 13.6% of them.
- Among new users, about 20% of Claude Code sessions approve everything automatically. With experience, this grows to over 40%.

**Whether agents notice danger**

- In a study of unclear requests for work on servers, agents acted in 65.5% of the runs when the possible damage was small and in 64.0% when it was large.
- In another study, Claude Code went beyond its task in 17.1% of the runs when the text that says what is allowed was taken out, and in none with it.

**How to ask**

| Source | Way of asking |
|---|---|
| agent-skills, `interview-me` | One question at a time. A group is skimmed, and the third question often depends on the first answer |
| HumanLayer, `grill-me` | One at a time, because several at once are confusing |
| Matt Pocock, `grilling` | In rounds, since July 2026. A round has every question that can be answered now, and never one that depends on another in the same round. Before, it asked one at a time |

- All three attach the agent's own suggestion to each question.
- **When:** in a study with more than 6,000 runs, an answer about the goal lost nearly all its value once 10% of the work was done. Missing input stayed useful until about 50%.
- Anthropic's guide for Claude Fable 5.2 says to go on with work that does not depend on the answer.

## Limits of the evidence

- We found no study that compares asking one question at a time with asking several together, and none about rules like ours or about people who work alone.
- Anthropic measured its own product, and sells the alternative to permission prompts. The testers did not work on their own code. A permission prompt is also a smaller question than the ones in our rules.
- That people reject more plans than prompts does not show that fewer questions make them more careful.
- In the study of timing, the answers were put in by the researchers, and two of its three sets of tasks are not about code.
- The skills are the experience of their authors.

## Sources

Read on 2026-12-28. Research subagents found the pages, and the agent that wrote this file checked each claim against the text of the original pages.

- Skills: superpowers' [plan execution](https://github.com/obra/superpowers/blob/main/skills/executing-plans/SKILL.md) and [release notes](https://github.com/obra/superpowers/blob/main/RELEASE-NOTES.md), agent-skills' [`/build`](https://github.com/addyosmani/agent-skills/blob/main/.claude/commands/build.md) and [`interview-me`](https://github.com/addyosmani/agent-skills/blob/main/skills/interview-me/SKILL.md), pstack's [autonomous run](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/autonomous-run.md), HumanLayer's [`grill-me`](https://github.com/humanlayer/humanlayer/blob/main/.claude/skills/grill-me/SKILL.md), and Matt Pocock's [`grilling`](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md) with [its change to rounds](https://github.com/mattpocock/skills/commit/a4b2009a)
- Anthropic: [auto mode as the default](https://claude.com/blog/auto-mode-default-in-claude-code), [how much people let agents do](https://www.anthropic.com/research/measuring-agent-autonomy), and the guides for [Claude Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2) and [Claude Sonnet 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6)
- Studies: [timing of questions](https://arxiv.org/html/2605.07937), [unclear requests](https://arxiv.org/html/2607.02294v1) and [going beyond the task](https://arxiv.org/abs/2605.18583)

## Used by

- [ADR-0005](../../decisions/0005-let-a-person-decide-from-a-brief.md)
- [ADR-0007](../../decisions/0007-one-yes-for-a-release-and-a-branch-stable.md)
- [When to ask](../../../AGENTS.md#when-to-ask) in `AGENTS.md`
- The rules in [conventions/prototypes.md](../../../conventions/prototypes.md)
- The single question for [cancelled work](../../../conventions/cancelled-work.md#the-question)
