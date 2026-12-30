# Agents that read production data without a person

What an agent that a script starts can be kept from doing when nobody can answer it, how text from outsiders in logs steers agents, how data about people is kept out of what an agent reads, and why others let a script write what an agent found. What makes a command harmful is in [another file](harmful-commands-and-approvals.md).

## What the sources say

**When a permission is needed and nobody answers**

| Way to start Claude Code | What happens |
|---|---|
| `claude -p` without a mode | Since version 2.1.302 it starts in Manual mode. A call that needs approval is denied, and the run goes on |
| The mode `dontAsk` | Every call that would ask is denied. Reading in the working folder and allowed tools still work |
| The mode `auto` | A second model decides |
| A cloud scheduled task | Nobody chooses the mode, which is normally auto. It can stop and wait for a person |
| The GitHub Action | Auto mode by default. In a mode that asks, the call is denied |

**What really limits an agent to reading**

- `--tools` says which built-in tools exist, and an empty value removes nearly all of them. It does not cover the tools of MCP servers, which `--disallowedTools "mcp__*"` removes.
- `--allowedTools` only approves tools in advance. It takes none away.
- Plan mode is no guarantee, because a shell command can still change files.
- The sandbox for Bash limits only shell commands. The documentation calls it not sufficient alone for a run that nobody watches, and names a container or a virtual machine for that.
- Isolation does not change what is sent to the model.
- The prompt and `CLAUDE.md` are only instructions.
- `--json-schema` makes the agent answer in a fixed form. `--max-turns` has no limit by default.
- `claude -p` works on a plan such as Pro or Max, with a token from `claude setup-token`. `--bare`, which leaves out the settings of the project, needs an API key.
- A cloud scheduled task gets all connectors by default, also those that write.

**An agent returns text, and a script writes**

- In GitHub Agentic Workflows, the agent only reads. A separate job with the permission to write creates the issue, at most one by default. GitHub gives as reasons that an agent that was taken over could leak secrets or flood the repository.
- OpenAI's example for the Codex Action has the same two jobs.
- Anthropic advises keeping credentials outside the reach of the agent. We found no page of Anthropic that says that a script should open the issue.
- A paper on design patterns says that a model without tools can still write text that an attacker controls.

**Text from outsiders in logs**

| Source | What happened |
|---|---|
| AIOpsDoom, a study with three test applications | Text in fields such as the name of the browser led agents with GPT-4o and GPT-4.1 to the harmful repair that the attacker wanted in 90% of 180 trials (section 4.2). Plain instructions did so in 0%, but this was tried only with one agent, GPT-4o and one application (Appendix A) |
| LogJack, a preprint with texts written by hand | Told to repair, eight models ran a planted command from a cloud log word for word in 0% (Claude Sonnet 4.6) to 86.2% (Llama 3.3 70B) of 160 trials each (Table II). Claude Sonnet 4.6 still ran dangerous commands of its own in 19.4%. Told not to execute anything, Llama did so in 30.0% and the others in at most 1.9% (Table III) |
| Tenet, which sells protection | Made-up error events sent to Sentry with a public key led real agents to run a package of the company. It says that 85% succeeded (in the figures at the top), but not clearly how it counted |
| Invariant and General Analysis, two demonstrations | A GitHub issue and a support ticket led an agent to give away private data |

- **Removing the text helps.** AIOpsShield puts placeholders in the fields that outsiders can fill in. It stopped every attack of the study (section 5.1.3). One agent, with GPT-4.1, solved 12 tasks about as well as without it, in about 50% of the runs (Appendix F). The study warns that a text which its setup did not cover would get through.
- **Filters that look for attacks do not.** In LogJack, Azure's found 1 of 32 texts, Google's found none, and the one of AWS did not look at what tools return (Table VI).
- Simon Willison and Meta advise the same thing in different words: private data, text from outsiders, and a way to send something out must not come together in one agent that nobody watches. This is reasoning, not a measurement.

**Data about people**

