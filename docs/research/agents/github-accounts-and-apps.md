# GitHub accounts and apps for agents

Which GitHub identity an AI agent can use: the person's own account, a separate account or a GitHub App. It compares setup, cost, credentials, GitHub's terms, the name and logo on posts, who can approve, and use in Claude Code cloud sessions.

## What the sources say

**The options side by side**

| | The person's own account | A separate account | An app that each person registers |
|---|---|---|---|
| Author of the agent's pull requests | The person | The account | The app |
| The person can approve on GitHub | No | Yes, by GitHub's general rule. We found no page about this case | Yes |
| Name and logo on posts | The person's. From a cloud session, GitHub can add "with Claude" and the app's badge, see [agents/claude-code-cloud-sessions.md](claude-code-cloud-sessions.md) | The account's own | `name[bot]` with the app's logo |
| Setup | None | A second email, two-factor authentication, and an invitation for each repository | Registering and installing the app, keeping a private key, and a script that makes a new token every hour |
| Cost in a personal repository | None | None | None |
| Cost in an organization on a paid plan | No extra | A seat, unless it works only in public repositories as an outside collaborator | None |
| Limits on what the agent can reach | None beyond the person's own | The repositories it was invited to. In a personal repository, always with write access | Chosen repositories and chosen permissions |
| On a person's computer | Works | Works with `gh` | Needs the script |
| In a cloud session | Works | Probably works. Nobody describes it, and we did not test it | No documented way |

**GitHub's terms**

- One person may have one free personal account and one free machine account, which may only do automated tasks. A human must create it, give a valid email and answer for what it does. One such account would therefore have to serve all of a person's projects.
- GitHub's rule is that authors cannot approve their own pull request. We found nothing that allows or forbids a person to approve the pull request of their own machine account.

**A separate account**

- In a repository of a personal account, every collaborator can read and write. The owner of a private one cannot give read access only.
- Fine-grained tokens do not work for a repository where the account is only a collaborator. GitHub's roadmap item for this is open and marked as paused. The account needs the login of `gh` or a classic token instead.
- `gh auth switch` changes the account for the whole computer, not for one session.

**An app**

- The name must be unique on GitHub and at most 34 characters long, so adopters could not all use the same one.
- A token with which the app acts as itself lasts one hour, and making one needs the private key. The key never expires.
- GitHub says that an app on a person's device should not make such tokens, because it would need the key. It should use tokens that act for the person. Then the person is the author again, with the app's badge on their avatar.
- `gh` cannot log in as an app. The request is open. It can use a token from `GH_TOKEN`.
- Commits by an app count as verified only when they are made through the API, not with `git commit`.
- **One app shared by all adopters** would open every account that installed it to whoever has the key. Wongchon would have to run a server that hands out tokens.
- **Anthropic's `claude` app** acts as itself in GitHub Actions and in Claude Tag, Anthropic's agent for Slack. We found no way to use it from a computer.

**Cloud sessions**

- They use the GitHub account that the person connected, in the browser or by sending the token of `gh` with `/web-setup`. The documentation says to run that command again after changing the account in `gh`.
- A person can set their own `GH_TOKEN`, but everyone who uses the same environment can read it.

**Who may approve an agent's work in other tools**

- **Copilot:** the person who asked for a pull request cannot approve it.
- **Claude Tag:** `claude[bot]` is the author, so the person who asked can approve and merge alone. Anthropic says how to require a second person.
- **Devin:** a setting decides whether Devin or the person is the author.
- **Claude Code on a computer:** we found no recommendation. The `/ship` command uses the person's logins, so its work appears under their name. Its documentation warns that it could merge a pull request if the branch rules let that person merge without another approval.

## What we observed

On 2026-12-27 we read [a public pull request](https://github.com/XYOracleNetwork/sdk-xyo-client-android/pull/58) that the `cursor` app had opened. A person pushed a commit to it, then approved it and merged it. GitHub recorded the approval.

## Limits of the evidence

- We created no account and no app. The comparison comes from documentation, except for the one pull request above.
- That a separate account works in a cloud session is our conclusion from how accounts are connected.
- A separate identity does not fully stop an agent from acting as the person. On a computer where the person is also logged in to `gh`, the agent can use that login. This is our reasoning, not a test.
- GitHub's advice against making an app's own tokens on a person's device covers every app that runs there. We think that it matters less for someone who keeps the key of their own app than for an app given to others, but GitHub does not say so.
- GitHub could extend the rules that it has for Copilot to other agents. We found no plan for it.

## Sources

Read on 2026-12-27. A research subagent found the pages, and the agent that wrote this file checked the claims against the text of the original pages.

- GitHub on accounts: [terms of service](https://docs.github.com/en/site-policy/github-terms/github-terms-of-service), [permissions in a personal repository](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/repository-access-and-collaboration/permission-levels-for-a-personal-account-repository), [who uses a seat](https://docs.github.com/en/billing/reference/github-license-users), [personal access tokens](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens), [the roadmap item on fine-grained tokens](https://github.com/github/roadmap/issues/601) and [approving a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/approving-a-pull-request-with-required-reviews)
- GitHub on apps: [registering](https://docs.github.com/en/apps/creating-github-apps/registering-a-github-app/registering-a-github-app), [private keys](https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/managing-private-keys-for-github-apps), [best practices](https://docs.github.com/en/apps/creating-github-apps/about-creating-github-apps/best-practices-for-creating-a-github-app), [acting for a person](https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/authenticating-with-a-github-app-on-behalf-of-a-user), [when to build one](https://docs.github.com/en/apps/creating-github-apps/about-creating-github-apps/deciding-when-to-build-a-github-app) and [verified commits](https://docs.github.com/en/authentication/managing-commit-signature-verification/about-commit-signature-verification#signature-verification-for-bots)
- GitHub CLI: [several accounts](https://github.com/cli/cli/blob/trunk/docs/multiple-accounts.md) and [the request to log in as an app](https://github.com/cli/cli/issues/8747)
- Claude: [connecting GitHub to cloud sessions](https://code.claude.com/docs/en/web-quickstart), [cloud environments](https://code.claude.com/docs/en/cloud-environments), [`/ship`](https://code.claude.com/docs/en/ship-command), [the identity of Claude Tag](https://claude.com/docs/claude-tag/concepts/agent-identity) and [its pull requests](https://claude.com/docs/claude-tag/admins/configure-github)
- Other tools: [Copilot's limits](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/risks-and-mitigations) and [Devin](https://docs.devin.ai/integrations/gh)

## Used by

- [The account that the agent uses](../../../conventions/pull-requests.md#the-account-that-the-agent-uses) in `conventions/pull-requests.md`
