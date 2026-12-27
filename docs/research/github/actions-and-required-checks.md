# GitHub Actions and required checks

How to run checks on a pull request with GitHub Actions, and how GitHub can require them before a merge.

## What the sources say

**When a workflow runs**

- `pull_request` runs when a pull request is opened, reopened or gets new commits. Editing the title starts it only if the workflow lists the activity type `edited`, which also covers the description and the base branch.
- A run that is started again gets the data of the original event, such as the old title.
- It tests a trial merge of the branch and `main`. It does not run while there is a merge conflict.
- `pull_request_target` can give code from outsiders access to secrets or a token that can write.
- If a workflow is skipped because of a `paths` filter, a required check waits forever and blocks the merge.
- Pushes made with the workflow's own `GITHUB_TOKEN` do not start other workflows in the usual way. Pushes with a personal token do.

**Requiring a check**

- "Require branches to be up to date before merging" works only together with a required check.
- With it, every other open pull request must be updated after each merge, and the check runs again. Without it, a check can fail after the merge if two changes do not fit together.
- The name of the job becomes the name of the check. Two workflows should not use the same job name, because the results are then ambiguous.
- A job that is skipped by a condition counts as passed, even if the check is required.
- If a check is required but no workflow reports it, the pull request cannot be merged.
- GitHub shows the "Update branch" button only if the branch must be up to date, or if a repository setting always suggests updates.
- In a ruleset, only those on the bypass list can bypass it. The owner can still edit or delete the ruleset.
- Rulesets and protected branches need a paid plan in a private repository. A merge queue needs an organization.
- The setting `require_extra_approval_for_unattributed_changes` asks for one more approval when Copilot opens a pull request under its own name and not for a person. It has no effect if the ruleset requires no approvals. It is on by default, also in rulesets that existed before it, and is in public preview.

**Installing mise**

- `jdx/mise-action` checks mise against signed checksums, and uses `mise.lock` if there is one.
- The official install script has built-in checksums for the newest version only. For an older one, it downloads them from the release.
- mise does not compare tools restored from a cache with `mise.lock`.

**Safety and cost**

- GitHub advises giving a workflow only the permissions it needs, and pinning actions to a full commit ID.
- GitHub now also has a lock file for actions and calls it stronger than pinning. Renovate's support for it is experimental.
- A pull request title can contain shell code. GitHub advises putting it in an environment variable instead of writing the expression into the script.
- `actions/checkout` stores its token for later steps unless `persist-credentials` is `false`.
- Standard runners are free for public repositories. In private ones, the time of each job is rounded up to a full minute.

**Downloads by tombi**

- tombi waits at most five seconds for each download. We found no retry in its code.

## Limits of the evidence

- The documentation does not say directly that an owner cannot bypass a ruleset with an empty bypass list.
- The pages on `require_extra_approval_for_unattributed_changes` name only Copilot. They do not say whether it covers other agents and apps, or commits by an agent in a person's pull request. In the repositories we looked at, it [did not seem to cover other apps](../pull-requests/approvals-and-unresolved-comments.md#what-we-observed).
- We found no published numbers on how often the downloads by tombi fail. In our own first 16 finished runs, up to 2026-12-26, one failed because GitHub's file server answered with status 503. It passed when run again.
- The statement that a repeated run gets the old data is from 2019. We found nothing newer.
- The effect of one merge on other open pull requests is our reading of GitHub's description, not a direct statement.

## Sources

Read on 2026-12-26 by research subagents.

- GitHub on workflows: [events](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows), [`GITHUB_TOKEN`](https://docs.github.com/en/actions/concepts/security/github_token), [secure use](https://docs.github.com/en/actions/reference/security/secure-use), [script injection](https://docs.github.com/en/actions/concepts/security/script-injections), [skipped jobs](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-jobs-with-conditions), [repeated runs](https://blog.github.com/changelog/2019-09-30-github-actions-deterministic-re-runs-for-workflows/), [lock files for actions](https://github.blog/changelog/2026-10-28-github-actions-workflow-lockfiles-are-generally-available/) and [cost](https://docs.github.com/en/billing/reference/actions-runner-pricing)
- GitHub on requiring checks: [rules](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets), [plans](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets), [the API](https://docs.github.com/en/rest/repos/rules), [the "Update branch" button](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-suggestions-to-update-pull-request-branches), [checks that never finish](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/collaborating-on-repositories-with-code-quality-features/troubleshooting-required-status-checks), [protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) and [merge queues](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue)
- [actions/checkout](https://github.com/actions/checkout)
- mise: [mise-action](https://github.com/jdx/mise-action/blob/v5.7.0/action.yml), [mise in CI](https://mise.jdx.dev/continuous-integration.html), [installing mise](https://mise.jdx.dev/installing-mise.html) and [the install script](https://mise.run)
- [Renovate: GitHub Actions](https://docs.renovatebot.com/modules/manager/github-actions/)
- tombi: [download code](https://github.com/tombi-toml/tombi/blob/v1.12.6/crates/tombi-schema-store/src/http_client.rs)

## Used by

- [pull-request-checks.yml](../../../.github/workflows/pull-request-checks.yml) and [COMMANDS.md](../../../COMMANDS.md)
- [The ruleset on `main`](../../../conventions/repository-settings.md#the-ruleset-on-main) and [updating from `main`](../../../conventions/branches.md#updating-from-main)
- [pull-requests/approvals-and-unresolved-comments.md](../pull-requests/approvals-and-unresolved-comments.md)
