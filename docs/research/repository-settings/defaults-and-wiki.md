# Repository settings: defaults and the wiki

Which general settings a new GitHub repository starts with, who can see and change them, and what a wiki is and what happens when it is turned off.

## What the sources say

**Defaults in a new repository**

| Setting | Default |
|---|---|
| `has_wiki`, `has_projects` | `true` |
| `allow_squash_merge`, `allow_merge_commit`, `allow_rebase_merge` | `true` |
| `delete_branch_on_merge` | `false` |
| Squash message | The commit's own message for one commit, or the pull request title and a list of commits for several |

- `gh repo create` can turn off the wiki, but has no option for projects, merge methods, deleting branches or squash messages. Those need a second command.

**Changing and reading the settings**

- A fine-grained token needs write access to the "Administration" permission to change them.
- The merge settings are shown only to accounts that can write to the repository.
- The API requires `squash_merge_commit_title` when `squash_merge_commit_message` is sent. A user of PyGithub got an error after sending only the message.

**The wiki**

- A wiki is a separate Git repository. Saving a page commits it directly, and a push to its default branch is live at once.
- By default, only people who can write to the repository can edit it. An admin of a public repository can open it to everyone with a GitHub account.
- On the Free plan, only public repositories have a wiki.
- Turning it off hides the pages and does not erase them. Turning it on again brings them back.

## What we observed

On 2026-12-27, the API returned `null` for `allow_merge_commit` and `delete_branch_on_merge` of [refarch](https://github.com/it-at-m/refarch), a public repository that we cannot write to, but returned the value of `has_projects`.

On the same day we changed five settings of this repository with one `gh api` command: `allow_merge_commit`, `allow_rebase_merge`, `delete_branch_on_merge`, `has_wiki` and `has_projects`. The command succeeded, but a `GET` right after it showed the new value only for `has_wiki`. So did another one 9 seconds after the change. A third one, 25 seconds after the change, showed all five new values, and so did GraphQL.

## Limits of the evidence

- We found no sentence from GitHub that says a wiki is outside pull requests and rulesets. We conclude it because the wiki is a separate repository and its documentation describes no review.
- We saw the delay in the API once, so we do not know how long it usually lasts.
- We do not know what `has_wiki` returns in a private repository on the Free plan.

## Sources

Read on 2026-12-27 by a research subagent.

- GitHub's API: [description of every field](https://github.com/github/rest-api-description/blob/main/descriptions/api.github.com/api.github.com.json), [repositories](https://docs.github.com/en/rest/repos/repos) and [permissions of fine-grained tokens](https://github.com/github/docs/blob/main/src/github-apps/data/fpt-2022-11-28/fine-grained-pat-permissions.json)
- GitHub on [squash messages](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/configuring-commit-squashing-for-pull-requests)
- GitHub on wikis: [about wikis](https://docs.github.com/en/communities/documenting-your-project-with-wikis/about-wikis), [editing pages](https://docs.github.com/en/communities/documenting-your-project-with-wikis/adding-or-editing-wiki-pages), [who can edit](https://docs.github.com/en/communities/documenting-your-project-with-wikis/changing-access-permissions-for-wikis) and [turning them off](https://docs.github.com/en/communities/documenting-your-project-with-wikis/disabling-wikis)
- `gh` 2.108.0: [source of `gh repo create`](https://github.com/cli/cli/blob/v2.108.0/pkg/cmd/repo/create/create.go)
- [PyGithub issue 2890](https://github.com/PyGithub/PyGithub/issues/2890), on sending the squash title and message together

What turning off projects does is in [work-tracking/projects-and-boards.md](../work-tracking/projects-and-boards.md).

## Used by

- The general settings in [conventions/repository-settings.md](../../../conventions/repository-settings.md#general-settings)
