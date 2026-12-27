# GitHub Free: private repositories

Which GitHub settings and features work in a private repository that belongs to a personal account on the Free plan: merge settings, rulesets, security features, sub-issues and Blocked by.

## What the sources say

| Feature | In a private repository on the Free plan |
|---|---|
| Merge methods, `delete_branch_on_merge`, squash message settings, `allow_update_branch` | The pages name no limit by plan |
| Rulesets and protected branches | Not available. They need a public repository or a paid plan |
| Auto-merge | Not available. It needs a public repository or a paid plan |
| Private vulnerability reporting | Not available. It is for public repositories |
| Dependabot alerts | Available |
| Dependabot security updates | Available |
| Secret scanning | Not available. It is free for public repositories. A private one of a personal account needs Enterprise Cloud with managed users |
| Push protection for a repository | Needs Secret Protection, which GitHub lists for the Team plan and for enterprises only |
| Push protection for a person | On by default, but covers pushes to public repositories only |
| Sub-issues | The page names no limit by plan |
| Blocked by | Available on the Free plan. The page does not mention private repositories |

## What we observed

On 2026-12-27 we created a private repository in a personal account and changed its settings with `gh api`. GitHub refused rulesets with the message "Upgrade to GitHub Pro or make this repository public to enable this feature", so the account was not on a paid plan.

| Setting or feature | Can it be turned on? | What happened then |
|---|---|---|
| Squash merge only | Yes | GitHub refused a merge commit and a rebase merge with status 405, and accepted a squash merge |
| `delete_branch_on_merge` | Yes | The remote branch was gone after the merge, although the command did not ask to delete it |
| `squash_merge_commit_title` as `PR_TITLE`, `squash_merge_commit_message` as `BLANK` | Yes | The commit had the title and number of the pull request, and only co-authors in the body |
| `allow_update_branch` | Yes | The API showed the new value. We did not look for the button |
| Ruleset on `main` with a required check | No, status 403 | A direct push to `main` was accepted |
| Protected branch with a required check | No, status 403 | The same |
| Auto-merge | No | The API answered with status 200, but the value stayed `false` |
| Private vulnerability reporting | No, status 404 | |
| Dependabot alerts | Yes | An old version of lodash got five alerts |
| Dependabot security updates | Yes | Dependabot opened a pull request with a newer lodash |
| Secret scanning | No, status 422 | |
| Push protection for a repository | No | The API answered the change with status 200, but the value in that answer was still `disabled` |
| Sub-issues | Yes | `gh issue create --parent` linked two issues to their parent |
| Blocked by | Yes | `gh issue create --blocked-by` linked one issue to another |

GitHub can answer that a change succeeded without making it, as it did for auto-merge and push protection. Check the value after changing a setting, not only the status. For push protection, only the answer to the change shows the value. A later `GET` of this repository has no `security_and_analysis` field, although the same request for a public repository has it.

Issue types and statuses worked too. The status changed to `In review` and then `Done` by itself, as our [issue rules](../../../conventions/issues.md#status) describe.

## Limits of the evidence

- We tested one repository on one day, only with the API and `gh`. We did not try the settings on GitHub's website, which may let a person save a ruleset that has no effect.
- We could not read the name of the account's plan, because our token has no permission for it. That it is the Free plan follows from GitHub's message.
- We did not push a token to test push protection. That it is off comes from the value in the API's answer to our change.
- We did not test whether Blocked by stops anyone from closing an issue.
- We did not test paid plans or repositories of an organization.

## Sources

Read on 2026-12-27. A research subagent found the pages. The agent that wrote this file checked the claims about plans against the source of GitHub's documentation, except for the page on the API.

- GitHub on plans: [rulesets](https://github.com/github/docs/blob/main/data/reusables/gated-features/repo-rules.md), [protected branches](https://github.com/github/docs/blob/main/data/reusables/gated-features/protected-branches.md), [auto-merge](https://github.com/github/docs/blob/main/data/reusables/gated-features/auto-merge.md), [private vulnerability reporting](https://github.com/github/docs/blob/main/data/reusables/gated-features/private-vulnerability-reporting.md), [Dependabot alerts](https://github.com/github/docs/blob/main/data/reusables/gated-features/dependabot-alerts.md), [Dependabot security updates](https://github.com/github/docs/blob/main/data/reusables/gated-features/dependabot-security-updates.md), [secret scanning](https://github.com/github/docs/blob/main/data/reusables/gated-features/secret-scanning.md), [Secret Protection](https://github.com/github/docs/blob/main/data/reusables/gated-features/secret-protection.md), [sub-issues](https://github.com/github/docs/blob/main/content/issues/tracking-your-work-with-issues/using-issues/adding-sub-issues.md) and [Blocked by](https://github.com/github/docs/blob/main/content/issues/tracking-your-work-with-issues/using-issues/creating-issue-dependencies.md)
- GitHub on [push protection](https://docs.github.com/en/code-security/concepts/secret-security/push-protection)
- GitHub on merge settings: [merge methods](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/about-merge-methods-on-github), [deleting branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-the-automatic-deletion-of-branches), [squash messages](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/configuring-commit-squashing-for-pull-requests), [updating branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-suggestions-to-update-pull-request-branches) and [the API](https://docs.github.com/en/rest/repos/repos#update-a-repository)

## Used by

- [The ruleset on `main`](../../../conventions/repository-settings.md#the-ruleset-on-main)
- The general settings and the security features in [conventions/repository-settings.md](../../../conventions/repository-settings.md)
- [pull-requests/merge-methods.md](../pull-requests/merge-methods.md) and [work-tracking/issue-content.md](../work-tracking/issue-content.md)
