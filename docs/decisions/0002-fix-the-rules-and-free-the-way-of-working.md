# ADR-0002: Fix the rules, and leave the way of working to the agent

[@vasapolrittideah](https://github.com/vasapolrittideah) decided this on 2026-12-28, one topic at a time, in [issue #124](https://github.com/vasapolrittideah/wongchon/issues/124).

## Context and problem statement

Wongchon gives one decided rule instead of a list of options. Nothing said how strict that is. May a project change a number in a rule? Does a rule say how an agent works, or only what must come out? And how far does Wongchon reach beyond Git and GitHub?

The three questions are in one record because the answers depend on each other. Little freedom for the project is acceptable only if the rules leave out what does not have to be fixed.

## Considered options

The option in bold was chosen.

| Question | Options |
|---|---|
| What may adopters adjust? | Nothing · **Only values on a short list** · Every rule, with a recorded reason |
| How much freedom does an agent get? | Detailed steps · **Strict results and approval points, with three kinds of exceptions** · Full freedom |
| How far does the scope reach? | Only Git and GitHub · **Git and GitHub in full, and only the handoffs elsewhere** · Every stage, with knowledge about engineering |

## Decision outcome

The result is in [docs/principles.md](../principles.md), with the tests for an adjustable value and for a rule about the way of working. This record holds only the reasons.

### What adopters may adjust

- **Nothing** was not chosen, because a limit of three open branches in a repository cannot work for a team of five. A user of agent-skills asked for settings for each project because copies of the rules drift away from the original.
- **Every rule** was not chosen, because it is the mix of processes that the [README](../../README.md#which-projects-it-fits) rules out. Prettier is sorry for some of its options, which made teams argue and are hard to remove.
- The three tests are adapted from the questions that BMAD-METHOD asks its authors.

This is how the main other numbers in our rules came out on 2026-12-28. The trial project will test the first three, and Step 6.2 of the [roadmap](../../ROADMAP.md) can change them for everyone. Step 4.6 looks at the rest. The numbers for [Renovate](../../COMMANDS.md#updates-from-renovate) wait for Step 4.5, which decides whether adopters get it at all.

| Value | Why it is not adjustable |
|---|---|
| [400 changed lines](../../conventions/pull-requests.md#size) in a pull request | The author can explain why the work was not split |
| [Two days](../../conventions/branches.md) for a branch | The work can be split |
| [Three rounds](../../conventions/pull-requests.md#rounds) of the agent's review | A person decides what is left |
| [72 characters](../../conventions/commits.md#subject) in a commit subject | Nothing about a project makes it need another number |

The sources are in [tooling/adjustable-and-fixed-rules.md](../research/tooling/adjustable-and-fixed-rules.md).

### Freedom of the agent

- **Detailed steps** were not chosen, because they can hold a strong model back. They may help weaker models.
- **Full freedom** was not chosen, because the rules that prevent harm, such as a worktree for each branch, would go too.

The evidence is mixed and is in [agents/rules-and-strong-models.md](../research/agents/rules-and-strong-models.md).

### Scope

- **Only Git and GitHub** was not chosen, because [ADR-0001](0001-adapt-the-two-ai-native-sdlc-articles.md) keeps six stages.
- **Every stage with knowledge about engineering** was not chosen, because it would be large, go out of date quickly and repeat other tools.

Outside Git and GitHub, a rule may still reach inside a stage if it meets one of the three tests in [principle 2](../principles.md#2-strict-about-results-free-in-the-way-of-working). The choices in ADR-0001 stay, such as running unattended agents in a sandbox and scanning for security problems on a schedule.

Whether Wongchon depends on agent-skills, adapts it or has skills of its own was still open here. [ADR-0003](0003-adapt-parts-of-agent-skills.md) decides it.

### Consequences

- Good, because a new rule or option can be judged by the same few questions each time.
- Good, because the rules do not have to change each time a model gets better at working alone.
- Good, because projects stay alike, and the few differences are written down with a reason.
- Bad, because a project that needs one other rule has to convince Wongchon or do without it.
- Bad, because an adjustable value is a promise: later versions have to keep accepting it.
- Bad, because weaker models may do worse without detailed steps.
- Bad, because some existing rules may not fit. Steps 4.6 and 4.8 compare each of them with the principles.
- Bad, because we found no comparison of fixed and adjustable rules, so this is a judgement that the trial project will test.
