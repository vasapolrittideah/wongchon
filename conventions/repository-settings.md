# Repository settings

These are the GitHub settings that every repository needs. This file holds the full list, so add any later setting here.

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

Always check the values after a change, because GitHub [can report success without changing anything](../docs/research/repository-settings/github-free-private-repositories.md#what-we-observed):

```bash
gh api 'repos/{owner}/{repo}' --jq '{allow_squash_merge, allow_merge_commit, allow_rebase_merge, delete_branch_on_merge, squash_merge_commit_title, squash_merge_commit_message, has_wiki, has_projects}'
```

If some values are still old, wait half a minute and read them again. The API [returned old values for a short time](../docs/research/repository-settings/defaults-and-wiki.md#what-we-observed) after we changed this repository.

If a merge or squash setting is still wrong after that, tell the human:

- **A merge method or `delete_branch_on_merge`:** follow the [merge rules](merging.md) by hand until it is fixed.
- **A squash message setting:** do not merge until it is fixed or the human decides what to do. The merge rules [do not allow correcting the message by hand](merging.md#the-commit-on-main).

A value of `null` means that the account may not see the setting, not that it is off.

Then open the [board](issues.md#board), if there is one. The board of this repository [still works without Projects](../docs/research/work-tracking/projects-and-boards.md#what-we-observed), but GitHub does not say whether the setting affects boards, and we have not created a new one while Projects is off. If a board does not work or cannot be created, tell the human and suggest turning Projects on again.

### In a free private repository

Use the same commands in a private repository on GitHub's Free plan:

- **The merge and squash settings** all worked there in [our test](../docs/research/repository-settings/github-free-private-repositories.md#what-we-observed), so they need no alternative.
- **The wiki** [does not exist there](../docs/research/repository-settings/defaults-and-wiki.md), so nothing is lost if `has_wiki` does not change.
- **Projects** we have not tested there. If `has_projects` stays `true`, leave the tab unused.

**Why:** GitHub allows all three merge methods in a new repository, so one wrong click could break the rule of one commit for each pull request. Settings stop that for everyone, while a written rule only asks. A page in the wiki goes live without a pull request, so nobody reviews it, and an agent that clones the repository does not see it. Turning the wiki off hides its pages without erasing them. GitHub turns on both the wiki and Projects by default. One list means that a new project can be set up, and later checked, from one place. See [pull-requests/merge-methods.md](../docs/research/pull-requests/merge-methods.md).

## The ruleset on `main`

A GitHub ruleset named `main` applies these rules to everyone, including the owner of the repository:

| Rule | Setting |
|---|---|
| Changes to `main` | Only through a pull request |
| Merge methods | Squash only, the same as in the [general settings](#general-settings) |
| Required approvals on GitHub | 0, because the [agent uses the person's account](pull-requests.md#the-account-that-the-agent-uses) and an author cannot approve their own pull request |
| Cancel an approval after new commits | Off. GitHub requires no approval, so it would change nothing. Our own rule for [new commits](pull-requests.md#new-commits-after-a-review) still applies |
| Approval by a code owner | Off, for the same reason as the required approvals |
| Approval of the last push by someone else | Off, because it could stop a person who works alone from ever merging |
| Unresolved comments on a line or a file | Block the merge |
| Required check | `check`, from GitHub Actions |
| Branch contains the latest `main` | Required |
| Force pushes to `main` | Blocked |
| Deleting `main` | Blocked |
| Who can bypass the ruleset | Nobody. The one exception is the few minutes in which the maintainer [merges the fix of a vulnerability](vulnerability-reports.md#merging-past-the-ruleset) from a private fork |

- The ruleset does not see comments on the main page of a pull request, so always check by hand that they are answered.
- If GitHub Actions is down, wait. Turning the ruleset off is a decision for the human, never for an agent.

### Creating or updating it

In a new project, do this after the workflow with the job `check` has reached `main`. Before that, pull requests wait for a check that never starts.

Run this in a clone of the repository, with an account that is an admin of it. It creates the ruleset, or updates the one named `main` if there is one:

```bash
id=$(gh api 'repos/{owner}/{repo}/rulesets?includes_parents=false' --jq '.[] | select(.name == "main") | .id')
gh api -X "$([ -n "$id" ] && echo PUT || echo POST)" "repos/{owner}/{repo}/rulesets${id:+/$id}" --silent --input - <<'EOF'
{
  "name": "main",
  "target": "branch",
  "enforcement": "active",
  "bypass_actors": [],
  "conditions": { "ref_name": { "include": ["~DEFAULT_BRANCH"], "exclude": [] } },
  "rules": [
    { "type": "deletion" },
    { "type": "non_fast_forward" },
    {
      "type": "pull_request",
      "parameters": {
        "allowed_merge_methods": ["squash"],
        "required_approving_review_count": 0,
        "dismiss_stale_reviews_on_push": false,
        "require_code_owner_review": false,
        "require_last_push_approval": false,
        "required_review_thread_resolution": true
      }
    },
    {
      "type": "required_status_checks",
      "parameters": {
        "strict_required_status_checks_policy": true,
        "do_not_enforce_on_create": false,
        "required_status_checks": [{ "context": "check", "integration_id": 15368 }]
      }
    }
  ]
}
EOF
```

- `~DEFAULT_BRANCH` is the default branch, whatever its name.
- `15368` is the ID of GitHub Actions, so no other app or person can report the check as passed.
- To change one setting, change it here and send everything again. An update replaces the whole list of rules. If `allowed_merge_methods` is missing, GitHub [allows all three methods](../docs/research/repository-settings/rulesets-force-pushes-merge-methods-and-api.md#what-we-observed) without a warning.

### Checking it

```bash
id=$(gh api 'repos/{owner}/{repo}/rulesets?includes_parents=false' --jq '.[] | select(.name == "main") | .id')
gh api "repos/{owner}/{repo}/rulesets/$id" --jq '{name, target, enforcement, bypass_actors, conditions, rules}'
```

Compare the answer with the values above. The order does not matter. GitHub adds two values of its own, which change nothing here: an empty `required_reviewers`, and `require_extra_approval_for_unattributed_changes`, which [has no effect](../docs/research/tooling/github-actions-and-required-checks.md) when no approval is required.

### Without a ruleset

GitHub [has no rulesets in a private repository on its Free plan](../docs/research/repository-settings/github-free-private-repositories.md), and answers the commands above with status 403. Leave them out there, and follow the same rules by hand:

- Change `main` only through a pull request. Never push to it, force push to it or delete it.
- Before each merge, go through the whole list under [Ready to merge](merging.md#ready-to-merge), and check that no comment is open any more. GitHub does not stop a merge when the branch is behind, the check has failed, a comment is unresolved or a reviewer's "Request changes" is open.

Squash merge needs no such care, because the [general settings](#in-a-free-private-repository) work there too.

When the repository becomes public or moves to a paid plan, create the ruleset at once.

**Why:** two pull requests can each pass the check and still break something together. Testing each one with the latest `main` finds that before the merge. An agent often works with the owner's account, so an exception for the owner would also be one for the agent. Requiring no approval is the only number that works for both one person and a team. The cost is that GitHub does not stop someone in a team from merging without a review. Blocking on unresolved comments makes it harder to forget a finding. It does not stop an agent from resolving a comment too early, because GitHub does not check who wrote it. The rules against force pushes and deletion stopped nothing extra in our test, because the other rules and GitHub itself already did. They keep the history of `main` safe if someone loosens the other rules, and GitHub does not document that those rules stop a force push. Following the rules by hand is enough without a ruleset, because agents already work on branches of their own and a human decides every merge. The cost is that nothing stops a mistake. See [repository-settings/rulesets-force-pushes-merge-methods-and-api.md](../docs/research/repository-settings/rulesets-force-pushes-merge-methods-and-api.md) and [pull-requests/approvals-and-unresolved-comments.md](../docs/research/pull-requests/approvals-and-unresolved-comments.md).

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

The [weekly check of actions](security-scans.md#the-weekly-check-of-actions) covers the first of these in a project that has set it up. Nothing covers the second.

GitHub also turns the alerts off in most repositories that have had no activity for a year. Any push turns them on again, and so does the command above.

A repository without Renovate still gets the alerts, but someone has to make the updates.

### Where a feature is not available

In a private repository on GitHub's Free plan:

- **Private vulnerability reporting** has no replacement, because outsiders cannot see the repository.
- **Secret scanning and push protection:** rely on betterleaks, in the [Git hook](../COMMANDS.md#git-hooks) and [on GitHub](../COMMANDS.md#in-github-actions). Nothing scans the text of issues and pull requests there, so [read it for secrets](../AGENTS.md#when-to-ask) before you post it.

**Why:** GitHub turns on secret scanning and push protection by itself only in new public repositories of a personal account, so other repositories can be without them. They do what betterleaks cannot: secret scanning reads the text of issues and comments, and push protection stops a commit on GitHub's website before it is saved. Alerts let Renovate fix a known vulnerability the next time it runs, instead of on its weekly day. They bring almost nothing to a repository that has only pinned actions and `mise.toml`, such as this one, but one rule for every repository means that nobody has to remember them when the first package is added. The cost is more notifications, and now and then a pull request outside the schedule. See [tooling/dependency-updaters.md](../docs/research/tooling/dependency-updaters.md), [security/leaked-secrets.md](../docs/research/security/leaked-secrets.md) and [security/private-vulnerability-reporting.md](../docs/research/security/private-vulnerability-reporting.md).
