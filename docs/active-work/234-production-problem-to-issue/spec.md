# Spec: how a problem in production becomes an issue

For [issue #234](https://github.com/vasapolrittideah/wongchon/issues/234). The facts behind it are in [agents-that-read-production-data.md](../../research/agents/agents-that-read-production-data.md) and [production-signals-and-alerts.md](../../research/tooling/production-signals-and-alerts.md).

This file is not finished. The requirements, the design and the risks follow once every topic below is settled.

## To confirm

**Does each alert need a runbook?** agent-skills asks for three lines for each alert: what it means, what to check first, and whom to tell. The options:

- **A. Only an alert that sends an urgent message.** Three lines in the project's `COMMANDS.md`, beside `Rolling back production`: what the message means, what to look at first, and how to stop the harm. The third line replaces "whom to tell", because a person who works alone has nobody else to call.
- **B. Every alert,** in a file of its own in `docs/runbooks/`, as agent-skills asks.
- **C. None.** The person looks at the code and at the section on rollbacks.

If the choice is wrong: with A, a failed job has no written first step. With B, there are more files, and they go out of date as fast as production changes. With C, the person has to work out the first step while the product is down. The evidence that runbooks help is weak in every case. Proposed: A.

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

**What happens when a problem is urgent, and how does the person hear of it?** A problem is urgent if users cannot do the main task of the product, if data is being lost, or if data was exposed. The script sees only the first of these, when the check from outside fails. A person judges the other two.

- **The message goes straight to the person's phone or email,** only for an urgent problem, and before the issue is opened. It does not depend on GitHub's notifications.
- **The same way tells the person that the script itself has stopped.** Something outside the script has to notice that.
- **The person stops the harm first,** such as with a [rollback](../../../conventions/rollbacks.md). Nobody waits for an issue, and an agent changes nothing in production by itself.
- Every other problem is only an issue.

Not chosen: only GitHub's notifications, because an issue that a script opens with the account of the person may tell nobody, and a message for every new issue. Decided by @vasapolrittideah on 2026-12-30.
