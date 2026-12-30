# Spec: how a problem in production becomes an issue

For [issue #234](https://github.com/vasapolrittideah/wongchon/issues/234). The facts behind it are in [agents-that-read-production-data.md](../../research/agents/agents-that-read-production-data.md) and [production-signals-and-alerts.md](../../research/tooling/production-signals-and-alerts.md).

This file is not finished. The requirements, the design and the risks follow once every topic below is settled.

## To confirm

One topic at a time, in this order:

1. **What happens when a problem is urgent, and how does the person hear of it?** In every option, a problem is urgent if users cannot do the main task of the product, if data is being lost, or if data was exposed. The script can see only the first of these, when the check from outside fails. An agent changes nothing in production. The person stops the harm first, such as with a [rollback](../../../conventions/rollbacks.md), and nobody waits for an issue. The options for the message:
   - **A. A message straight to the person's phone or email, only for urgent problems.** It comes from the tool that watches and not from GitHub, and is sent before the issue is opened. The same way tells the person that the script itself has stopped. Everything else is only an issue.
   - **B. Only GitHub's notifications.** Nothing has to be set up, but an issue that a script opens with the account of the person may tell nobody.
   - **C. A message for every new issue.** Nothing is missed, but a person who is told too often stops looking.

   If the choice is wrong: with B, the product can be down for hours without anyone knowing. With C, the urgent message is lost among the others. With A, one more tool has to be set up and tested. Proposed: A.
2. **Does each alert need a runbook?**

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

**What happens when a problem is already known, or comes back?**

- The script recognises a problem by a key: the kind of error and its place in the project's own code, or the name of the check or the job.
- **An issue with this key is open:** no other is opened.
- **The issue is closed as completed:** a new issue that links to the old one, if the problem happens in a version that has the fix.
- **A person closed the issue as not planned:** no new issue.
- **A flood:** at most five new issues a day, which is a guess. What goes beyond that is collected in one issue, and starts no agent.

Not chosen: opening the old issue again, because one issue would then lead to several pull requests, and a new issue also after "not planned". Decided by @vasapolrittideah on 2026-12-30.
