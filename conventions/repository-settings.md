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

If a merge or squash setting is still wrong after that, tell the human:

- **A merge method or `delete_branch_on_merge`:** follow the [merge rules](merging.md) by hand until it is fixed.
- **A squash message setting:** do not merge until it is fixed or the human decides what to do. The merge rules [do not allow correcting the message by hand](merging.md#the-commit-on-main).

A value of `null` means that the account may not see the setting, not that it is off.

Then open the [board](issues.md#board), if there is one. The board of this repository [still works without Projects](../docs/research/projects-and-boards.md#what-we-observed), but GitHub does not say whether the setting affects boards, and we have not created a new one while Projects is off. If a board does not work or cannot be created, tell the human and suggest turning Projects on again.

### In a free private repository

Use the same commands in a private repository on GitHub's Free plan:

- **The merge and squash settings** all worked there in [our test](../docs/research/github-free-private-repositories.md#what-we-observed), so they need no alternative.
- **The wiki** [does not exist there](../docs/research/repository-settings-defaults-and-wiki.md), so nothing is lost if `has_wiki` does not change.
- **Projects** we have not tested there. If `has_projects` stays `true`, leave the tab unused.

**Why:** GitHub allows all three merge methods in a new repository, so one wrong click could break the rule of one commit for each pull request. Settings stop that for everyone, while a written rule only asks. A page in the wiki goes live without a pull request, so nobody reviews it, and an agent that clones the repository does not see it. Turning the wiki off hides its pages without erasing them. GitHub turns on both the wiki and Projects by default. One list means that a new project can be set up, and later checked, from one place.

## Security features

| Feature | Public repository | Private repository on the Free plan | What it does |
|---|---|---|---|
| Private vulnerability reporting | On | Not available | Lets anyone [report a vulnerability](vulnerability-reports.md) without making it public |
| Dependabot alerts | On | On | Warns about a dependency with a known vulnerability. Renovate reads these alerts |
| Dependabot security updates | Off | Off | Would open pull requests of its own, beside those of Renovate |
| Secret scanning | On | Not available | Looks for [secrets](secrets.md#when-github-finds-something) that are already on GitHub |
| Push protection | On | Not available | Stops a push that contains a secret it knows |

### Turning them on

Run this in every repository, with an account that is an admin of it. Keep this order, so that the second command also undoes the first one if it ever turns on more than the alerts:

```bash
gh api -X PUT 'repos/{owner}/{repo}/vulnerability-alerts' --silent
gh api -X DELETE 'repos/{owner}/{repo}/automated-security-fixes' --silent
```

Run this in a public repository too:

```bash
gh api -X PUT 'repos/{owner}/{repo}/private-vulnerability-reporting' --silent
gh api -X PATCH 'repos/{owner}/{repo}' --silent \
  -f 'security_and_analysis[secret_scanning][status]=enabled' \
  -f 'security_and_analysis[secret_scanning_push_protection][status]=enabled'
```

Then ask the maintainer to [turn on the notifications](vulnerability-reports.md#who-receives-a-report).

Before a private repository becomes public, [look for vulnerabilities that are not fixed](vulnerability-reports.md#in-a-private-repository) in its issues and pull requests. When it is public, turn on the missing features at once.

### Checking their state

```bash
gh api 'repos/{owner}/{repo}/vulnerability-alerts' --include --silent
gh api 'repos/{owner}/{repo}/automated-security-fixes'
gh api 'repos/{owner}/{repo}/private-vulnerability-reporting'
gh api 'repos/{owner}/{repo}' --jq '.security_and_analysis | {secret_scanning, secret_scanning_push_protection}'
```

| Command | Correct answer |
|---|---|
| 1. Dependabot alerts | Status 204. Status 404 means that they are off, or that the account is not an admin |
| 2. Dependabot security updates | `"enabled":false`, or status 404 |
| 3. Private vulnerability reporting | `"enabled":true`. Skip this one in a private repository |
| 4. Secret scanning and push protection | `enabled` for both. In a private repository on the Free plan, both are `null` |

### Dependabot alerts and Renovate

Only [Renovate](../COMMANDS.md#updates-from-renovate) opens pull requests for updates. Keep Dependabot security updates off, and do not add a `dependabot.yml`, or two tools can open a pull request for the same update.

No alert does not mean that everything is safe. GitHub creates none for:

- an action that is pinned to a commit ID, which is how our workflows name them
- the tools in `mise.toml`

GitHub also turns the alerts off in most repositories that have had no activity for a year. Any push turns them on again, and so does the command above.

A repository without Renovate still gets the alerts, but someone has to make the updates.

### Where a feature is not available

In a private repository on GitHub's Free plan:

- **Private vulnerability reporting** has no replacement, because outsiders cannot see the repository.
- **Secret scanning and push protection:** rely on betterleaks, in the [Git hook](../COMMANDS.md#git-hooks) and [on GitHub](../COMMANDS.md#in-github-actions). Nothing scans the text of issues and pull requests there, so [read it for secrets](../AGENTS.md#when-to-ask) before you post it.

**Why:** GitHub turns on secret scanning and push protection by itself only in new public repositories of a personal account, so other repositories can be without them. They do what betterleaks cannot: secret scanning reads the text of issues and comments, and push protection stops a commit on GitHub's website before it is saved. Alerts let Renovate fix a known vulnerability the next time it runs, instead of on its weekly day. They bring almost nothing to a repository that has only pinned actions and `mise.toml`, such as this one, but one rule for every repository means that nobody has to remember them when the first package is added. The cost is more notifications, and now and then a pull request outside the schedule. See [dependency-updaters.md](../docs/research/dependency-updaters.md), [leaked-secrets.md](../docs/research/leaked-secrets.md) and [private-vulnerability-reporting.md](../docs/research/private-vulnerability-reporting.md).
