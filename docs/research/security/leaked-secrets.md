# Leaked secrets

What GitHub does about secrets in a public repository, and what it advises after one was pushed. The tools that look for secrets are in [security/secret-scanners.md](secret-scanners.md).

## What the sources say

**After a leak**

- GitHub says to treat a committed secret as leaked, and to revoke or replace it first. After that, rewriting the history is usually not needed.
- After a rewrite, the data can remain in clones, in forks, in pull requests, and in pages that show a commit by its ID.
- A force push cannot change the commits that GitHub keeps for a pull request. Only GitHub Support can remove them, and it helps only when replacing the secret does not solve the problem.
- A rewrite also changes commit IDs, removes signatures and loses the changes shown in pull requests.
- GitHub advises checking the logs of the service for use by someone else.
- We found no advice in betterleaks' own documentation. Its command `revoke` works for 14 kinds of secrets.

**GitHub's own protection**

- Secret scanning is free for public repositories. Push protection stops a push that contains a known token of a service, but the person who pushes can bypass it. A bypass creates an alert, which is already closed if the reason was a test or a false positive.
- GitHub turns both on by itself in new public repositories of a personal account, since March 2024. It does not do this for older ones or for those of an organization.
- Secret scanning reads the whole Git history of every branch, and also the text and comments of issues, pull requests and discussions. Push protection reads pushes, uploads and commits made on the website or through the API.
- Push protection stops only the kinds that are easiest to recognise. It skips a push of more than 50 MB to a public repository, and may let through one that takes too long to scan.
- After someone edits an issue or a comment, everyone who can read the repository can still see the old text in the edit history, until its author or a person with write access deletes that revision.
- For some services, GitHub tells the service and shows no alert in the repository. The service decides whether to revoke the secret.
- It covers only some kinds of tokens. GitHub lists private keys and database addresses with a password only for organizations with a paid plan.

## What we observed

On 2026-12-26 GitHub's API showed both secret scanning and push protection as enabled in this repository, and the search for other patterns, such as private keys, as disabled. On 2026-12-27 it still showed the same.

## Limits of the evidence

- GitHub's pages disagree on push protection for a repository. One says that it needs GitHub Secret Protection, which is a paid product, and is off by default. The overview of security features and the post from March 2024 say that it is free and on by default in new public repositories of a personal account. The API of this repository matches the last two.
- We did not test push protection, because that would mean pushing a token.
- Some of GitHub's pages were read through a tool that sums them up. The advice on revoking and the limits of each plan were checked against the source of the documentation.

## Sources

Read on 2026-12-26 and 2026-12-27, first by research subagents. The agent that updated this file on 2026-12-27 checked what the sources say about GitHub's own protection against the source of its documentation.

- GitHub on leaks: [removing sensitive data](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) and [resolving alerts](https://docs.github.com/en/code-security/how-tos/manage-security-alerts/manage-secret-scanning-alerts/resolving-alerts)
- GitHub's protection: [secret scanning](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning), [push protection](https://docs.github.com/en/code-security/concepts/secret-security/push-protection), [its limits](https://docs.github.com/en/code-security/reference/secret-security/secret-scanning-scope), [reports to a service](https://docs.github.com/en/code-security/concepts/secret-security/secret-scanning-for-partners), [the overview of security features](https://docs.github.com/en/code-security/getting-started/github-security-features), [the post from March 2024](https://github.blog/changelog/2024-03-11-secret-scanning-and-push-protection-are-enabled-by-default-on-new-public-repositories/), [the edit history](https://docs.github.com/en/communities/moderating-comments-and-conversations/tracking-changes-in-a-comment), [the kinds of tokens](https://docs.github.com/en/code-security/reference/secret-security/supported-secret-scanning-patterns) and [other patterns](https://docs.github.com/en/code-security/how-tos/secure-your-secrets/detect-secret-leaks/enabling-secret-scanning-for-generic-patterns)
- [betterleaks: scanning](https://github.com/betterleaks/betterleaks/blob/v2.0.3/docs/scanning.md)

## Used by

- [conventions/secrets.md](../../../conventions/secrets.md)
- The security features in [conventions/repository-settings.md](../../../conventions/repository-settings.md#security-features)
