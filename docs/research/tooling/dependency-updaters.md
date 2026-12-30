# Dependency updaters

This covers tools that open a pull request when a newer version of a tool or GitHub Action is available: how Renovate can run, what it can update here, its pull request titles, descriptions and author, its timing, whether Dependabot supports mise, and how Dependabot alerts work together with Renovate.

## What the sources say

**Ways to run Renovate**

| | Hosted app from Mend | Our own GitHub Actions | By hand |
|---|---|---|---|
| Cost | Free for public and private repositories | Free in public repositories. Private ones use paid minutes after a free amount | Free |
| Access | Mend can read and write code, workflows, pull requests, issues, checks and commit statuses | A personal token or our own GitHub App | A personal token |
| Who sees the code | Mend, which says that it deletes its copy after each run. It keeps a list of dependencies and details of pull requests | Only GitHub | Only the person's computer and GitHub |

- The workflow's own `GITHUB_TOKEN` is not enough. It has no permission to change workflow files, and a person must approve each check run on a pull request that it opens.
- If an organization installs the hosted app for all its repositories, Renovate opens no pull requests until that is changed. The page does not say whether this applies to a personal account.

**What Renovate updates**

- It updates `mise.toml` and `mise.lock` together, by running `mise lock` itself. Support for the lock file arrived in version 43.186.0, in May 2026.
- It uses the newest mise unless its settings name a version. It does not update `min_version`.
- It finds new versions of Biome only with a pattern of our own, because Biome's Git tags look like `@biomejs/biome@2.6.11`.
- For actions, it changes the commit ID and the version in the comment together. It also finds the `version` input of `jdx/mise-action` and runner images such as `ubuntu-26.04`.
- `min_version` can be updated with a pattern of our own. If it changes in the same pull request as a tool, Renovate also runs `mise lock` for mise itself. In one project, that failed with an error.
- mise had 20 releases from 1 to 26 December 2026.
- Its support for GitHub's lock file for actions is experimental. When it writes that file, it replaces commit IDs in the workflow with tags.

**Titles**

- The default title has the scope `deps`, the word "dependency" and a `v` before the version. Settings can change all three.
- Titles for security updates end with `[security]`. When Renovate closes a pull request itself, it adds a dash and `autoclosed`.
- Without a settings file on `main`, Renovate first opens a pull request called `Configure Renovate`, with a capital letter. A settings file that is already there prevents it.

**Descriptions and author**

- The hosted app opens pull requests as `renovate[bot]`, an account of the type `Bot`. We saw this on a public pull request in another project.
- We conclude that nobody else can use that name: a user name can hold only letters, digits and hyphens, and the name of a GitHub App is unique. No page says so directly.
- When it runs, it replaces a description that differs from its own text. It can leave an edit for a while, because it skips the comparison if nothing else changed and its own last update is more than a day old.
- `prHeader`, `prFooter` and `prBodyTemplate` add text or change the sections.

**Timing and number**

- The hosted app runs once a day on a repository until one of its pull requests has been merged there, then every four hours. We did not find at what hour the daily run happens.
- `schedule:weekly` means Monday before 04:00, which a daily run can miss every week. By default, ten pull requests can be open at once.
- `minimumReleaseAge` makes Renovate wait until a version has been out for some time. It is off by default. We found no general advice on the number of days. Security updates do not wait.
- If a ruleset requires the latest `main`, Renovate rebases its open branches after each merge.
- Security updates need Dependabot alerts and the dependency graph to be turned on. They ignore the schedule and the limits, and take the lowest version with the fix. If the alerts are off, Renovate does not warn about it.
- `config:recommended` opens an issue that lists all updates, called the dependency dashboard. It can be turned off.

**Dependabot**

- mise is not on its list of supported tools. An issue and a pull request to add it are open, and in November 2026 the maintainers could not say when they would continue.

**Dependabot alerts**

