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
- Keep the whole subject within **72 characters**, including the type and scope. The pull request number that GitHub adds does not count, and neither do [backticks](#backticks).
- For a bug, say what was fixed. The issue title states the problem, so the two differ.
- Mark a [breaking change](version-numbers.md#breaking-changes) with `!` before the colon, such as `feat!: remove the old login page`.
- Do not add an issue number. Put `Closes #42` in the pull request description instead.

A [Git hook](../COMMANDS.md#git-hooks) checks the format of each commit message, and GitHub checks each pull request title. They cannot tell whether the words are exact, the verb is right, code has backticks or the type fits the change, so check those yourself. The hook also accepts subjects that Git writes for a merge or for `git commit --fixup`. It does not run for a `git revert` without a conflict, so change that subject to `revert: …` with `git commit --amend` before you push. After a conflict, finish the revert with `git commit` and such a subject, without `--amend`, which would change the commit before it.

### Backticks

Put backticks around code, and around names and values that must match exactly. This applies to commit subjects, pull request titles and [issue titles](issues.md#title).

| Use backticks for | Do not use them for |
|---|---|
| Commands and options: `mise run check`, `--title` | Tools and products: Git, GitHub Actions, Renovate |
| Files and folders: `AGENTS.md`, `conventions/` | Ordinary words: pull request, issue, commit |
| Functions, classes and variables: `parseDate()` | Words you only want to stress |
| Names and values of settings: `min_version`, `true` | The type and scope at the start of a commit subject |
| Branches: `main` | A version you only mention: version 1.2 |
| Other values that must match exactly, such as a status: `In progress` | |

- Backticks do not count towards the 72 characters, but the text between them does.
- In a shell, put a title or subject with backticks in single quotes. Inside double quotes, the shell runs the text between the backticks as a command:

  ```bash
  gh issue create --title 'Run `mise run check` on every pull request' --body-file issue.md --type Task
  ```

- If it also has an apostrophe, write it to a file first. Then use `--title "$(cat title.txt)"` with `gh`, or `git commit -F message.txt` with the whole commit message in the file.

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

Commit after each finished piece of work, when nothing is broken. There are three exceptions: [unfinished work](#unfinished-work), [a failing test for a bug](#a-failing-test-for-a-bug) and [the correction of a wrong test](tests.md#a-test-that-is-itself-wrong). In the body, say what was done and why, in one to three sentences. Do not list check results, except in a [progress note](#unfinished-work). They belong in CI and the pull request.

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
- Keep it in the last paragraph. GitHub can lose it anywhere else. See [pull-requests/merge-methods.md](../docs/research/pull-requests/merge-methods.md).
- [.claude/settings.json](../.claude/settings.json) makes Claude Code suggest this line. If you change the line, search the repository for the old one and change every copy.

### Pushed commits

Never amend or rebase a commit that has been pushed. Add a new commit instead. A review can then look only at what is new, and nobody needs to force push. The one exception is the [one commit](vulnerability-reports.md#one-commit-before-the-merge) for a vulnerability that is fixed in private.

### Unfinished work

If you have to stop partway, commit the work with `wip:` in place of the type and scope. The body is the **progress note**, from which a session that has not seen the conversation goes on. [agent-workflow.md](agent-workflow.md#stopping-with-unfinished-work) says when to write one. Leave out a part with nothing to say:

- **State:** what is done, and what comes next.
- **Checks:** which commands checked the work and with what result, and what has not been checked.
- **Doubts:** what is uncertain, and which [attempts failed](agent-workflow.md#failed-attempts).
- **Waiting:** which answer the work waits for, and from whom.

```text
wip: add the password reset page

Done: the page shows the form.
Next: save the new password, then test a link that is too old.

Checked: `mise run test` passes. Nobody has tried the page in a browser.
Tried: saving with the old `updateUser()` signs the person out. The
cause is a guess: it also deletes the session.
Waiting for: @account-name to choose the shortest password length.

Co-Authored-By: Claude <noreply@anthropic.com>
```

Do not list the changed files, because Git shows them. If you stop just after a finished piece of work, one `wip:` commit for both is enough. If there is nothing to commit, use `git commit --allow-empty`.

To continue, add a new commit. The `wip:` commit can stay, because only the pull request title reaches `main`.

Never use `wip` in a pull request title, because the title becomes the commit on `main`.

### A failing test for a bug

For a bug that a test can show, commit the test first, before the fix. Run it, and check that it fails because of the bug. Say in the body how it fails.

```text
test: check that a reset link expires

The test fails: a link that is two hours old still opens the page.
The next commit fixes this.

Co-Authored-By: Claude <noreply@anthropic.com>
```

Then fix the code in the next commit, without changing the test. If the test itself turns out to be wrong, follow [the rules for that](tests.md#a-test-that-is-itself-wrong). Push the two commits together, because the [check before a push](../COMMANDS.md#git-hooks) fails while the bug is there.

**Why:** checkpoint commits let a human follow what an agent is doing. After the merge, the pull request holds the full explanation, so nobody has to write a summary for `main`. The cost is that `git log` alone does not show the reason for a change. A test that never failed does not show that it catches the bug, so the failing test gets a commit of its own. Backticks show where a command or a name starts and ends. They do not count because GitHub's website hides them, although `git log` still shows them. See [version-control/commit-messages.md](../docs/research/version-control/commit-messages.md), [documents/backticks.md](../docs/research/documents/backticks.md) and [version-control/commit-message-and-title-checkers.md](../docs/research/version-control/commit-message-and-title-checkers.md). What others write in a progress note is in [agents/progress-notes-and-lasting-lessons.md](../docs/research/agents/progress-notes-and-lasting-lessons.md).
