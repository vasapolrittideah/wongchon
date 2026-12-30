# Error monitoring

An error monitoring tool collects the errors that people meet in a released product. This file compares Sentry and GlitchTip, mainly on whether an error can become a GitHub issue.

## What the sources say

| | Sentry | GlitchTip |
|---|---|---|
| Licence | FSL-1.1. Each version becomes Apache 2.0 after two years | MIT |
| Hosting | By the company, or on your own server with 16 GB of memory and 16 GB of swap | By the company, or on your own server with 512 MB of memory |
| Free hosted plan | One user and 5,000 errors, without connections to other tools | 1,000 events a month |
| Create a GitHub issue by hand | From the Team plan, $29 a month | Not found |
| Create a GitHub issue automatically | From the Business plan, $89 a month | Not found |

- Sentry's free hosted plan therefore cannot create GitHub issues.
- Sentry says to think of the version you run yourself as the Business plan without software limits. Its setup page for GitHub asks for permission to read and write issues. So this version should be able to create GitHub issues without the price of a plan, but we did not test it.
- GlitchTip sends alerts by email or webhook. A webhook with a script of our own might create issues.

## Limits of the evidence

- Nothing was installed or tested.
- Prices and plans were read on 2026-12-26 and can change.
- A request from 2022 to turn GlitchTip errors into GitHub issues was closed in 2024. We could not read why.
- We compared only these two tools.

## Sources

Read on 2026-12-26 by a research subagent.

- Sentry: [licence](https://github.com/getsentry/sentry/blob/master/LICENSE.md), [GitHub integration](https://docs.sentry.io/integrations/source-code-mgmt/github/), [prices](https://sentry.io/pricing/), [running it yourself](https://develop.sentry.dev/self-hosted/) and [connecting GitHub to your own server](https://develop.sentry.dev/integrations/github/)
- GlitchTip: [home page](https://glitchtip.com/), [integrations](https://glitchtip.com/documentation/integrations/), [error tracking](https://glitchtip.com/documentation/error-tracking/), [installation](https://glitchtip.com/documentation/install/), [licence](https://gitlab.com/glitchtip/glitchtip-backend/-/blob/master/LICENSE) and [the request for GitHub issues](https://gitlab.com/glitchtip/glitchtip-frontend/-/work_items/211)

## Used by

- The note for Phase 8 on the tools that watch production in [ROADMAP.md](../../../ROADMAP.md)
