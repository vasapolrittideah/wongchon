# Branch names

The limits that Git and GitHub set on branch names, the formats that others use, the names that tools choose by themselves, and ways to enforce a format.

## What the sources say

**Limits set by Git and GitHub**

- Git forbids spaces and several symbols in a branch name, and a name cannot start with a hyphen.
- A branch named `feature` blocks every branch named `feature/...`. We tested this.
- Names that differ only in case cause problems on macOS and Windows. Microsoft advises lowercase only.
- GitHub advises starting a name with a letter "to avoid confusion". It rejects names that look like a full commit ID.

**Formats**

| Source | Format |
|---|---|
| Conventional Branch 1.1.0 | `type/description`, with the ticket number recommended |
| GitHub, from an issue | Issue number and title |
| GitLab, from an issue | Issue number and title |
| Microsoft playbook | Example with an alias, a type and a number |
| trunkbaseddevelopment.com | No rule |

- Conventional Branch accepts `feature` or `feat`, `bugfix` or `fix`, `hotfix`, `release` and `chore`. It also accepts prefixes for AI agents, but advises an agent to choose the prefix from the work, not from its own name.
- It describes `chore` as work outside the code, such as documents and dependencies. It does not say where refactoring or research belongs.
- DeepSource argues against a prefix, because the issue tracker already holds the category.

**Urgent fixes**

- Conventional Branch uses `hotfix` for urgent fixes but does not define urgent. The other sources we read use different tests, and none says who decides.
- Microsoft and trunkbaseddevelopment.com fix the problem on the main branch first and do not skip review or testing.

**Links to issues**

- GitHub's documentation describes links made by closing keywords, by hand, or by creating the branch from the issue. It does not mention a number in the branch name.
- `gh issue develop 42 --name <name>` creates a linked branch with a name we choose.

**Names made by tools**

| Tool | Default | Can it be changed? |
|---|---|---|
| Claude Code worktrees | `worktree-<name>` | We found no setting. A hook can replace how the worktree is created |
| Claude desktop | `claude/`, according to users | Yes |
| Claude GitHub Action | `claude/...` | Yes |
| Copilot cloud agent | `copilot/` | We found no setting |
| Cursor cloud agent | `cursor/` | One fixed prefix for all work |
| Renovate | `renovate/` | Yes |
| Dependabot | `dependabot/...` | Yes |

`git branch -m` renames a branch that is checked out in a worktree. We tested this with a worktree made by Git, not by Claude Code.

**Enforcement**

- GitHub's rule for branch name patterns needs an Enterprise plan. Rulesets on a private repository need a paid plan.
- A pre-push hook works on any plan but can be skipped. A CI check runs only after the push.
- commit-check can check names against Conventional Branch. Its default list accepts more prefixes than the specification, and the list can be changed.

## Limits of the evidence

- We found no study that links the format of branch names to results. The formats are opinions or tool behaviour.
- That a number in the name links nothing on GitHub is our reading of the documentation, which does not mention it. We did not test it.
- Some tool defaults come from user reports or forum posts, not documentation.
- The severity pages of GitLab and Atlassian could not be read.

## Sources

Read on 2026-12-25 by research subagents.

- Limits: [git check-ref-format](https://git-scm.com/docs/git-check-ref-format), [GitHub on special characters](https://docs.github.com/en/get-started/using-git/dealing-with-special-characters-in-branch-and-tag-names) and [Microsoft on case](https://learn.microsoft.com/en-us/azure/devops/repos/git/case-sensitivity)
- Formats: [Conventional Branch](https://conventionalbranch.org/), [GitLab](https://docs.gitlab.com/user/project/repository/branches/), [Microsoft playbook](https://microsoft.github.io/code-with-engineering-playbook/source-control/naming-branches/), [Short-Lived Feature Branches](https://trunkbaseddevelopment.com/short-lived-feature-branches/) and [DeepSource](https://deepsource.com/blog/git-branch-naming-conventions)
- Urgent fixes: [Git flow](https://nvie.com/posts/a-successful-git-branching-model/), [Branch for release](https://trunkbaseddevelopment.com/branch-for-release/), [Microsoft DevOps](https://learn.microsoft.com/en-us/devops/develop/how-microsoft-develops-devops) and [Google SRE on incidents](https://sre.google/sre-book/managing-incidents/)
- Links to issues: [creating a branch for an issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-a-branch-for-an-issue), [linking a pull request to an issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue) and [source of `gh issue develop`](https://github.com/cli/cli/blob/trunk/pkg/cmd/issue/develop/develop.go)
- Claude: [worktrees](https://code.claude.com/docs/en/worktrees), [desktop](https://code.claude.com/docs/en/desktop), [user report on the desktop prefix](https://github.com/anthropics/claude-code/issues/76376) and [GitHub Action](https://github.com/anthropics/claude-code-action/blob/main/action.yml)
- Other tools: [Copilot](https://docs.github.com/en/copilot/responsible-use/copilot-cloud-agent), [Cursor staff post](https://forum.cursor.com/t/cloud-agent-custom-branch-prefix-feat-fix-instead-of-cursor-and-commit-author-attribution/163698), [Renovate](https://docs.renovatebot.com/configuration-options/) and [Dependabot](https://docs.github.com/en/code-security/dependabot/working-with-dependabot/dependabot-options-reference)
- Enforcement: [rules for rulesets](https://docs.github.com/en/enterprise-cloud@latest/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets), [about rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets), [Conventional Branch on enforcement](https://conventionalbranch.org/enforce/), [git push](https://git-scm.com/docs/git-push) and [commit-check](https://github.com/commit-check/commit-check)

## Used by

- The name rules in [conventions/branches.md](../../../conventions/branches.md)
- The note on branch name checks for step 5.2 in [ROADMAP.md](../../../ROADMAP.md)
