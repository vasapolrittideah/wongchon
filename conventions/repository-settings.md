# Repository settings

These are the GitHub settings that every repository needs. This file holds the full list, so add any later setting here. The [ruleset on `main`](merging.md#the-ruleset-on-main) is still described with the merge rules.

An agent [asks first](../AGENTS.md#when-to-ask) before it changes a setting of a repository.

## General settings

| Setting | Value | What it does |
|---|---|---|
| `allow_squash_merge` | `true` | Allows the [only way to merge](merging.md) |
| `allow_merge_commit` | `false` | Stops merge commits |
| `allow_rebase_merge` | `false` | Stops rebase merges |
| `delete_branch_on_merge` | `true` | Deletes the remote branch after a merge, also when a person merges on GitHub's website |
| `squash_merge_commit_title` | `PR_TITLE` | Uses the pull request title as the [subject of the commit](merging.md#the-commit-on-main) |
| `squash_merge_commit_message` | `BLANK` | Leaves out the pull request description and the list of commits |
| `has_wiki` | `false` | Turns off the wiki. Documents belong in the repository, where a pull request changes them |
| `has_projects` | `false` | Turns off the Projects tab, because we [do not use GitHub Projects](issues.md#where-work-is-tracked) |

### Applying them

Run this in a clone of the repository, with an account that is an admin of it. `gh` fills in `{owner}` and `{repo}` itself:

```bash
gh api -X PATCH 'repos/{owner}/{repo}' --silent \
  -F allow_squash_merge=true \
  -F allow_merge_commit=false \
  -F allow_rebase_merge=false \
  -F delete_branch_on_merge=true \
  -f squash_merge_commit_title=PR_TITLE \
  -f squash_merge_commit_message=BLANK \
  -F has_wiki=false \
  -F has_projects=false
```

Always send the two squash message settings together, because GitHub's API requires the title when the message is sent.

### Checking them

Always check the values after a change, because GitHub [can report success without changing anything](../docs/research/github-free-private-repositories.md#what-we-observed):

```bash
gh api 'repos/{owner}/{repo}' --jq '{allow_squash_merge, allow_merge_commit, allow_rebase_merge, delete_branch_on_merge, squash_merge_commit_title, squash_merge_commit_message, has_wiki, has_projects}'
```

If some values are still old, wait half a minute and read them again. The API [returned old values for a short time](../docs/research/repository-settings-defaults-and-wiki.md#what-we-observed) after we changed this repository.

A value of `null` means that the account may not see the setting, not that it is off.

Then open the [board](issues.md#board), if there is one. The board of this repository [still works without Projects](../docs/research/projects-and-boards.md#what-we-observed), but GitHub does not say whether the setting affects boards, and we have not created a new one while Projects is off. If a board does not work or cannot be created, tell the human and suggest turning Projects on again.

### In a free private repository

Use the same commands in a private repository on GitHub's Free plan:

- **The merge and squash settings** all worked there in [our test](../docs/research/github-free-private-repositories.md#what-we-observed), so they need no alternative.
- **The wiki** [does not exist there](../docs/research/repository-settings-defaults-and-wiki.md), so nothing is lost if `has_wiki` does not change.
- **Projects** we have not tested there. If `has_projects` stays `true`, leave the tab unused.

If one of these is still wrong after you apply it, in any repository, tell the human:

- **A merge method or `delete_branch_on_merge`:** follow the [merge rules](merging.md) by hand until it is fixed.
- **A squash message setting:** do not merge until it is fixed or the human decides what to do. The merge rules [do not allow correcting the message by hand](merging.md#the-commit-on-main).

**Why:** GitHub allows all three merge methods in a new repository, so one wrong click could break the rule of one commit for each pull request. Settings stop that for everyone, while a written rule only asks. A page in the wiki goes live without a pull request, so nobody reviews it, and an agent that clones the repository does not see it. Turning the wiki off hides its pages without erasing them. GitHub turns on both the wiki and Projects by default. One list means that a new project can be set up, and later checked, from one place.
