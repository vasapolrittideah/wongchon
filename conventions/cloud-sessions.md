# Cloud sessions

A Claude Code cloud session runs on a machine of Anthropic, not on a person's computer. The other rules apply there too, but some of their commands do not work. This file says what to use instead. Agents on a computer do not need it.

In a cloud session, the variable `CLAUDE_CODE_REMOTE` is `true`.

## Preparing the clone

The install command in [COMMANDS.md](../COMMANDS.md#set-up-a-fresh-clone) is blocked, and mise cannot install arbitre. Before the first commit, run these commands in the root folder instead. The first installs mise. The others install arbitre from the address and checksum in `mise.lock`, then tell mise to use that copy:

```bash
npm install --global "@jdxcode/mise@$(sed -n 's/^min_version = "\(.*\)"$/\1/p' mise.toml)"
sed -n '/^\[tools.arbitre."platforms.linux-x64"\]$/,/^$/p' mise.lock > /tmp/arbitre.lock
curl -fsSL "$(sed -n 's/^url = "\(.*\)"$/\1/p' /tmp/arbitre.lock)" -o /tmp/arbitre.tar.gz
echo "$(sed -n 's/^checksum = "sha256:\(.*\)"$/\1/p' /tmp/arbitre.lock)  /tmp/arbitre.tar.gz" | sha256sum --check &&
  tar -xzf /tmp/arbitre.tar.gz -C /usr/local/bin arbitre &&
  mise settings set disable_tools arbitre &&
  MISE_LOCKED=1 mise run setup
```

If the checksum does not match, the commands stop. Tell the person then. Do not commit until the last command has passed, because it installs the [Git hooks](../COMMANDS.md#git-hooks), and one of them looks for secrets. `mise run check` can pass without the hooks, so it does not show that they are there.

A session that continues after a pause can be on a new machine without the hooks, although the conversation says that the setup passed. Look for them before the next commit, and run the commands again if this one fails:

```bash
test -f "$(git rev-parse --git-path hooks/commit-msg)"
```

## Commands

`gh pr` and `gh issue` do not work, except `gh pr diff`. Use `gh api` with the REST API. `gh` fills in `{owner}` and `{repo}` itself. Everything else in the linked rules still applies, such as when to ask and what to write.

### Issues

| Instead of | Use |
|---|---|
| `gh issue create` | `gh api 'repos/{owner}/{repo}/issues' -f title='...' -F body=@issue.md -f type=Task --jq .number` |
| `--parent 40` | `gh api 'repos/{owner}/{repo}/issues/40/sub_issues' -F sub_issue_id=<id of the new issue>` |
| `--blocked-by 41` | `gh api 'repos/{owner}/{repo}/issues/42/dependencies/blocked_by' -F issue_id=<id of issue 41>` |
| `gh issue view 42 --json body --jq .body` | `gh api 'repos/{owner}/{repo}/issues/42' --jq .body` |
| `gh issue edit 42 --body-file issue.md` | `gh api -X PATCH 'repos/{owner}/{repo}/issues/42' -F body=@issue.md --silent` |
| `gh issue edit 42 --milestone "v1.2.0"` | `gh api -X PATCH 'repos/{owner}/{repo}/issues/42' -F milestone=<number of the milestone> --silent` |
| `gh issue list --milestone "v1.2.0"` | `gh api --paginate 'repos/{owner}/{repo}/issues?milestone=<number>&state=open' --jq 'map({number, title})'` |
| `gh issue close 42 --duplicate-of 41` | `gh api -X PATCH 'repos/{owner}/{repo}/issues/42' -f state=closed -f state_reason=duplicate -F duplicate_issue_id=<id of issue 41> --silent` |
| `gh issue close 42 --reason "not planned" --comment "..."` | `gh api 'repos/{owner}/{repo}/issues/42/comments' -F body=@comment.md --silent`, then `gh api -X PATCH 'repos/{owner}/{repo}/issues/42' -f state=closed -f state_reason=not_planned --silent` |

- An `id` is not the number of the issue. Get it with `gh api 'repos/{owner}/{repo}/issues/41' --jq .id`.
- Never leave out `duplicate_issue_id`. Without it, the issue closes with no link to the original, and there is no error.
- [milestones.md](milestones.md#commands) shows how to find the number of a milestone.

### Pull requests

| Instead of | Use |
|---|---|
| `gh pr create` | `gh api 'repos/{owner}/{repo}/pulls' -f title='...' -f head=<branch> -f base=main -F body=@pr.md --jq .number`. Add `-F draft=true` for a draft |
| Editing the title or description | `gh api -X PATCH 'repos/{owner}/{repo}/pulls/57' -f title='...' -F body=@pr.md --silent` |
| `gh pr view 57 --json state` | `gh api 'repos/{owner}/{repo}/pulls/57' --jq '{state, merged, draft, head: .head.sha}'` |
| `gh pr close 57 --comment "..."` | `gh api 'repos/{owner}/{repo}/issues/57/comments' -F body=@comment.md --silent`, then `gh api -X PATCH 'repos/{owner}/{repo}/pulls/57' -f state=closed --silent` |
| `gh pr update-branch 57` | `gh api -X PUT 'repos/{owner}/{repo}/pulls/57/update-branch'` |
| `gh pr merge 57`, only after a [clear yes](merging.md#an-agent-merges-after-a-clear-yes) | `gh api -X PUT 'repos/{owner}/{repo}/pulls/57/merge' -f merge_method=squash -f sha=<full-commit-id>` |

Read the result of the check on a commit like this. If there are several runs, the newest one counts, and this shows only that one:

```bash
gh api 'repos/{owner}/{repo}/commits/<full-commit-id>/check-runs' --jq '.check_runs | max_by(.check_suite.id) | [.name, .status, .conclusion] | @tsv'
```

Give the branch [our name](branches.md#names) before the first push. If the session's own instructions let it push only to a branch such as `claude/<name>`, keep that name.

After opening a pull request, always do two things:

1. **Send the description once more,** with the command for editing it. Claude Code puts a link to the session in the [closing line](../CONTRIBUTING.md#text-written-by-an-agent) when the pull request is opened, and this puts our line back. It also starts the check again, so the commit has two runs, and the newest one counts.
2. **Set the [status of the issue](issues.md#status) to `In review`,** or, for a draft, when you mark it as ready. GitHub does not do it for a pull request from a cloud session.

### Reviews

| To | Use |
|---|---|
| Read the comments on lines | `gh api --paginate 'repos/{owner}/{repo}/pulls/57/comments' --jq 'map({id, in_reply_to_id, path, line, body})'` |
| Read the comments on the main page | `gh api --paginate 'repos/{owner}/{repo}/issues/57/comments' --jq 'map({id, body})'` |
| Read submitted reviews, and see whether a "Request changes" is [still open](merging.md#ready-to-merge) | `gh api --paginate 'repos/{owner}/{repo}/pulls/57/reviews' --jq 'map({id, user: .user.login, state, body})'` |
| See which comments on lines are resolved | `gh api 'repos/{owner}/{repo}/pulls/57/ccr/review_threads'` |
| Comment on a line | `gh api 'repos/{owner}/{repo}/pulls/57/comments' -F body=@comment.md -f commit_id=<full-commit-id> -f path=<file> -F line=<line> -f side=RIGHT --jq .id` |
| Comment on the main page | `gh api 'repos/{owner}/{repo}/issues/57/comments' -F body=@comment.md --jq .id` |
| Reply to a comment on a line | `gh api 'repos/{owner}/{repo}/pulls/57/comments/<id>/replies' -F body=@reply.md --jq .id` |
| Resolve a comment | `gh api -X POST 'repos/{owner}/{repo}/pulls/57/ccr/comments/<id>/resolve'` |
| Mark a draft as ready | `gh api -X POST 'repos/{owner}/{repo}/pulls/57/ccr/ready_for_review'` |

To find every comment, use all three commands that read them. The addresses with `ccr` belong to Claude Code, not to GitHub. They exist only in a cloud session and can change. If one fails, ask the person to do that step on GitHub.

## What a cloud session cannot do

It cannot delete a branch on GitHub or create a tag. It must not fix a vulnerability in private: it probably cannot reach the private fork for the fix, which we have not tested, and a branch pushed from its own clone would show the problem to everyone. Do not look for a way around this. Tell the person in chat what is left, with the exact name of any branch or tag. The person does it, or asks an agent on a computer to.

| Step | Who does it |
|---|---|
| Deleting the branch after a merge | GitHub, because of the [repository settings](repository-settings.md#general-settings). Check that it is gone |
| Deleting a branch that was not merged | The person, or an agent on a computer. It [asks first](../AGENTS.md#when-to-ask) |
| [Releasing a version](releases.md#the-steps), which needs a tag. The [release tool](releases.md#the-release-tool) probably does not work there either, because it uses GitHub's GraphQL API. We have not tried it | An agent on a computer does the whole release |
| [Rolling production back](rollbacks.md) with a command of the host, for which it probably has no access. We have not tried it | The person on the website of the host, or an agent on a computer |
| Attaching a [picture](evidence.md#what-to-show) to a pull request. We have not tried it, but `gh pr` does not work there and we [found no other command](../docs/research/pull-requests/evidence-and-pictures.md) | Nobody has to. The agent shows the picture in chat, and says so under Verification |
| Fixing a vulnerability [in private](vulnerability-reports.md#fixing-it-in-private) | The person, or an agent on a computer |
| [Archiving the sessions](merging.md#archiving-the-sessions) | The person |

A cloud session [has no worktree](branches.md#one-worktree-for-each-branch), so skip the steps for it in the [clean-up](merging.md#cleaning-up).

**Why:** the network of a cloud session refuses GitHub's GraphQL API, which `gh pr` and `gh issue` need. The other files keep these commands because they are shorter, and most work happens on a computer. A separate file costs a second set of commands to keep correct, but only agents in the cloud have to read it. We tried the commands in a cloud session. See [agents/claude-code-cloud-sessions.md](../docs/research/agents/claude-code-cloud-sessions.md#github-commands-in-a-cloud-session).