- There are three separate features. Alerts only warn. Security updates open a pull request for an alert, also without a `dependabot.yml`. Version updates keep everything current.
- Turning alerts on through the API also turns on the dependency graph, which is the list of dependencies that GitHub reads from files. The description of the call does not mention security updates, which have a call of their own.
- GitHub creates no alerts for an action pinned to a commit ID, only for one named by a version. mise is not on the list of files that the dependency graph reads. npm, pip, Go, Cargo and others are.
- Since 8 December 2026, GitHub turns alerts off in most repositories that have had no activity for a year. A push to any branch or tag turns them on again.
- The hosted Renovate app has permission to read the alerts.
- Renovate's page on security updates does not mention Dependabot's own. In one project that had both, an issue from December 2026 names two updates for which each tool opened a pull request, and proposes turning Dependabot's off.

## What we observed

Tested on 2026-12-27 with Renovate 45.54.6 and Node.js 24.24.0, on one Mac with Apple silicon.

- **Settings:** `renovate-config-validator --strict` accepts [renovate.json](../../../renovate.json).
- **What it finds:** `renovate --platform=local`, a dry run on the files of a folder, found every tool in `mise.toml`, both actions, the runner image and the `version` input for mise. It looks up new versions on GitHub only with a token.
- **What it would open here:** one pull request, `chore: update tools and actions`, for arbitre, Biome, tombi and `jdx/mise-action`. It would wait, because every new version was less than seven days old.
- **Titles:** the dry run does not print them, so we added one line to our copy of Renovate that saved them. On a copy of this repository with older versions, it planned that same title for small updates, and one pull request for each major version, such as `chore: update lefthook to 2.3.3` and `chore: update actions/checkout to v7.0.1`. These titles pass our check.
- **Waiting:** on that copy, it chose Biome 2.6.11, not 2.6.12, which was four days old.
- **Tags:** without the patterns in our settings, it missed Biome without a warning, and wrote arbitre and betterleaks with a `v`, such as `v3.1.0`, which `mise.toml` does not use.
- **Limits of the dry run:** it never runs `mise lock` or creates a branch.

On the same day we turned on Dependabot alerts in this repository through the API, with Dependabot security updates off. Three seconds later, and again after we had sent the call that turns them off, the API still showed security updates as off. There were no alerts.

## Limits of the evidence

- The hosted app was not run. We do not know how it handles version 5 of the format of `mise.lock`, or whether `mise lock` works for arbitre there. mise's list of what works in its safe mode does not name packslip, which arbitre uses.
- No pull request from Renovate has been opened here yet. The dry run does not show how it updates `mise.lock`.
- That `GITHUB_TOKEN` cannot change workflow files is our reading of two pages, not a direct statement.
- We have not seen Renovate open a security update, and found no advice from Renovate on using it together with Dependabot security updates.
- Many of these facts come from the `main` branch of Renovate's source code, and the hosted app can run an older version.

## Sources

Read on 2026-12-27 by research subagents, and the pages on descriptions and the author on 2026-12-30. The agent that added the part on Dependabot alerts checked it against the source of GitHub's and Renovate's documentation, except for the permission of the app and what Renovate does when the alerts are off.

