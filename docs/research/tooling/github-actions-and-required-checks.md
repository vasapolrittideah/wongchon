# GitHub Actions and required checks

How to run checks on a pull request with GitHub Actions, and how GitHub can require them before a merge.

## What the sources say

**When a workflow runs**

- `pull_request` runs when a pull request is opened, reopened or gets new commits. Editing the title starts it only if the workflow lists the activity type `edited`, which also covers the description and the base branch.
- A run that is started again gets the data of the original event, such as the old title. The action `amannn/action-semantic-pull-request`, which checks titles, reads the current title through the API for this reason.
- `GITHUB_EVENT_PATH` names a file that holds the whole event, such as the title, the description, the branch, the author and whether it is a draft. The description can be `null`.
- `pull_request` tests a trial merge of the branch and `main`. It does not run while there is a merge conflict.
- `pull_request_target` can give code from outsiders access to secrets or a token that can write.
- If a workflow is skipped because of a `paths` filter, a required check waits forever and blocks the merge.
- Pushes made with the workflow's own `GITHUB_TOKEN` do not start other workflows in the usual way. Pushes with a personal token do.

**When runs cancel each other**

- Runs with the same `concurrency` group do not run at the same time. With `cancel-in-progress: true`, a new run cancels the one that is running.
- Without it, one run can wait. A third run cancels the one that waits and takes its place. `queue: max` lets up to 100 wait instead.
- The order follows the time when each run began to wait for the group, not the time of its event. GitHub does not guarantee it, so an older run can cancel a newer one.

**Requiring a check**

- "Require branches to be up to date before merging" works only together with a required check.
- With it, every other open pull request must be updated after each merge, and the check runs again. Without it, a check can fail after the merge if two changes do not fit together.
- The name of the job becomes the name of the check. Two workflows should not use the same job name, because the results are then ambiguous.
- A job that is skipped by a condition counts as passed, even if the check is required.
- If a check is required but no workflow reports it, the pull request cannot be merged.
- The results `success`, `skipped` and `neutral` meet the requirement. `cancelled` is a result of its own and is not one of them.
- For each workflow, only the latest check suite counts, and each run has a check suite of its own. A result in an older run does not count, although the API and the list of checks can still show it. We conclude that a cancelled run blocks the merge if it is the newest one for the commit, and does not matter if a newer one passed.
- `gh pr checks` shows one result for each check, workflow and event: the one that started last. That can be another one than GitHub counts.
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
- Linux limits one environment variable to 32 pages of memory, which is 131,072 bytes with pages of 4 KiB. Users quote an error of GitHub that limits a comment or description to 65,536 characters. That many Thai characters take about 196,000 bytes, so they would not fit.
- `github.actor` is the account that acted last, and zizmor calls it easy to fake. It recommends `github.event.pull_request.user.login`, the account that opened the pull request.
- `actions/checkout` stores its token for later steps unless `persist-credentials` is `false`.
- Standard runners are free for public repositories. In private ones, the time of each job is rounded up to a full minute.

**Downloads by tombi**

- tombi waits at most five seconds for each download. We found no retry in its code.

## What we observed

We read all 410 runs of [pull-request-checks.yml](../../../.github/workflows/pull-request-checks.yml) and the merged pull requests on 2026-12-30. Until then, a new run of this workflow cancelled the one before it.

