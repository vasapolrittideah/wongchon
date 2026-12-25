# Commits

There are two kinds of commit. Both use the same subject format.

| | Checkpoint commit | Squash commit |
|---|---|---|
| Where | On a work branch, inside a pull request | On `main` |
| Purpose | Shows the progress of the work | Permanent history, one commit per pull request |
| Subject | Written with the commit | The pull request title, with the pull request number that GitHub adds |
| Body | What was done and why | None, except the trailers that GitHub adds |

## Subject

Write `type(scope): description`, such as `docs(conventions): add branch name rules`. This follows the Conventional Commits format. These rules apply to every commit and every pull request title.

- Say exactly what changed, and leave only one way to read it. Do not claim more than the change does: `add issue, branch, commit and pull request rules`, not `add Git and GitHub rules`.
- Start the description with a verb that says what the commit does: `add`, not `added` or `adds`.
- Use lowercase after the colon, and no full stop at the end.
- Keep the whole subject within **72 characters**, including the type and scope. The pull request number that GitHub adds does not count.
- For a bug, say what was fixed. The issue title states the problem, so the two differ.
- Mark a breaking change with `!` before the colon, such as `feat!: remove the old login page`.
- Do not add an issue number. Put `Closes #42` in the pull request description instead.

### Type

| Type | Use it when the change |
|---|---|
| `feat` | Adds or changes something that people who use the product can see |
| `fix` | Fixes a bug |
| `docs` | Affects documents only |
| `refactor` | Improves code without adding a feature or fixing a bug, including making it faster |
| `test` | Adds or corrects tests only |
| `revert` | Undoes an earlier commit |
| `chore` | Is anything else, such as CI, dependencies or code formatting |

- **Pull request title:** look at the [issue type](issues.md#type) first. `Feature` is always `feat` and `Bug` is always `fix`, even when tests or documents change too. For `Task`, choose one of the other commit types. `revert` can go with any issue type.
- **Checkpoint commit:** choose the type from what that commit does. A `feat` pull request can hold `test` and `docs` commits.

### Scope

| Scope | Use it for |
|---|---|
| `conventions` | Git and GitHub rules: `conventions/`, `CONTRIBUTING.md`, `REVIEW.md`, issue and pull request templates, the checks that enforce these rules, and the research behind them |
| `agents` | Instructions for agents: `AGENTS.md` and `CLAUDE.md` |
| `roadmap` | The plan: `ROADMAP.md` |

- Use at most one scope. Choose it from the main purpose of the change, not from the number of files.
- Leave the scope out when none fits, such as for `README.md` or `GLOSSARY.md`, or when the change affects everything equally.
- Do not add a scope to this list without agreement.

## Checkpoint commits

Commit after each finished piece of work, when nothing is broken. In the body, say what was done and why, in one to three sentences. Do not list check results. They belong in CI and the pull request.

```text
feat: send the password reset email

Customers need the link before the reset page can be used. The link
expires after one hour, as agreed in the issue.

Co-Authored-By: Claude <noreply@anthropic.com>
```

### Co-author line

End every commit that an agent makes with exactly this line, as the last paragraph:

```text
Co-Authored-By: Claude <noreply@anthropic.com>
```

- Do not add a model name, even if a tool suggests one. GitHub can copy the name to `main` as it is written here.
- Keep it in the last paragraph. GitHub can lose it anywhere else.

### Pushed commits

Never amend or rebase a commit that has been pushed. Add a new commit instead. A review can then look only at what is new, and nobody needs to force push.

### Unfinished work

If you have to stop partway, commit the work with `wip:` in place of the type and scope. Say in the body what is missing or broken.

```text
wip: add the password reset page

The page shows the form but does not save the new password yet.
Stopped because the password rules are not agreed.

Co-Authored-By: Claude <noreply@anthropic.com>
```

To continue, add a new commit. The `wip:` commit can stay, because only the pull request title reaches `main`.

Never use `wip` in a pull request title, because the title becomes the commit on `main`.

**Why:** checkpoint commits let a human follow what an agent is doing. After the merge, the pull request holds the full explanation, so nobody has to write a summary for `main`. The cost is that `git log` alone does not show the reason for a change.