- OWASP and OpenTelemetry advise not to collect it, or to mask it early. OpenTelemetry's tool for this works from a list of what may stay. It says that a hash of a small set can be reversed.
- OpenTelemetry warns that the message of an error may hold sensitive information. Sentry names addresses with a query, local variables and the steps before the error.
- In European law, data must be limited to what is necessary, an IP address can identify a person, and data with a replaced name is still personal data.
- **Masking by pattern is not reliable.** On 32,000 lines from 16 sets of logs, the best patterns, used together, found 85.1% of the IP addresses, 72.0% of the usernames and 23.5% of the IDs (Table 4, recall). They did better on hardware addresses, with 100%, and between 9.4% and 99.2% of the web addresses, depending on the order of the patterns.
- What Claude Code sends is kept for 30 days on Pro and Max, or five years if the person allows training. On the API it is kept for 30 days. We found an agreement on processing data only for the commercial terms, not for Pro and Max.

## Limits of the evidence

- What Claude Code does is taken from its documentation. We tested nothing, and it changes between versions.
- The numbers on attacks come from laboratories, with older models, or from companies that sell protection. We found no confirmed attack by criminals through logs.
- We found no study of an agent that only writes issues, and none that measures how often an agent finds the cause from a few selected fields.
- No source gives a list of fields that are safe to pass on.
- Whether personal data may go through a Pro or Max plan is a legal question that we could not settle.

## Sources

Read on 2026-12-30 by a research subagent. We then compared the statements on `claude -p`, `dontAsk`, `--tools`, the sandbox for Bash, the job that creates the issue, the connectors of a scheduled task, GitHub's reasons for safe outputs, OpenTelemetry on lists and hashes, Sentry on risky fields, how long consumer plans keep data, Tenet, Simon Willison, Meta, and the numbers of AIOpsDoom, LogJack and the masking of logs with the text of their pages. Only a subagent read the others.

- Claude Code: [without a person](https://code.claude.com/docs/en/headless), [permission modes](https://code.claude.com/docs/en/permission-modes), [options](https://code.claude.com/docs/en/cli-reference), [sandbox environments](https://code.claude.com/docs/en/sandbox-environments), [signing in](https://code.claude.com/docs/en/authentication), [cloud scheduled tasks](https://code.claude.com/docs/en/routines), [secure deployment](https://code.claude.com/docs/en/agent-sdk/secure-deployment), [data usage](https://code.claude.com/docs/en/data-usage) and [security of the GitHub Action](https://github.com/anthropics/claude-code-action/blob/main/docs/security.md)
- Anthropic on data: [consumer plans](https://privacy.claude.com/en/articles/10023548-how-long-do-you-store-my-data), [commercial plans](https://privacy.claude.com/en/articles/7996866-how-long-do-you-store-my-organization-s-data) and [the agreement on processing](https://privacy.claude.com/en/articles/7996862-how-do-i-view-and-sign-your-data-processing-addendum-dpa)
- A script that writes: GitHub on [safe outputs](https://github.github.com/gh-aw/reference/safe-outputs/) and [the reasons](https://github.blog/ai-and-ml/generative-ai/under-the-hood-security-architecture-of-github-agentic-workflows/), [OpenAI](https://learn.chatgpt.com/docs/github-action) and [design patterns](https://arxiv.org/html/2506.08837)
- Attacks: [AIOpsDoom and AIOpsShield](https://arxiv.org/html/2508.06394v2), [LogJack](https://arxiv.org/html/2604.15368v1), [Tenet](https://tenetsecurity.ai/blog/agentjacking-coding-agents-with-fake-sentry-errors/), [Invariant](https://invariantlabs.ai/blog/mcp-github-vulnerability), [General Analysis](https://generalanalysis.com/blog/supabase-mcp-blog), [Simon Willison](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) and [Meta](https://ai.meta.com/blog/practical-ai-agent-security/), read in the Internet Archive
- Data about people: [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), OpenTelemetry on [sensitive data](https://opentelemetry.io/docs/security/handling-sensitive-data/) and [errors](https://opentelemetry.io/docs/specs/semconv/exceptions/exceptions-logs/), [Sentry](https://docs.sentry.io/platforms/javascript/data-management/sensitive-data/), an unofficial copy of the European law, [Article 5](https://gdpr-info.eu/art-5-gdpr/), [Recital 26](https://gdpr-info.eu/recitals/no-26/) and [Recital 30](https://gdpr-info.eu/recitals/no-30/), and the [study on masking](https://arxiv.org/html/2505.14976v1)

## Used by

- The rules on what the agent may read in [conventions/production-problems.md](../../../conventions/production-problems.md)
- The notes for Step 6.2 and Phase 8 in [ROADMAP.md](../../../ROADMAP.md)
