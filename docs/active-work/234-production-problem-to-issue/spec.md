# Spec: how a problem in production becomes an issue

For [issue #234](https://github.com/vasapolrittideah/wongchon/issues/234). The facts behind it are in [agents-that-read-production-data.md](../../research/agents/agents-that-read-production-data.md) and [production-signals-and-alerts.md](../../research/tooling/production-signals-and-alerts.md).

This file is not finished. The requirements, the design and the risks follow once every topic below is settled.

## To confirm

One topic at a time, in this order:

1. **How are a second issue for the same problem and a flood of issues avoided, and what happens when a solved problem comes back?** In every option, the script recognises a problem by a key, and an open issue with the same key means that no other is opened. The options for a problem whose issue is closed:
   - **A. A new issue that links to the old one,** if the problem happens in a version that has the fix. If a person closed the old one as not planned, nothing is opened. This is what [handoffs.md](../../../conventions/handoffs.md#going-back-to-an-earlier-stage) and the [security scans](../../../conventions/security-scans.md#what-to-do-with-the-findings) already do.
   - **B. The old issue is opened again,** as Sentry, GlitchTip and Rollbar do with their own entries. This goes against the rule that an issue is not reopened after the merge.
   - **C. A new issue in every case,** also after "not planned".

   Against a flood: at most five new issues a day, which is a guess. What goes beyond that is collected in one issue, and starts no agent.

   If the choice is wrong: with A, a problem that a person dismissed can grow without a sign. With B, one issue leads to several pull requests. With C, the person dismisses the same thing again and again. Proposed: A.
2. **What happens when a problem is urgent, and how does the person hear of it?**
3. **Does each alert need a runbook?**

## What a person decided

**What may the agent read when nobody can answer it?** Only selected fields and the code of the project:

1. A script without a model takes a fixed list of allowed fields from the problem and gives the agent nothing else from production.
2. The agent reads these fields and the code. It has no tool that writes, runs commands or uses the network, and it returns text.
3. A second script checks the text and opens the issue.
4. If the agent cannot find the cause, the issue says so. A person can then start a session in which the agent [asks before it reads more](../../../conventions/risky-commands.md).

Not chosen: whole errors and logs after masking, because masking misses data about people and leaves the text of outsiders in, and read-only access to production, which goes against [ADR-0001](../../decisions/0001-adapt-the-two-ai-native-sdlc-articles.md#deploy). Decided by @vasapolrittideah on 2026-12-30.

**Which signals lead to an issue, and which of them start an agent?** Four signals lead to an issue. Only the first one starts an agent, because it names a place in the code where the agent can begin to read:

| Signal | Counts from | Who opens the issue |
|---|---|---|
| An error that the code did not expect | The first time | A script, with what the agent found |
| A check from outside that the product works | Two failures in a row, which is a guess | A script, without an agent |
| A scheduled job that has not succeeded | Two missed runs, as Prometheus advises | A script, without an agent |
| A report from a user | Each time that it is a real problem | A person, or an agent that the person asks |

An error that the code expects, such as a wrong entry in a form, does not count. Neither does a slow answer, because a product with few users has no stable normal value. Not chosen: starting an agent for a failed check or job too, and starting one for reports from users, because their text comes from outsiders. Decided by @vasapolrittideah on 2026-12-30.
