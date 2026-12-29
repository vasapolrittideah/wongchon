# Rulesets: force pushes, merge methods and the API

What a GitHub ruleset does about force pushes, deleting the default branch and merge methods, whether its other rules already cover these, and how to create and update a ruleset with GitHub's API.

## What the sources say

**Force pushes and deletion**

- `non_fast_forward` stops force pushes. `deletion` lets only people who can bypass the ruleset delete the branch. In a ruleset made on GitHub's website, both are on from the start.
- GitHub refuses to delete the default branch, with or without a ruleset. Another branch must become the default first.
- The page on rules says that blocking force pushes stops administrators from renaming the default branch, unless they can bypass the ruleset. The page on renaming says that an administrator can rename a branch that a ruleset of the repository covers.

**Merge methods**

- `allowed_merge_methods` limits how a pull request can be merged into the branch. At least one method must be allowed.
- If the ruleset and the repository settings have no method in common, nothing can be merged.
- In a discussion on GitHub from 2026, some users report that squash only in a ruleset did not limit the merge button, while others say it works. GitHub has not answered there.
- `required_linear_history` stops merge commits. Where only squash is allowed and nobody can push directly, it should add nothing. This is our conclusion.

**The API**

- `POST` needs only `name` and `enforcement`. A `pull_request` rule needs five of its parameters, and `allowed_merge_methods` is not one of them.
- `integration_id` names the app that must report a check. Without it, any person or app that can write to the repository can report it.
- `do_not_enforce_on_create` matters only when a branch is created.
- `~DEFAULT_BRANCH` stands for the default branch.
- A ruleset can also be imported from a JSON file on GitHub's website.

## What we observed

On 2026-12-27 we created a public repository, [wongchon-ruleset-test](https://github.com/vasapolrittideah/wongchon-ruleset-test), with a workflow that has the job `check`. We gave it a ruleset with only the rules `pull_request` and `required_status_checks`, which allowed squash only, required no approval, blocked unresolved comments, required the latest `main` and had an empty bypass list. The repository settings still allowed all three merge methods. We used the owner's account.

| What we tried on `main` | Result |
|---|---|
| Merge a pull request with an open comment on a line | Refused, status 405 |
| Merge it with a merge commit or a rebase, after resolving the comment | Refused, status 405 |
| Squash merge it | Accepted |
| Push a new commit directly | Refused |
| Force push a rewritten commit | Refused |
| Force push back to the commit before | Refused |
| Force push the last commit of an open pull request that had passed the check but was behind `main` | Refused |
| Push the last commit of an open, up-to-date pull request that had passed the check | Refused, with the message "When rebase merges are not allowed, merges must occur on the web" |
| Delete `main` with Git or the API | Refused by GitHub itself, because it is the default branch |

We then changed the ruleset:

- **With `non_fast_forward` and `deletion` added,** a force push was refused with one more reason: "Cannot force-push to this branch".
- **Renaming the default branch worked** with all four rules, through the API and with an empty bypass list. The ruleset then applied to the new name.
- **`PUT` replaces the list of rules.** After sending four rules and then two, the ruleset had two.
- **`PUT` with only `bypass_actors`,** on 2026-12-29, changed the bypass list and left the name, the conditions and the rules as they were.
- **Without `allowed_merge_methods`,** a `PUT` that had it before changed the value back to all three methods, with no warning.
- **A second ruleset with the same name** was refused with status 422, "Name must be unique".

`gh api apps/github-actions` returned the ID 15368.

## Limits of the evidence

- We tested one repository on two days. We found no statement from GitHub that a `pull_request` rule stops a force push, that `PUT` replaces the list, or that names must be unique.
- We merged through the API, not with the button on GitHub's website.
- We renamed the branch through the API, not on the website.

## Sources

Read on 2026-12-27. A research subagent found the pages. The agent that wrote this file checked the claims about force pushes, deletion, renaming, merge methods, importing, `integration_id` and `~DEFAULT_BRANCH` against the source of GitHub's documentation.

- GitHub on rulesets: [the available rules](https://github.com/github/docs/blob/main/content/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets.md), [importing one](https://github.com/github/docs/blob/main/data/reusables/repositories/import-a-ruleset.md) and [the description of the API](https://github.com/github/docs/blob/main/src/rest/data/fpt-2026-03-10/repos.json)
- GitHub on branches: [deleting the default one](https://github.com/github/docs/blob/main/src/rest/data/fpt-2026-03-10/git.json) and [renaming](https://github.com/github/docs/blob/main/content/repositories/configuring-branches-and-merges-in-your-repository/managing-branches-in-your-repository/renaming-a-branch.md)
- GitHub on [merge methods](https://github.com/github/docs/blob/main/content/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/about-merge-methods-on-github.md)
- [Discussion 184410](https://github.com/orgs/community/discussions/184410), where users report that the merge button ignored a ruleset

## Used by

- [The ruleset on `main`](../../../conventions/repository-settings.md#the-ruleset-on-main)
- [Merging past the ruleset](../../../conventions/vulnerability-reports.md#merging-past-the-ruleset)
