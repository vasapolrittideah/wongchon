# ADR-0005: Let a person decide from a brief, by the risk of the change

[@vasapolrittideah](https://github.com/vasapolrittideah) decided this on 2026-12-28, one topic at a time, in [issue #138](https://github.com/vasapolrittideah/wongchon/issues/138).

## Context and problem statement

A person decides every merge. Agents can write more than one person can read, so that person easily becomes the bottleneck. Yet a decision without knowing the change is worth little. What does a person approve and read, and when does an agent stop to ask?

[ADR-0001](0001-adapt-the-two-ai-native-sdlc-articles.md#human-approval-and-risk) chose risk levels but not what they are. This record adds them and replaces three parts of ADR-0001: that a person reads every line of high-risk work, that an agent asks at every difference between its plan and the spec, and that it asks again before every departure from a high-risk plan that a person approved.

## Considered options

The option in bold was chosen.

| Question | Options |
|---|---|
| How many risk levels? | Two · **Three, by the harm of a mistake** · Three, from a list of areas |
| Where is the level written? | **In a line of the issue** · In a label |
| What does a person read before a merge? | The main code, and every line for high risk · **A brief, and the risky lines for High** · Only a brief |
| Who writes the brief? | The author agent · **The reviewing agent** |
| Does High need more approvals in a team? | **No** · Yes, two reviewers |
| When does an agent ask during the work? | At every difference from the spec and every open choice · **Only for named cases** · When it senses danger |
| How does it ask? | Everything at once · **One topic at a time, with small questions together** |
| How is an issue marked as ready for an agent? | **Not at all** · The status `Draft` · The status `Todo` · A label |

## Decision outcome

The rules are in these places:

- [Risk level](../../conventions/issues.md#risk-level) and [starting on an issue](../../conventions/issues.md#starting-on-an-issue)
- [The decision brief](../../conventions/pull-requests.md#the-decision-brief) and [what a person reads](../../conventions/pull-requests.md#the-humans-review)
- [When to ask](../../AGENTS.md#when-to-ask) and [departing from a spec or a plan](../../conventions/work-documents.md#departing-from-them)

The reasons:

- **Three levels,** because Low has to be a group of its own for the [goal](0001-adapt-the-two-ai-native-sdlc-articles.md#the-goal-for-low-risk-work) that low-risk work merges without a person. Not a list of areas alone, because a corrected comment in a sensitive file would count as risky. See [pull-requests/risk-levels.md](../research/pull-requests/risk-levels.md).
- **No label,** because the reason has to be in the issue anyway, and a second copy can disagree with it.
- **A brief,** because it asks a person only for what a person has to decide. The idea comes from the `ketchup` skill of pstack. Not a brief alone, because one team that stopped reading code [later rewrote it from scratch](../research/pull-requests/human-reading-and-decision-briefs.md).
- **The reviewing agent writes it,** because an author tends to miss their own mistakes, and a description by the author sometimes [disagrees with the code](../research/pull-requests/human-reading-and-decision-briefs.md). In the one study we found, that was rare. Apart from the commit that the brief names, the author agent changes it only in two cases. It marks a [fix that no other agent has to check](../../conventions/pull-requests.md#late-fixes). This exception was added in [issue #152](https://github.com/vasapolrittideah/wongchon/issues/152), because a brief that still called a fixed problem open confused the person who read it. It also adds a finding of a [review command](../../conventions/pull-requests.md#review-commands) that the person has to decide, if no other agent updates the brief after it. This one was added in [issue #192](https://github.com/vasapolrittideah/wongchon/issues/192), because the finding would otherwise not reach the person, and a new agent only for that would cost tokens. The risk is that the author agent describes it in its own favour, but the comment stays open on the pull request.
- **No second reviewer,** because a team of two could not follow the rule.
- **Named cases,** because agents [act about as often when the possible damage is large](../research/agents/when-to-ask.md), so they cannot be left to sense it.
- **One topic at a time,** because an answer often changes the next question.
- **No mark for a ready issue,** because an agent uses the person's account, so GitHub cannot show who set the mark.

### Consequences

- Good, because a person reads about a minute for most changes and is asked less often.
- Good, because two agents rate the risk, which gives the trial numbers on how often the first one rates it too low.
- Bad, because a problem that the agents and CI all miss is more likely to reach `main`.
- Bad, because the agent's recommendation [steers the person](../research/pull-requests/human-reading-and-decision-briefs.md). It comes last for that reason, but that does not remove the effect.
- Bad, because a small fix after the last round can be wrong, and only the author agent has seen it. The brief says so.
- Bad, because the brief of a person who works alone is only in a chat, so a warning that only the brief gave is lost. An issue for a problem after the merge [quotes the pull request](../../conventions/pull-requests.md#the-humans-review) instead. This was decided in [issue #155](https://github.com/vasapolrittideah/wongchon/issues/155), because posting every brief would cost tokens for each pull request.
- Bad, because an agent will sometimes choose wrongly instead of asking, and the person sees it only before the merge.
- Bad, because we found no study that compares a brief with reading the change. The levels, the minute and the limit of three questions are our own judgement, so the trial project will test them.