- Running Renovate: [hosted app](https://docs.renovatebot.com/mend-hosted/overview/), [permissions](https://docs.renovatebot.com/security-and-permissions/), [how often the app runs](https://docs.renovatebot.com/mend-hosted/job-scheduling/), [settings of the app](https://docs.renovatebot.com/mend-hosted/hosted-apps-config/), [GitHub tokens](https://docs.renovatebot.com/modules/platform/github/), [the action](https://github.com/renovatebot/github-action/blob/main/README.md), [by hand](https://docs.renovatebot.com/getting-started/running/) and [the local dry run](https://docs.renovatebot.com/modules/platform/local/)
- GitHub: [`GITHUB_TOKEN`](https://docs.github.com/en/actions/concepts/security/github_token), [its permissions](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax), [cost](https://docs.github.com/en/billing/concepts/product-billing/github-actions) and [lock files for actions](https://github.blog/changelog/2026-10-28-github-actions-workflow-lockfiles-are-generally-available/)
- Renovate and mise: [mise manager](https://docs.renovatebot.com/modules/manager/mise/), [its limits](https://github.com/renovatebot/renovate/blob/main/lib/modules/manager/mise/readme.md), [its code for the lock file](https://github.com/renovatebot/renovate/blob/main/lib/modules/manager/mise/artifacts.ts), [version 43.186.0](https://github.com/renovatebot/renovate/releases/tag/43.186.0), [how updates are collected](https://github.com/renovatebot/renovate/blob/main/lib/workers/repository/update/branch/get-updated.ts) and [the project where `mise lock` failed](https://github.com/jrv97/tag-kit-for-steam/pull/306)
- mise: [`mise lock`](https://mise.jdx.dev/dev-tools/mise-lock.html), [safe mode](https://mise.jdx.dev/security.html) and [releases](https://github.com/jdx/mise/releases)
- Renovate and actions: [GitHub Actions manager](https://docs.renovatebot.com/modules/manager/github-actions/)
- Titles: [settings](https://docs.renovatebot.com/configuration-options/), [code for titles](https://github.com/renovatebot/renovate/blob/main/lib/workers/repository/updates/generate.ts), [closing a pull request](https://github.com/renovatebot/renovate/blob/main/lib/workers/repository/finalize/prune.ts) and [the first pull request](https://docs.renovatebot.com/getting-started/installing-onboarding/)
- Descriptions and author: [when it updates one](https://github.com/renovatebot/renovate/blob/main/lib/workers/repository/update/pr/index.ts), [how it compares](https://github.com/renovatebot/renovate/blob/main/lib/modules/platform/pr-body.ts), [when it skips that](https://github.com/renovatebot/renovate/blob/main/lib/workers/repository/update/pr/pr-fingerprint.ts), [its settings](https://github.com/renovatebot/renovate/blob/main/lib/config/options/index.ts), [the pull request we saw](https://github.com/jdx/fnox/pull/1484), [user names](https://docs.github.com/en/admin/managing-iam/iam-configuration-reference/username-considerations-for-external-authentication) and [names of apps](https://docs.github.com/en/apps/creating-github-apps/registering-a-github-app/registering-a-github-app)
- Timing: [schedules](https://docs.renovatebot.com/presets-schedule/), [minimum release age](https://docs.renovatebot.com/key-concepts/minimum-release-age/), [dashboard](https://docs.renovatebot.com/key-concepts/dashboard/) and [detecting a ruleset](https://github.com/renovatebot/renovate/blob/main/lib/modules/platform/github/index.ts)
- Dependabot: [supported tools](https://docs.github.com/en/code-security/reference/supply-chain-security/supported-ecosystems-and-repositories), [issue 12320](https://github.com/dependabot/dependabot-core/issues/12320) and [pull request 14500](https://github.com/dependabot/dependabot-core/pull/14500)
- Dependabot alerts: [about alerts](https://docs.github.com/en/code-security/concepts/supply-chain-security/dependabot-alerts), [security updates](https://docs.github.com/en/code-security/concepts/supply-chain-security/dependabot-security-updates), [turning them off in inactive repositories](https://github.blog/changelog/2026-11-10-dependabot-alerts-will-pause-on-inactive-repositories/), [files that the dependency graph reads](https://docs.github.com/en/code-security/reference/supply-chain-security/dependency-graph-supported-package-ecosystems) and [the API description](https://github.com/github/rest-api-description/blob/main/descriptions/api.github.com/api.github.com.json)
- Renovate and alerts: [`vulnerabilityAlerts`](https://docs.renovatebot.com/configuration-options/#vulnerabilityalerts), [its code for reading alerts](https://github.com/renovatebot/renovate/blob/main/lib/modules/platform/github/index.ts) and [the project with both tools](https://github.com/konflux-ci/build-definitions/issues/3945)

## Used by

- [renovate.json](../../../renovate.json) and [COMMANDS.md](../../../COMMANDS.md#updates-from-renovate)
- [scripts/check_description.py](../../../scripts/check_description.py), which skips the descriptions of Renovate
- The limits for bots in [branches.md](../../../conventions/branches.md)
- The security features in [conventions/repository-settings.md](../../../conventions/repository-settings.md#security-features)
