# Merge methods

How squash, merge commits and rebase differ, what a squash commit message contains, and how to update a branch from `main`.

## What the sources say

| | Squash | Merge commit | Rebase and merge |
|---|---|---|---|
| Result on `main` | One new commit per pull request | Every original commit plus a merge commit | Every commit, with new identifiers |
| Signatures | GitHub signs the new commit | Originals stay as they were | Lost |
| Undoing a pull request | Revert one commit | Revert with `-m 1` | Revert each commit |
| Cherry-picking | One commit | Needs `-m` | Each commit |
| Linear history rule | Works | Does not work | Works |

- GitHub suggests squash when a pull request is one logical change, and merge commits when each commit matters on its own.
- After a squash, Git does not see the local branch as merged. A branch started from it can conflict with `main`.
- A repository can be limited to one merge method. One team reports that this works on a free private repository, and [our test](../repository-settings/github-free-private-repositories.md#what-we-observed) confirms it.
- A repository setting controls the squash commit message. Some projects lost `Co-Authored-By` lines after squashing, and one blames this setting.
- agent-skills takes the opposite view: keep clean, incremental commits instead of squashing.

**The squash commit message**

- GitHub's default uses the only commit's message, or the pull request title and a list of commits when there are several.
- `PR_TITLE` with `BLANK` uses the title alone. Of 1,976 squash commits in 18 public repositories set this way, 1,973 ended with the pull request number.
- GitHub adds everyone who wrote a commit in the pull request as a co-author. Co-authors named in the commits are usually kept too, including Claude, even when the body is blank.
- Two of two trailers outside the last paragraph of the commit message were lost. Another 14 were lost for reasons we could not confirm.
- Which name a co-author gets depends on who wrote the commits. We compared 229 merged pull requests whose commits named a Claude model as co-author. When a person was the author, GitHub kept the model name in all 166. When Claude was the author, it wrote only `Claude` in 62 of 63.
- `gh pr merge --squash` follows the setting unless `--subject` or `--body` is given. The person merging can still edit the message on GitHub.
- In one pull request merged in January 2024, the original commits and their bodies were still on its page after the branch was deleted.

**Updating a branch from `main`**

- `gh pr update-branch` adds a merge commit by default, and rebases only with `--rebase`.
- In our test, a branch updated with a merge could be pushed normally. A rebased branch was rejected without a force push. After a squash merge, `main` had one commit for the pull request.

## Limits of the evidence

- We found no study that compares merge methods.
- The effects on local branches were tested with plain Git in a temporary repository, not with GitHub's merge button.
- The lost `Co-Authored-By` lines were seen in a small sample of repositories.
- We found no documentation on whether GitHub keeps co-authors when the body is blank. This comes from real commits.
- We found no documentation on how GitHub chooses a co-author's name. GitHub does not show whether a merge used the website or `gh`, so we could not compare the two.
- We read in the source of `gh` that it sends no message of its own. We have not yet compared its commit with one made on the website.
- We found no promise from GitHub to keep the original commits of a squashed pull request for ever.

## Sources

Read on 2026-12-24 and 2026-12-25 by research subagents.

- [Pull request merges](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/about-pull-request-merges)
- [Merging a pull request](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/merging-a-pull-request)
- [About merge methods on GitHub](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/about-merge-methods-on-github)
- [Configuring commit squashing for pull requests](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/configuring-commit-squashing-for-pull-requests)
- [Repository settings in GitHub's API](https://docs.github.com/en/rest/repos/repos#update-a-repository)
- [Options for the default commit message](https://github.blog/changelog/2022-08-23-new-options-for-controlling-the-default-commit-message-when-merging-a-pull-request/)
- [Attribution when squashing commits](https://github.blog/changelog/2019-12-19-improved-attribution-when-squashing-commits/)
- [Source of `gh pr merge`](https://github.com/cli/cli/blob/trunk/pkg/cmd/pr/merge/http.go)
- [A Vite squash commit that keeps a Claude trailer](https://github.com/vitejs/vite/commit/073b941dd08ccbc0c4211bd43e5b3f6c2c47de76), [a TypeScript pull request that lost trailers](https://github.com/microsoft/TypeScript/pull/65901) and [a ruff pull request whose commits remain](https://github.com/astral-sh/ruff/pull/9581/commits)
- [About commit signature verification](https://docs.github.com/en/authentication/managing-commit-signature-verification/about-commit-signature-verification)
- [About protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)
- [git-revert](https://git-scm.com/docs/git-revert) and [git-cherry-pick](https://git-scm.com/docs/git-cherry-pick)
- [seobw-extension issue 75](https://github.com/seo-bandwagon/seobw-extension/issues/75), on squash only in a free private repository
- [Open Delivery Spec pull request 59](https://github.com/open-delivery-spec/spec/pull/59), on lost attribution lines
- [agent-skills: git workflow and versioning](https://github.com/addyosmani/agent-skills/blob/main/skills/git-workflow-and-versioning/SKILL.md)

## Used by

- The merge rules in [conventions/merging.md](../../../conventions/merging.md)
- The merge settings in [conventions/repository-settings.md](../../../conventions/repository-settings.md#general-settings)
- The co-author line in [conventions/commits.md](../../../conventions/commits.md#co-author-line)
- Updating a branch in [conventions/branches.md](../../../conventions/branches.md#updating-from-main)
