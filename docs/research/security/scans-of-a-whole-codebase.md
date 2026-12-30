# Scans of a whole codebase

Looking for vulnerabilities in all the code of a project, not only in one change: which tools do it and on which plans, how much they find and how much of that is false, what a scan costs, how often sources advise one, who can read the result on GitHub, and what happens to a finding. Known vulnerabilities in dependencies are in [security/known-vulnerabilities-in-dependencies.md](known-vulnerabilities-in-dependencies.md), and reviews of one change in [security/reviews-of-changes.md](reviews-of-changes.md).

## What the sources say

**Tools with fixed rules**

| | CodeQL | Semgrep Community Edition | Opengrep |
|---|---|---|---|
| Version | 2.27.7 | 1.190.0 | 2.2.0 |
| Private repository on GitHub's Free plan | No. Code scanning needs a paid plan of an organisation and an extra licence, and the licence of the command allows only open source code without one | Yes | Yes |
| Rules | Its own | Its maintained rules are only for internal use and may not be passed on | We found no set that is still maintained |
| Follows data between files | Yes | No | Only if a rule and an option ask for it |

- CodeQL reads C, C++, C#, Go, Java, Kotlin, JavaScript, TypeScript, Python, Ruby, Rust, Swift and GitHub Actions workflows, but not PHP.
- Semgrep sends usage data when its rules come from its registry. `--metrics off` stops that.

**Tools in which an agent reads the code**

- **Claude Security, the hosted service,** needs an Enterprise plan and is in beta.
- **The Claude Security plugin for Claude Code** works on every paid plan of Claude. Its product page calls it a beta, but its documentation does not.
  - It maps the code, looks for vulnerabilities, and lets other agents check every finding before the report. The effort can be `low`, `medium` or `high`.
  - It writes the report to a folder on the computer, `CLAUDE-SECURITY-<timestamp>/`, as Markdown, JSON Lines and SARIF. It does not change the code by itself.
  - It can also judge a list of findings that another scanner wrote as SARIF.
  - Its documentation says that a scan can cost many tokens, but gives no number. It also says that two scans of the same code can find different things, and advises regular scans.
  - It trusts the code that it scans. It is not meant for code from strangers.
  - Its job for GitHub Actions needs an API key and takes no subscription. For a public repository, its guide advises a scan on the computer instead, because the review, the job summary or the report can show a live vulnerability.
- **`/security-review` in Claude Code** reads only the difference between a branch and the default branch.
- **Anthropic's "Defending Code reference harness"** is open source, but no longer maintained.
- **OpenAI's Codex Security and Vercel's deepsec** are open source and need an account or key of their own. The FAQ of deepsec estimates $25 to $60 for 100 files with Claude Opus.

**How much they find**

| Study | Sample | Result |
|---|---|---|
| Project-scale study, version of September 2026 | 265 known flaws of eight kinds in C, C++ and Java | In Java, Claude Code with Claude Sonnet 4.6 found 81.94%, Codex 63.87%, CodeQL 14.19% and Semgrep 6.67% (section V-A). In C and C++, Claude Code and Codex found 59.55% on average, and 32.19% of their reports were right (section V-A) |
| The same study | 24 active projects or modules without a known answer | False among the sampled reports: in C and C++, Claude Code 74.07% and Codex 9.09%. In Java, Claude Code 81.82%, Codex 31.82%, CodeQL 77.00% and Semgrep 92.71% (section V-B) |
| 15 vulnerabilities in Python projects, chosen to be hard | The full codebase was present | Semgrep's community rules and Bandit together found 27% (section 5.3) |
| Hyenas, a tool with several agents | 294 vulnerabilities in 225 files of six projects | A step that checks each finding by reading raised the share of right ones from 14.2% to 22.9%, and lowered the share of vulnerabilities found from 69.6% to 60.7% (Table IV) |

- In the project-scale study, the tools with fixed rules found very few flaws in Java that no agent found (section V-A).
- In another study, an agent with Claude Sonnet 4 judged reports of scanners in a synthetic test. It called 314 of the real vulnerabilities false, which is 22.25% of the 1,411 that it finished (section 5.2). The authors warn against dropping findings automatically on its word (section 5.2).

**How much two scans differ**

