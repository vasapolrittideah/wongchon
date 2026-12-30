# Spec: how a problem in production becomes an issue

For [issue #234](https://github.com/vasapolrittideah/wongchon/issues/234). The facts behind it are in [agents-that-read-production-data.md](../../research/agents/agents-that-read-production-data.md) and [production-signals-and-alerts.md](../../research/tooling/production-signals-and-alerts.md).

This file is not finished. The requirements, the design and the risks follow once every topic below is settled.

## To confirm

One topic at a time, in this order:

1. **What may the agent read when nobody can answer it?** The options:
   - **A. Only selected fields and the code.** A script without a model takes a fixed list of fields from the error, such as its kind, the place in the code, the version, the time and the count. The agent gets these and the code of the project, has no tool that writes, runs commands or uses the network, and returns text. A second script opens the issue. If the cause stays unknown, the issue says so, and a person can start an agent that asks before it reads more.
   - **B. Whole errors and logs after masking.** The agent sees more, but the best patterns in one study found only 23.5% of the IDs and 72.0% of the usernames, and masking does not remove text from outsiders.
   - **C. Read-only access to production.** The agent sees the most. This goes against [ADR-0001](../../decisions/0001-adapt-the-two-ai-native-sdlc-articles.md#deploy), which gives such agents no credentials for production.

   If the choice is wrong: with A, more issues have no cause. With B or C, data about people reaches the model or a public issue, and text in a log can steer the agent. Proposed: A.
2. **Which signals lead to an issue, and which of them start an agent?**
3. **How are a second issue for the same problem and a flood of issues avoided, and what happens when a solved problem comes back?**
4. **What happens when a problem is urgent, and how does the person hear of it?**
5. **Does each alert need a runbook?**
