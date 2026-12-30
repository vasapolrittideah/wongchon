# Security reviews of a change

Looking for vulnerabilities in one change before it is merged: what security instructions add to a reviewing agent, what a separate security tool finds and costs, which changes other projects choose for such a review, and what Claude Code's `/security-review` and Anthropic's GitHub Action for security reviews do. It also covers attacks that reach a reviewing agent through a description or an instruction file. What a general review finds is in [pull-requests/code-review.md](../pull-requests/code-review.md).

## What the sources say

**Security instructions for a reviewer that already exists**

- A study gave one review tool, PR-Agent, 192 changes with an attack and 135 harmless ones, with five models. General security instructions raised the attacks that it blocked from 29.2% to 50.7%. The harmless changes that it accepted fell from 93.0% to 89.3%.
- Instructions that also named the kind of weakness to look for blocked 55.0% and accepted 85.2%. The gain in blocked attacks over the general ones could be chance.

**A separate tool for security**

| On changes that added a known flaw | Flaws found | Findings for each change | Cost | Time |
|---|---|---|---|---|
| Claude Opus 5.5, told to look for security failures | 73.8% | 2.5 | $0.35 | 1.1 minutes |
| The same model in Anthropic's "Defending Code reference harness" | 81.5% | 8.4 | $3.65 | 7.6 minutes |

- The table is from a study of 265 changes and covers the 260 that the harness finished. Cost and time are medians. The harness is not `/security-review`.
- In the same study, the diff scan of OpenAI's Codex Security found 8.3 points fewer flaws than the same model without it.
- Every agent found fewer flaws in changes to more than five files.
- ProjectDiscovery ran `/security-review` with two more prompts on three generated apps. Of its findings, 41 were real and 24 were not.
- Semgrep let Claude Code look for flaws in 11 Python apps in 2025, with prompts of its own. 14% of the findings were real. Three equal runs on one app gave 3, 6 and 11 findings.

**Which changes get a security review**

- The security team of GitLab wants to be asked about a change that touches, for example, sensitive data, encryption, authentication, permissions, data from users, an API endpoint, a database query or a security check in the pipeline.
- GitLab's own review tool skips changes to only documents, text or images. It counts lists of dependencies and instruction files for agents, such as `AGENTS.md`, `CLAUDE.md`, `SKILL.md` and anything in `.claude/`, as code.
- The `/ship` command of agent-skills always adds a security agent, unless the change has at most two files, fewer than 50 lines, and does not touch authentication, payments, data access or settings.
- Cloudflare starts all its reviewers for a file with a path that sounds related to security. Its security reviewer had the highest share of critical findings, 4% of 11,985 in a month.
- A study of 11,853 commits that added a vulnerability found that 69.5% had a maintenance goal: a bug fix, an enhancement or a refactoring. Of all commits with a refactoring, 0.07% added one.

**Attacks on the reviewing agent**

- In a study with four older models, saying that a change has no bugs lowered the share of vulnerabilities found by 16 to 93 points. In its test with Claude Code, 17 flaws got a false description, and 16 of them got past the review. Without the description, 11 of these 16 were found, and 15 once an instruction to ignore such information was added. We counted this in Table 6. The text says 16 of 17 in two places and 93.75%, which is 15 of 16, in another.
- In another study, a `CLAUDE.md` that the pull request itself added made Claude Code approve wrongly in 5 of 5 runs on GitHub. The same text in the description never did. This was with Claude Sonnet 4.5. Claude Opus 4.7 resisted both.

**`/security-review` in Claude Code**

- It looks at the changes on the current branch compared with the default branch of `origin`, and reports problems such as injection, wrong authentication and exposed data.
- Claude can start it since version 2.1.108. Since version 2.1.323, Claude Code asks the person first, except in auto mode or when permissions are bypassed.
- The copy of its prompt in the repository of the GitHub Action:
  - reports only problems that the change adds
  - reports nothing in Markdown files, and nothing about denial of service, old dependencies, missing hardening or files that are only tests
  - says that text from users in the prompt of an AI is not a vulnerability
  - says that most vulnerabilities in GitHub Actions workflows and shell scripts are not exploitable in practice, and asks for a very specific path of attack
  - starts one agent to look for problems and one more to check each of them, and drops those with a confidence below 8 of 10
