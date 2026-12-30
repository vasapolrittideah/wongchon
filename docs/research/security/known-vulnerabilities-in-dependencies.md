# Known vulnerabilities in dependencies

Published vulnerabilities in code that a project uses but did not write, such as packages, actions, tools and container images: what GitHub's Dependabot alerts and Renovate miss, and what zizmor, OSV-Scanner, Trivy and Grype find. How updates are made is in [tooling/dependency-updaters.md](../tooling/dependency-updaters.md).

## What the sources say

**What Dependabot alerts and Renovate miss**

- Dependabot alerts cover an action only if the workflow names it by version, not by commit ID.
- GitHub's table of supported ecosystems has no row for Docker, mise, uv or Bun. Without a lock file, indirect dependencies get no alerts.
- Renovate acts on GitHub's alerts, so it raises nothing for an action that is pinned to a commit ID. Its own lookup in the OSV database is off by default and experimental, and does not cover actions or tools that come from GitHub.
- A fix for such an action or tool still arrives as an ordinary update, after the usual waiting time, and without a sign that it is about security.

**What scanners cover**

| | zizmor 1.33.1 | OSV-Scanner 2.8.1 | Trivy 0.77.0 | Grype 0.124.0 |
|---|---|---|---|---|
| Action pinned to a commit ID | Yes, with a network and a GitHub token | Not by default | Not named in its documentation | Yes, by the version in the comment |
| Tools in `mise.toml` | No | Not by default | Not named in its documentation | No |
| Container images | No | Yes | Yes | Yes |
| Lock files | No | Yes | Yes | Yes |

- `zizmor --offline` leaves out four checks, one of which looks for known vulnerabilities in actions.
- In March 2026, attackers published harmful versions of Trivy and moved almost all version tags of its GitHub Action to code that stole passwords and keys. Images named by their digest were not affected, and neither were most actions pinned to a commit ID.

**How often actions have a known vulnerability**

- GitHub's database had 66 reviewed advisories for actions on 2026-12-30: 17 from 2025 and 28 from 2026. Seven of those from 2026 are about one project.

## What we observed

On 2026-12-30, a research subagent ran zizmor 1.33.1:

- With a network, it reported three vulnerable actions that were pinned to a commit ID, one of them without a version in a comment. With `--offline`, it reported none of them.
- On this repository with a network, it found nothing and took 1.7 seconds.

## Limits of the evidence

- Only zizmor was run. The rows of the other scanners come from their documentation and source code.
- That the documentation of Trivy does not name something does not prove that it cannot do it.
- zizmor finds the version of a commit through its tag, so it says nothing about a commit without one.

## Sources

Found and read on 2026-12-30 by a research subagent. We have not yet compared them with the original text ourselves.

- GitHub: [Dependabot alerts](https://docs.github.com/en/code-security/concepts/supply-chain-security/dependabot-alerts), [supported ecosystems](https://docs.github.com/en/code-security/reference/supply-chain-security/dependency-graph-supported-package-ecosystems), [data of the dependency graph](https://docs.github.com/en/code-security/concepts/supply-chain-security/dependency-graph-data), [the database of advisories](https://docs.github.com/en/rest/security-advisories/global-advisories)
- Renovate: [options](https://docs.renovatebot.com/configuration-options/), [GitHub Actions](https://docs.renovatebot.com/modules/manager/github-actions/), [waiting time](https://docs.renovatebot.com/key-concepts/minimum-release-age/)
- zizmor: [checks](https://github.com/zizmorcore/zizmor/blob/v1.33.1/docs/audits.md) and [how to run it](https://github.com/zizmorcore/zizmor/blob/v1.33.1/docs/usage.md)
- OSV-Scanner: [formats](https://google.github.io/osv-scanner/supported-languages-and-lockfiles/) and [what is on by default](https://github.com/google/osv-scanner/blob/v2.8.1/internal/scalibrplugin/presets.go)
- Trivy: [languages](https://github.com/aquasecurity/trivy/blob/v0.77.0/docs/guide/coverage/language/index.md), [other files](https://github.com/aquasecurity/trivy/blob/v0.77.0/docs/guide/coverage/others/index.md) and [the attack in March 2026](https://github.com/aquasecurity/trivy/security/advisories/GHSA-69fq-xp46-6x23)
- Grype: [ecosystems](https://oss.anchore.com/docs/guides/vulnerability/ecosystems/) and [the request for mise](https://github.com/anchore/syft/issues/5587)

## Used by

- The note for Step 4.4 on security scans in [ROADMAP.md](../../../ROADMAP.md)