- 36 merged pull requests had a cancelled run on their last commit. In each of them, a newer run had passed.
- In [pull request #212](https://github.com/vasapolrittideah/wongchon/pull/212), a push and an edit of the description started two runs in the same second. [The older one](https://github.com/vasapolrittideah/wongchon/actions/runs/52686035221) passed, and [the newer one](https://github.com/vasapolrittideah/wongchon/actions/runs/52686035228) was cancelled. `gh pr checks` showed only the one that passed, and GitHub refused the merge. The newer run has the higher number. `gh run list` still puts it second. After the cancelled run was started again and passed, the merge worked.
- 25 times, two runs for the same commit were created in the same second. In 2 of them, the older run cancelled the newer one.
- The 288 runs that passed at the first attempt took 25 seconds in the middle case and 43 seconds at most.
- After we removed `concurrency` from the workflow, we pushed a commit and edited the description at almost the same time, five times, in [pull request #219](https://github.com/vasapolrittideah/wongchon/pull/219). In the last round, we also edited the description three times at once. All 13 runs passed and none was cancelled. In 2 of the 5 rounds, the push and the first edit started their runs in the same second.
- On the same pull request, we changed the title to a wrong one after two runs for the commit had passed. The new run failed, and `mergeStateStatus` was `BLOCKED`. After we corrected the title, another run passed and the state was `CLEAN`, although the failed run stayed on the same commit.

## Limits of the evidence

- No page that we found says directly that a cancelled run blocks a merge, or whether the latest check suite is the one with the newest time or the highest number.
- Pull request #212 is the only case of a blocked merge that we saw. Nobody has caused the reversed order on purpose.
- The documentation does not say directly that an owner cannot bypass a ruleset with an empty bypass list.
- The pages on `require_extra_approval_for_unattributed_changes` name only Copilot. They do not say whether it covers other agents and apps, or commits by an agent in a person's pull request. In the repositories we looked at, it [did not seem to cover other apps](../pull-requests/approvals-and-unresolved-comments.md#what-we-observed).
- We found no published numbers on how often the downloads by tombi fail. In our own first 16 finished runs, up to 2026-12-26, one failed because GitHub's file server answered with status 503. It passed when run again.
- GitHub's statement that a repeated run gets the old data is from 2019. GitHub's current page confirms it only for the commit and the branch. For the title, the newer source is the code of the action that checks titles.
- We found no documentation of the longest description that GitHub accepts. The number comes from users in a forum, and some of them report longer texts.
- The effect of one merge on other open pull requests is our reading of GitHub's description, not a direct statement.

## Sources

Read on 2026-12-26 by research subagents. The pages on cancelled runs, `concurrency`, the latest check suite, the file with the event, the size of a variable and the author were read on 2026-12-30.

- GitHub on workflows: [events](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows), [`GITHUB_TOKEN`](https://docs.github.com/en/actions/concepts/security/github_token), [secure use](https://docs.github.com/en/actions/reference/security/secure-use), [script injection](https://docs.github.com/en/actions/concepts/security/script-injections), [skipped jobs](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-jobs-with-conditions), [repeated runs](https://blog.github.com/changelog/2019-09-30-github-actions-deterministic-re-runs-for-workflows/), [lock files for actions](https://github.blog/changelog/2026-10-28-github-actions-workflow-lockfiles-are-generally-available/) and [cost](https://docs.github.com/en/billing/reference/actions-runner-pricing)
- GitHub on requiring checks: [rules](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets), [plans](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets), [the API](https://docs.github.com/en/rest/repos/rules), [the "Update branch" button](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-suggestions-to-update-pull-request-branches), [checks that never finish](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/collaborating-on-repositories-with-code-quality-features/troubleshooting-required-status-checks), [protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) and [merge queues](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue)
- GitHub on cancelled runs: [`concurrency`](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-workflow-concurrency), [required checks and the latest check suite](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks), [the results of a check](https://docs.github.com/en/pull-requests/reference/status-checks) and [starting a run again](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs)
- The event: [`GITHUB_EVENT_PATH`](https://docs.github.com/en/actions/reference/workflows-and-actions/variables), [its content](https://github.com/github/rest-api-description/blob/main/descriptions/api.github.com/api.github.com.json), [the size of a variable on Linux](https://man7.org/linux/man-pages/man2/execve.2.html), [the longest text on GitHub](https://github.com/orgs/community/discussions/27190) and [zizmor on `github.actor`](https://docs.zizmor.sh/audits/#bot-conditions)
- [`gh pr checks`: how it chooses between results](https://github.com/cli/cli/blob/trunk/pkg/cmd/pr/checks/aggregate.go)
- [action-semantic-pull-request: reading the current title](https://github.com/amannn/action-semantic-pull-request/blob/main/src/index.js)
- [actions/checkout](https://github.com/actions/checkout)
- mise: [mise-action](https://github.com/jdx/mise-action/blob/v5.7.0/action.yml), [mise in CI](https://mise.jdx.dev/continuous-integration.html), [installing mise](https://mise.jdx.dev/installing-mise.html) and [the install script](https://mise.run)
- [Renovate: GitHub Actions](https://docs.renovatebot.com/modules/manager/github-actions/)
- tombi: [download code](https://github.com/tombi-toml/tombi/blob/v1.12.6/crates/tombi-schema-store/src/http_client.rs)

## Used by

- [scripts/check_description.py](../../../scripts/check_description.py), for the file with the event and the author
- [pull-request-checks.yml](../../../.github/workflows/pull-request-checks.yml) and [COMMANDS.md](../../../COMMANDS.md)
- [The ruleset on `main`](../../../conventions/repository-settings.md#the-ruleset-on-main) and [updating from `main`](../../../conventions/branches.md#updating-from-main)
- [pull-requests/approvals-and-unresolved-comments.md](../pull-requests/approvals-and-unresolved-comments.md)