- Contrast scanned the same 80,000 lines three times with the hosted Claude Security and Claude Mythos 5. It got 29, 15 and 21 findings, and 5 of the 42 different ones came up in all three. The scans cost $225 to $255 each (all under "Run One returned 29 findings"). Contrast sells a competing tool.
- Snyk ran each of its setups five times on small JavaScript projects. Of the 158 findings that matched those of its own tool, 134 came up all five times. Of the 161 others, 80 came up only once (section 3).

**How often to scan**

| Source | Advice | Reason that it gives |
|---|---|---|
| NIST's framework for secure development | Regularly or all the time, for every supported release. It calls every named frequency only an example | None |
| OpenSSF Best Practices Badge | On every commit, or at least daily, as a suggestion for tools with fixed rules | None |
| CodeQL on GitHub | On changes, and weekly | New kinds of flaws become known |
| Anthropic's playbook | Weekly for services that change often | The code changes, and newer models find more |
| Hosted Claude Security | No fixed schedule. It follows new commits and the risk | None |

- We found no study that compares frequencies, or a calendar with the amount of change.
- In 11 open source projects, a vulnerability stayed in the code for about four years on average before it was fixed, from about two in Chromium to about seven in OpenSSL (section 1 on page 2, and Table 3).

**What happens to a finding**

- NIST asks for a person who looks at what a tool reports.
- At Facebook, developers fixed almost nothing when a nightly run over the whole Android codebase gave them a list, but over 70% when the same analysis reported on their change (page 3). At Google, a nightly run over the whole codebase filled a dashboard that few used, because it was outside their usual work and mixed old and new problems (page 4).
- GitHub remembers a dismissed alert of code scanning. A closed draft advisory stays and can be listed, but nothing compares it with a new finding by itself.

**Who can read the result on GitHub**

- Everyone who is signed in to GitHub can read the logs and download the artifacts of a workflow in a public repository. We found no setting that hides them.
- Only people with write access can list the alerts of code scanning. Everyone who can read the repository sees them on the lines of a pull request.
- The token of a workflow has no permission for draft advisories, according to the list of permissions.

**Starting a scan on a schedule**

| Way | On an individual plan | Where the result is | The computer must be on |
|---|---|---|---|
| Scheduled task in Claude Code's desktop app | Yes | On the computer | Yes |
| Scheduled task in the cloud | Yes, as a preview | In the person's account | No |
| GitHub Actions | With a subscription only through `claude-code-action` | In the workflow, so public in a public repository | No |

- GitHub turns off a schedule in a public repository after 60 days without activity, and can start a run late or drop it.
- A task on the computer runs only while the app is open and the computer is awake. If it missed runs in the last seven days, the app makes up for the newest one. A task stops at a question about a permission until someone answers.

## What we observed

On 2026-12-30, version 0.13.1 of the Claude Security plugin scanned a made-up web application in Python with the effort `medium` and Claude Opus 5.6. The application had 11 files and 256 lines. We had planted six flaws in it: a SQL injection across two files, a missing check of the owner, a reset code that can be predicted, a path that leaves its folder, and text from outside in a shell command, once in the code and once in a GitHub Actions workflow. Three more places looked unsafe but were safe. We wrote down the expected answers before the scan.

- **Found:** all six, as the six most serious of 20 findings.
- **Safe places:** it reported none of them for the reason that makes them look unsafe. It reported one of them for another reason, a missing limit on the size of pictures.
- **The other 14 findings** were mostly missing limits and weak settings of sessions and password resets. We read them and found none that is clearly wrong. We tested only one, on slow parsing of a long list of addresses. It was right that the time grows faster than the length.
- **Cost:** 14 minutes and $12.69 at API prices, for about 9.2 million tokens, of which 7.9 million were read from the cache. The 5-hour limit of the subscription rose by about 10 percentage points and the weekly one by about one. Other work on the same account is part of that, and how much this would be on another plan is not known.
- **A scan that never ran looked like a success.** With Dynamic workflows off, the command `claude -p` ended with `success` and exit code 0, and only its text said that nothing was scanned. That cost $1.43. A real scan leaves a folder with a report and a `CLAUDE-SECURITY-REVISION-<commit>.json` that says `verified`.
- **Without a person:** the scan ran from start to end with `claude -p` in auto mode on a Mac, without a refused call. `--settings '{"enableWorkflows":true}'` turned the workflows on for that command only.
- **The hooks of the plugin** that we read can refuse a command of its agents, but approve none.

## Limits of the evidence

