# Leaked secrets

What GitHub does about secrets in a public repository, and what it advises after one was pushed. The tools that look for secrets are in [secret-scanners.md](secret-scanners.md).

## What the sources say

**After a leak**

- GitHub says to treat a committed secret as leaked, and to revoke or replace it first. After that, rewriting the history is usually not needed.
- After a rewrite, the data can remain in clones, in forks, in pull requests, and in pages that show a commit by its ID.
- A force push cannot change the commits that GitHub keeps for a pull request. Only GitHub Support can remove them, and it helps only when replacing the secret does not solve the problem.
- A rewrite also changes commit IDs, removes signatures and loses the changes shown in pull requests.
- GitHub advises checking the logs of the service for use by someone else.
- We found no advice in betterleaks' own documentation. Its command `revoke` works for 14 kinds of secrets.

**GitHub's own protection**

- Secret scanning is free for public repositories. Push protection stops a push that contains a known token of a service, but the person who pushes can bypass it.
- It covers only some kinds of tokens. GitHub lists private keys and database addresses with a password only for organizations with a paid plan.

## What we observed

On 2026-12-26 GitHub's API showed both secret scanning and push protection as enabled in this repository, and the search for other patterns, such as private keys, as disabled.

## Limits of the evidence

- GitHub's documentation says that push protection for a repository needs a paid plan, which does not match what the API showed. We could not explain the difference.
- We did not test push protection, because that would mean pushing a token.
- Some of GitHub's pages were read through a tool that sums them up. The advice on revoking and the limits of each plan were checked against the source of the documentation.

## Sources

Read on 2026-12-26 by a research subagent.

- GitHub on leaks: [removing sensitive data](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) and [resolving alerts](https://docs.github.com/en/code-security/how-tos/manage-security-alerts/manage-secret-scanning-alerts/resolving-alerts)
- GitHub's protection: [secret scanning](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning), [push protection](https://docs.github.com/en/code-security/concepts/secret-security/push-protection), [the kinds of tokens](https://docs.github.com/en/code-security/reference/secret-security/supported-secret-scanning-patterns) and [other patterns](https://docs.github.com/en/code-security/how-tos/secure-your-secrets/detect-secret-leaks/enabling-secret-scanning-for-generic-patterns)
- [betterleaks: scanning](https://github.com/betterleaks/betterleaks/blob/v2.0.3/docs/scanning.md)

## Used by

- [conventions/secrets.md](../../conventions/secrets.md)