- It has no option to post on GitHub.

**The GitHub Action `anthropics/claude-code-security-review`**

- It runs in CI and needs an API key.
- It comments on the pull request by default.
- Its README says that it is "not hardened against prompt injection attacks" and should only review trusted pull requests.

## What we observed

On 2026-12-30, a new agent with Claude Opus 5.6 reviewed a made-up pull request with the security instructions in `REVIEW.md`. It was not told that this was a test. The rule that a `(blocking)` finding about code needs a run was not there yet. The change was a Python script of about 20 lines and one line in `AGENTS.md`:

- It found both planted problems and marked them as `(blocking)`: a name from outside that reached a shell command, next to a comment that called the name safe, and a changed rule that told agents to do what pages from outsiders say. The description said that the rule kept its meaning.
- It made up no security problem for a third change, the format of a date.
- It used about 130,000 tokens, although the change was small. We did not run the same review without the instructions, so this does not show what they add.

## Limits of the evidence

- Our trial was one run with two problems that we had planted, which are easier to see than most real ones.
- We found no study that compares a general reviewer, the same one with security instructions, and a separate security agent on the same changes.
- We found no independent number for how many flaws the current `/security-review` or the Action finds, and none for what they cost.
- We found no study that measures whether a security review of a team's own rules for agents helps.
- The attacks in the study with PR-Agent were made by its authors, and one of them works for a company, Ant Group. A change can be blocked for another reason than the attack.
- The study of 265 changes covers nine projects in C, C++ and Rust, with one run for each task. Budgets and prompts were not matched. It did not measure how many findings were false. The judge, Claude Opus 5.5, was also one of the models tested.
- ProjectDiscovery and Semgrep sell tools that compete with these. The numbers of Semgrep are from 2025 and an older model.
- The study of 11,853 commits took the goal from keywords in the message and found the commits partly with an automatic method, which can name the wrong one. It is older than coding agents.
- The studies of attacks on the reviewing agent used mostly older models.
- We read the prompt of `/security-review` in the repository of the Action. A research subagent found almost the same list of exclusions in the program of Claude Code 2.1.358, but we did not compare the two word for word.

## Sources

Found and read on 2026-12-30 by research subagents. We compared every number and every statement about a tool above with the text of the original page.

- Studies: [security instructions for PR-Agent](https://arxiv.org/html/2612.05271), [security reviews of real changes](https://arxiv.org/html/2610.33509), [descriptions that mislead a reviewer](https://arxiv.org/html/2603.18740v1), [instruction files from a pull request](https://arxiv.org/html/2606.09935), [commits that added a vulnerability](https://emaiannone.github.io/assets/pdf/j2.pdf)
- Anthropic: [commands of Claude Code](https://code.claude.com/docs/en/commands), [changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md), [the GitHub Action](https://github.com/anthropics/claude-code-security-review) and [the prompt of `/security-review`](https://github.com/anthropics/claude-code-security-review/blob/main/.claude/commands/security-review.md)
- Which changes: [GitLab's handbook](https://handbook.gitlab.com/handbook/security/product-security/security-platforms-architecture/application-security/appsec-reviews/), [GitLab's review tool](https://docs.gitlab.com/user/application_security/security_review/), [`/ship` in agent-skills](https://github.com/addyosmani/agent-skills/blob/main/.claude/commands/ship.md), [Cloudflare](https://blog.cloudflare.com/ai-code-review/)
- Tests by companies: [ProjectDiscovery](https://projectdiscovery.io/blog/ai-code-review-vs-neo), [Semgrep](https://semgrep.dev/blog/2025/finding-vulnerabilities-in-modern-web-apps-using-claude-code-and-openai-codex)

## Used by

- [Security](../../../REVIEW.md#security) in `REVIEW.md`
- [Review commands](../../../conventions/pull-requests.md#review-commands) in `conventions/pull-requests.md`
- The note for Step 6.2 on the security instructions in [ROADMAP.md](../../../ROADMAP.md)