- Our trial was one scan of a very small project. The flaws were planted by a Claude model, are of well-known kinds and are easier to find than most real ones, so finding all six says little about a real project.
- We found no independent measurement of the Claude Security plugin, and none of a whole codebase with Claude Opus 5.5 or 5.6.
- The studies used other models, other instructions, and mostly C, C++ and Java. The models may have seen the known flaws in training.
- In the project-scale study, Codex labelled most reports as real or false, and Codex was also one of the tools tested. People checked a sample of 621 labels and agreed with 94.36%.
- Contrast, Snyk and Semgrep sell tools that compete with others here.
- The numbers from Facebook and Google come from large companies and tools with fixed rules. They count what was fixed, not how much was found.
- The files that Hyenas scanned were known to hold a vulnerability.
- The test in which an agent dropped real vulnerabilities was synthetic, and its model was older.
- We have not run the plugin in a scheduled task.

## Sources

Found on 2026-12-30 by research subagents. We compared the studies, the tests by companies, and the pages on Claude Security, schedules in the desktop app and who can read what on GitHub with the original text ourselves. Only subagents read the pages on Semgrep, Opengrep, Codex Security, deepsec and CodeQL's frequency.

- Tools with fixed rules: [who can use code scanning](https://github.com/github/docs/blob/main/data/reusables/gated-features/code-scanning.md), [CodeQL's licence](https://github.com/github/codeql-cli-binaries/blob/main/LICENSE.md) and [languages](https://github.com/github/docs/blob/main/data/reusables/code-scanning/codeql-languages-bullets.md), [Semgrep](https://github.com/semgrep/semgrep), [the licence of its rules](https://semgrep.dev/legal/rules-license) and [its usage data](https://docs.semgrep.dev/metrics), [Opengrep](https://github.com/opengrep/opengrep) and [its archived rules](https://github.com/opengrep/opengrep-rules)
- Claude Security: [the hosted service](https://support.claude.com/en/articles/14661296-use-claude-security), [the product page](https://claude.com/product/claude-security), [the plugin](https://code.claude.com/docs/en/claude-security), [its guide for GitHub Actions](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/claude-security/CI.md) and [what it trusts](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/claude-security/SECURITY.md)
- Other agents: [Claude Code's commands](https://code.claude.com/docs/en/commands), [the reference harness](https://github.com/anthropics/defending-code-reference-harness), [Codex Security](https://github.com/openai/codex-security), [deepsec](https://github.com/vercel-labs/deepsec/blob/main/docs/faq.md)
- Studies: [project scale](https://arxiv.org/html/2601.19239v2), [15 vulnerabilities in Python](https://arxiv.org/html/2604.21917v1), [Hyenas](https://arxiv.org/html/2612.04546v1), [agents that judge the reports of scanners](https://arxiv.org/html/2601.22952v1), [how long vulnerabilities live](https://www.usenix.org/system/files/sec22-alexopoulos.pdf), [Facebook](https://discovery.ucl.ac.uk/10084236/1/O%27Hearn%20AAM%20scaling-static-analysis-at-facebook.pdf), [Google](https://6826.csail.mit.edu/2020/papers/google-analysis-cacm.pdf)
- Tests by companies: [Contrast](https://www.contrastsecurity.com/security-influencers/mythos-5-the-determinism-problem), [Snyk](https://arxiv.org/html/2606.15762v1)
- Frequency: [NIST](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf), [Best Practices Badge](https://www.bestpractices.dev/en/criteria/0), [CodeQL](https://docs.github.com/en/code-security/reference/code-scanning/workflow-configuration-options), [Anthropic's playbook](https://claude.com/blog/the-ai-native-sdlc-playbook)
- GitHub: [logs](https://docs.github.com/en/actions/how-tos/monitor-workflows/use-workflow-run-logs), [artifacts](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/download-workflow-artifacts), [alerts](https://docs.github.com/en/code-security/how-tos/manage-security-alerts/manage-code-scanning-alerts/assess-alerts), [permissions of a workflow](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax), [when a schedule is turned off](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/disable-and-enable-workflows)
- Schedules in Claude Code: [in the desktop app](https://code.claude.com/docs/en/desktop-scheduled-tasks), [in the cloud](https://code.claude.com/docs/en/routines), [`claude-code-action`](https://code.claude.com/docs/en/github-actions)

## Used by

- [conventions/security-scans.md](../../../conventions/security-scans.md)
- [docs/decisions/0001-adapt-the-two-ai-native-sdlc-articles.md](../../decisions/0001-adapt-the-two-ai-native-sdlc-articles.md)
