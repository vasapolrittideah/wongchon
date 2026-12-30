# Spec: how a problem in production becomes an issue

For [issue #234](https://github.com/vasapolrittideah/wongchon/issues/234). The facts behind it are in [agents-that-read-production-data.md](../../research/agents/agents-that-read-production-data.md) and [production-signals-and-alerts.md](../../research/tooling/production-signals-and-alerts.md).

This file is not finished. The requirements, the design and the risks follow once every topic below is settled.

## To confirm

One topic at a time, in this order:

1. **Which signals lead to an issue, and which of them start an agent?** These would lead to an issue in every option: an error that the code did not expect, a check from outside that fails, a scheduled job that has not succeeded, and a report from a user. They differ in what starts an agent:
   - **A. Only an unexpected error.** It names a place in the code, so the agent has something to read. For a failed check or job, the script opens the issue by itself. A report from a user goes to a person, who can ask an agent.
   - **B. Everything that the script sees,** so also a failed check or job. This is one rule for all, but the agent then often has only a name, a time and a version.
   - **C. Reports from users too.** Their text comes from outsiders, which goes against the choice on what the agent may read.

   If the choice is wrong: with A, some issues have no first look at the cause. With B, runs cost tokens and find nothing. Nobody has measured either. Proposed: A.
2. **How are a second issue for the same problem and a flood of issues avoided, and what happens when a solved problem comes back?**
3. **What happens when a problem is urgent, and how does the person hear of it?**
4. **Does each alert need a runbook?**

## What a person decided

**What may the agent read when nobody can answer it?** Only selected fields and the code of the project:

1. A script without a model takes a fixed list of allowed fields from the problem and gives the agent nothing else from production.
2. The agent reads these fields and the code. It has no tool that writes, runs commands or uses the network, and it returns text.
3. A second script checks the text and opens the issue.
4. If the agent cannot find the cause, the issue says so. A person can then start a session in which the agent [asks before it reads more](../../../conventions/risky-commands.md).

Not chosen: whole errors and logs after masking, because masking misses data about people and leaves the text of outsiders in, and read-only access to production, which goes against [ADR-0001](../../decisions/0001-adapt-the-two-ai-native-sdlc-articles.md#deploy). Decided by @vasapolrittideah on 2026-12-30.
