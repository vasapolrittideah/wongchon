# Branches

We use trunk-based development with short-lived branches.

- `main` is the one permanent branch that work goes into, always through a pull request. The repository of a Claude Code plugin can also have [`stable`](releases.md#a-claude-code-plugin), which holds only commits that have the tag of a release.
- Start every work branch from `main`, never from another work branch. Only a [release branch](releases.md#a-fix-to-an-older-version) starts from a tag, and the work for it starts from that branch.
- Use one branch for one task, worked on by one agent at a time.
- Merge a work branch within **two days** of creating it, including review time. If the work will not fit, split it into smaller tasks.
- Keep at most **three work branches** open in the repository at once. A project where several people work [may adjust this limit](../docs/principles.md#what-adopters-may-adjust). A branch that [fixes the check on `main`](merging.md#when-mise-run-check-fails-on-main) may go over it, because the others wait for that fix.
- Branches made by a bot, such as Renovate, do not count towards these two limits. Give each bot a limit of its own in its settings. For Renovate, it is [two open pull requests](../COMMANDS.md#updates-from-renovate), not counting security updates.

**Why:** small changes are easier to review and tend to conflict less. The two limits are starting values that the trial project will test. Bots are left out so that a waiting update never stops someone from starting work, and their own limit keeps updates from piling up. See [version-control/branch-strategies.md](../docs/research/version-control/branch-strategies.md) and [tooling/dependency-updaters.md](../docs/research/tooling/dependency-updaters.md).

## One worktree for each branch

An agent does all its work on a branch in a Git worktree of its own: a separate folder that has only that branch checked out. It creates or enters the worktree before it changes the first file.

An agent never changes files or switches branches in the main checkout, which is the folder that the repository was cloned into. A person or another session may be using it.

There are three exceptions:

- Work that changes no files in the repository, such as research or a review.
- A cloud session, which already has a clone of its own.
- A clone that the agent made for this one piece of work, such as that of the [private fork](vulnerability-reports.md#fixing-it-in-private) for a vulnerability.

A person may work in the main checkout. Subagents that help with the same issue use the same worktree, and [only one agent at a time](agent-workflow.md#working-with-subagents) changes files.

### Starting

1. See whether the branch is already checked out, with `git worktree list`. The first line is the main checkout, and the others are worktrees. If a worktree has the branch, go to step 3. If the main checkout has it, ask the person to switch that folder to another branch first.
2. Otherwise, create one from the root of the main checkout. Name the folder like the branch, without the prefix:

   ```bash
   git fetch origin main
   git worktree add --no-track -b feat/42-reset-password-link .claude/worktrees/42-reset-password-link origin/main
   ```

   If the branch already exists, here or on GitHub, fetch every branch and leave out the options and the starting point:

   ```bash
   git fetch origin
   git worktree add .claude/worktrees/42-reset-password-link feat/42-reset-password-link
   ```

   Work on a fix to an older version starts from its [release branch](releases.md#a-fix-to-an-older-version) instead of `origin/main`.
3. Enter it. In Claude Code, call the `EnterWorktree` tool with the folder as `path`. Without such a tool, run every command in that folder and edit only files in it. If its `AGENTS.md` differs from the one in the main checkout, read it, because your session may have started with the older one.
4. If the branch is already on GitHub, get its newest commits before you change anything, because the local branch can be older:

   ```bash
   git fetch origin
   git merge --ff-only origin/feat/42-reset-password-link
   ```

   If the second command stops because both sides have new commits, run it without `--ff-only`.

If a tool has already started the session in a new worktree, stay there. Check that it contains the latest `main`, and [rename the branch](#names-made-by-tools).

Keep the worktree until the pull request is merged, then [clean up](merging.md#cleaning-up).

### Files that Git ignores

A new worktree has none of the files that Git ignores, such as `.env` or installed packages. When the work needs one, provide it yourself, in this order:

1. **Run the command that makes it,** such as `mise run setup` for packages, or a copy of `.env.example` if its values are enough for the work.
2. **Otherwise copy it from the main checkout,** to the same place in your worktree. The first line of `git worktree list` shows that folder. In the clone of a private fork, that line shows only the clone. Use the main checkout of the repository itself there, and ask if you do not know where it is. Copy only the files that the work needs, and never show what is in them.
   - **Before you copy a file, find out whether it gives access to production,** [without showing a secret](risky-commands.md#finding-out-the-target). Look at the names of all its values and at every host. A file with a local database can still hold a key for real payments.
3. **Ask the person** if the main checkout does not have the file, if the file gives access to production, or if you cannot tell. Say which file it is, what it reaches, why the work needs it and every worktree that you want to copy it to, because a yes covers only those. After a yes, copy it in the same way. A cloud session has no main checkout, so it asks straight after step 1.

- **A missing file does not always cause an error.** The worktree is inside the main checkout, and tools such as Node.js, direnv and mise also search the folders above. They then use its `node_modules`, `.envrc` or `mise.local.toml` without a warning. If the project installs packages in its folder, run its setup in the worktree before you rely on a check. If the main checkout has such a file with settings, find out what it gives access to, as before a copy.
- **Never make a link** to a file or folder of another worktree. A change through the link also changes the original, and removing a worktree has deleted files behind a link.
- **Never commit the copy.** If the original needs a change too, such as a new variable, tell the person.
- **Worktrees share everything outside their folders,** such as a database, a port or a Docker volume, and a copied `.env` points to the same ones. Before a command that changes or deletes something there, [find out what it reaches](risky-commands.md#finding-out-the-target). If you did not make it yourself for this issue, make one that you can change freely, such as a database with a name of its own, or ask. Remove it in the [clean-up](merging.md#cleaning-up).

**Why:** two sessions in one folder share its files and its current branch, so one can overwrite the changes of the other or commit them to the wrong issue. Git does not prevent this. The commands start from the latest `main` and give the branch its final name, which Claude Code's own way of creating a worktree does not. See [agents/claude-code-worktrees.md](../docs/research/agents/claude-code-worktrees.md) and, on several agents in one folder, [agents/subagents-and-advice.md](../docs/research/agents/subagents-and-advice.md).

An agent copies an ignored file without asking, because a question each time would stop work that is safe, and Cursor, Codex and Conductor copy such files too. We do not use `.worktreeinclude`, because the documentation of Claude Code describes it only for worktrees that Claude Code creates itself. The cost is one more copy of each secret on the computer. We found no study that compares copying with other ways, so this is a guess that the trial project will test. See [version-control/ignored-files-in-worktrees.md](../docs/research/version-control/ignored-files-in-worktrees.md).

## Updating from `main`

The [ruleset on `main`](repository-settings.md#the-ruleset-on-main) lets a pull request be merged only if its branch contains the latest `main` and the check has passed on the result. After each merge, every other open branch is behind again.

GitHub does not enforce this in a private repository on its Free plan. [Follow the same steps by hand](repository-settings.md#without-a-ruleset) there, and do not merge a branch that is behind. The "Update branch" button is missing there by default, so the agent makes every update.

Update a branch when:

- everything else for [ready to merge](merging.md#ready-to-merge) is true: the agent updates it just before it tells the human that it is ready, or asks for a yes
- `main` has moved since then: the agent updates it again, or the human presses "Update branch" on GitHub
- it has a conflict
- it needs new code from `main`

Do not update it at other times, because each update starts the check again. Every update after a review needs a new approval.

- **After the first push,** use a merge commit. Never rebase, because that rewrites commits others have seen:

  ```bash
  gh pr update-branch 57
  ```

- **With a conflict,** merge `main` in your local copy instead, then fix and check the result before pushing. For a conflict in a [recorded value](quality-bar.md#a-value-that-must-not-get-worse), measure it again.
- **Before the first push,** you may rebase.
- Renovate rebases its own branches, and the [release tool](releases.md#the-release-tool) replaces the commit on its branch. The rule against rebasing is for people and agents.
- Keep the merge message that Git writes. It never reaches `main`, so it does not follow our commit format.

What GitHub checks before a merge is in [tooling/github-actions-and-required-checks.md](../docs/research/tooling/github-actions-and-required-checks.md), and how each way of updating a branch behaved is in [pull-requests/merge-methods.md](../docs/research/pull-requests/merge-methods.md).

### What the new commits made wrong

New commits on `main` can make something wrong that your own work says, and Git reports no conflict if the lines are different. So the agent that works on a branch looks for this at each update. It is not needed for the pull request of a bot or of a [release](releases.md#preparing). Do it before the update, in the worktree of the branch:

```bash
git fetch origin main
git log --oneline HEAD..origin/main
git diff -U0 --word-diff=porcelain HEAD...origin/main | grep '^-'
```

If the branch has already been updated, such as with the button on GitHub, put the ID of its last commit before the update in place of `HEAD`.

1. **If the second command prints nothing,** `main` has no new commits, and there is nothing to check.
2. **Otherwise choose the words to search for.** The third command prints only the words that the new commits removed or changed, below the name of each file. Take the names, numbers, commands, labels and headings from them that your work could mention. A commit that only adds something removes no words, so take the main words of a subject too if it is about the same thing as your work.
3. **Search for them in your own work:** the change, your issue and the description of the pull request. A number [can be inside a range or a list](pull-requests.md#searching-for-outdated-statements). Put your own numbers in place of `42` and `57`:

   ```bash
   export words='expiry_hours|#reset-links'
   git diff origin/main...HEAD | grep '^+' | grep -i -E "$words"
   for number in 42 57; do
     gh api "repos/{owner}/{repo}/issues/$number" --jq '.number as $n | (.title, (.body // "" | splits("\r?\n"))) | select(test(env.words; "i")) | "#\($n) \(.)"'
   done
   ```

4. **Correct what is wrong now.** If that would change what the work covers or what an acceptance criterion means, [ask first](../AGENTS.md#when-to-ask). The next [round](pull-requests.md#rounds) of the review covers the correction. If none is left, it is a [late fix](pull-requests.md#late-fixes).

**Why:** if one pull request moves a choice from Step 5.3 to Step 5.5 while another adds a sentence that names Step 5.3 for it, the wrong sentence reaches `main` without a conflict. Only the agent of the second one can correct it, because the first one is not merged yet when its agent searches, and [one agent at a time](#branches) works on a branch. We have not looked for a real case. Of the 125 pull requests merged by 2026-12-30, 27 were open while another one was merged. For these, the third command printed a median of about 480 characters, which we guess is 120 tokens, while the whole diff had about 28,800. We have not measured the search itself, or a project with much code. With its reasons, this section adds about 3,100 characters to this file, a guess of 780 tokens. That the check saves more than it costs is a guess that the trial project will test. It misses the same fact in other words, and nobody does it if a person presses "Update branch" and merges before the agent has looked. See [our test](../docs/research/pull-requests/code-review.md#what-we-observed).

## Names

Name a work branch `prefix/issue-number-short-description`, such as `feat/42-reset-password-link`. This follows the Conventional Branch format.

The prefix comes from the [issue type](issues.md#type):

| Issue type | Prefix |
|---|---|
| `Feature` | `feat/` |
| `Bug` | `fix/`, whether or not the bug is urgent |
| `Task` | `chore/` |

- Use only these three prefixes, in this short form.
- Use only lowercase letters, digits and single hyphens after the prefix. A dot is allowed inside a version number.
- The branch of a [release](releases.md#preparing) is `release-please--branches--main`, sometimes with the name of the package behind it, which the release tool names, or `chore/release-v1.2.0` for a release [by hand](releases.md#releasing-by-hand). A [release branch](releases.md#a-fix-to-an-older-version), such as `release/v1.4.3`, is not a work branch and is the only one with that prefix.
- If the work [does not need an issue](issues.md#when-an-issue-is-required), use `chore/` and leave the number out: `chore/correct-readme-typos`.

### Names made by tools

Some tools name the branch themselves, such as `worktree-<name>` or `claude/<name>`. An agent must rename such a branch before its first push:

```bash
git branch -m feat/42-reset-password-link
```

Bots such as Renovate, and cloud agents that push by themselves, may keep their own names.

**Why:** the prefix and number show what a branch is for and which issue explains it. One prefix for each issue type leaves nothing to decide. See [version-control/branch-names.md](../docs/research/version-control/branch-names.md).
