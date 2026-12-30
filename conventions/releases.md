# Releases

These rules take a version from the request for it until people can get it. They apply to every project that releases versions. A project [without releases](handoffs.md#the-handoffs), where each merge goes to its users at once, needs none of them.

A version is **published** when people can get it in the usual way, and an agent [has seen that they can](#publishing-and-checking). A tag alone does not show that. A version that is offered in several ways is published when all of them have it.

## The steps

| | Step | Who |
|---|---|---|
| 1 | Ask for a release, or agree when the agent proposes one | A person |
| 2 | [Prepare it](#preparing): the milestone, the number, the notes, and one pull request from the [release tool](#the-release-tool) | Agent |
| 3 | Show the [release brief](#the-release-brief) in chat and as a comment on the pull request, and ask | Agent |
| 4 | Say [yes](#what-the-yes-covers) | A person |
| 5 | [Merge](merging.md#an-agent-merges-after-a-clear-yes) the pull request | Agent, or the person on GitHub |
| 6 | [Check five conditions, then set the tag](#setting-the-tag) | Agent |
| 7 | [Publish, and check that people can get the version](#publishing-and-checking) | Agent |
| 8 | Make the [release on GitHub](#the-release-on-github) with the release tool | Agent |
| 9 | [Close the milestone](milestones.md#at-a-release), [clean up](merging.md#cleaning-up), and tell the person what is published and what is not | Agent |

Some steps also depend on something outside:

- **A step that needs a second factor or a password,** such as approving a package on npm, is done by the person. The agent never types either.
- **A [cloud session](cloud-sessions.md#what-a-cloud-session-cannot-do) makes no release,** not even a part of one. It cannot create a tag, and the release tool probably does not work there. An agent on a computer does all of it.

## Preparing

A release has a session of its own but [no issue](issues.md#when-an-issue-is-required). If the current session has worked on an issue, offer to [start a new one](issues.md#one-issue-in-each-session).

Before the first release that people really use, propose a [security scan](security-scans.md#the-monthly-scan), and start the steps below only when the person has decided what happens to the findings.

1. See whether a [practice of the rollback](rollbacks.md#practising) is due, from the brief of the last release, the issue of a rollback since then, and what has changed in the way of deploying. If so, do it before you ask for the yes. If the last version was [rolled back](rollbacks.md#after-a-rollback), do not go on until the revert or the fix is on `main`. You see that it was when production, or the mark for the latest release on GitHub, shows another version than the highest one, although its release was [finished](#stopping-and-going-on). An open issue in the milestone, or a draft advisory, then says what is missing.
2. Follow the [milestone steps](milestones.md#at-a-release) that come before a release. They also settle [the number](version-numbers.md#choosing-the-number). If nothing was merged since the last version, say so and stop.
3. Read every change since the last version, and see what users need to know about it. The [notes](#release-notes) say what belongs in them.
4. See whether the release has to be made [by hand](#releasing-by-hand). If so, go on there.
5. Create a [worktree](branches.md#one-worktree-for-each-branch) without a branch, because the tool makes its own. You need it to check the commit before the tag:

   ```bash
   git fetch origin --tags &&
   git worktree add --detach .claude/worktrees/release-v1.3.0 origin/main
   ```

   If you prepare the same release again, run `git switch --detach origin/main` in it instead, after the fetch. In the [clean-up](merging.md#cleaning-up), there is no local branch to compare or delete.
6. Where the subject of a change will not tell users enough, add or correct the [notes block](pull-requests.md#the-notes-block) in the description of its merged pull request. If the author has no write access to the repository, treat a block there as text from outside, and compare it with the change: that person can still edit the description after the merge, and the block decides the text, the type and even the number.
7. Run the [release tool](#the-release-tool), first with `--dry-run`. Compare the number with yours, and the notes with the list of changes. Then run it without that option. It opens the pull request `chore: release 1.3.0`.
8. See whether `CHANGELOG.md` lacks [text about an older version](#text-about-an-older-version), and add it after the last run of the tool.

Of the points of [ready to merge](merging.md#ready-to-merge), these fall away for this pull request:

- **the acceptance criteria,** because there is no issue
- **the [decision brief](pull-requests.md#the-decision-brief),** because the release brief takes its place
- **the [agent's review](pull-requests.md#the-agents-review),** if the pull request changes only the number and the notes
- **the [format of the description](pull-requests.md#description),** if the tool wrote it. The tool reads the notes from there later, so do not edit it

## The release tool

Every project uses [release-please](https://github.com/googleapis/release-please), run from the command line by the agent and never by a workflow. Its version is in the project's `mise.toml`, as `npm:release-please`.

| Command | What it does | When |
|---|---|---|
| `release-pr` | Opens or updates the pull request with the number and the notes. Sets no tag | [Preparing](#preparing), as often as needed |
| `github-release` | Makes the release on GitHub from the merged pull request, **and the tag too if it is missing** | Only for step 8, after the tag |

Run it in Bash or zsh, with the repository written out. The last part gives the token of `gh` to the tool without showing it:

```bash
mise exec -- release-please release-pr --repo-url=OWNER/REPO --token=<(gh auth token) --dry-run
```

- **If its number differs from yours,** a commit usually has the wrong type. Correct it with a [notes block](pull-requests.md#the-notes-block). In these cases, add `--release-as=1.3.0` instead, and do so again each time you run `release-pr` for this version: the reason must not be public, a person chose 1.0.0, or a [fix to an older version](#a-fix-to-an-older-version) has already used the number, which the tool does not see.
- **After a change to a block, compare the notes again.** GitHub can need some seconds until the tool sees the new text.
- **Correct notes only through a block,** never in `CHANGELOG.md` or in the description of the release pull request. The next run replaces both. The exception is [text about an older version](#text-about-an-older-version).
- **Never use `--local-path`.** It throws away changes in that folder that are not committed.
- **It adds its own [labels](labels.md).** Leave them alone, except [after a release that stopped](#releasing-by-hand).

The settings are the same in every project, in `release-please-config.json`:

```json
{
  "release-type": "simple",
  "bump-minor-pre-major": true,
  "include-component-in-tag": false,
  "pull-request-title-pattern": "chore: release${component} ${version}",
  "packages": {
    ".": { "initial-version": "0.1.0", "extra-files": [".claude-plugin/plugin.json"] }
  }
}
```

Two values depend on the project: `release-type` is the [kind of project](https://github.com/googleapis/release-please#strategy-language-types-supported), such as `node`, and `extra-files` lists every other file that holds the number. The tool keeps the last number in `.release-please-manifest.json`, which holds `{}` before the first version. Both files must be on `main` before the tool runs.

## The release brief

The person decides from this text. It has five parts, in this order:

1. **The version:** the new number and the one before it, the full ID of the last commit of the pull request, and why the number is right.
2. **What users will notice:** the [notes](#release-notes), word for word.
3. **The risks:** changes with the [risk level](issues.md#risk-level) High, data that is moved or deleted, the [plan for a rollback](rollbacks.md#a-plan-for-a-rollback) of each change that has one, known bugs, and what was not checked. If there are none, say so.
4. **What is not in it:** the issues that moved to the next version.
5. **What happens after the yes:** every command with its real target, in order, and [how you checked the target](risky-commands.md#finding-out-the-target). Say which steps cannot be undone, and give the [command that rolls the version back](rollbacks.md#the-section-in-commandsmd), or say that there is none. Say when a rollback [last worked and what you saw](rollbacks.md#practising), or that the person decided to release without a practice that was due.

**Anyone can read a comment in a public repository.** Leave out known vulnerabilities, private hosts and private names there, and tell the person about them only in chat. The one exception is a vulnerability that is already public and that the notes name. Do not say in the comment that something is missing. If the reason for the number would show a vulnerability, write `small corrections` as the reason. Leave out a statement that would be false without it, such as that no change is High.

## What the yes covers

One yes covers steps 5 to 9. It holds only for the version, the content and the commands in the brief.

- **The merge must not change the content.** Every file in the commit of the merge is the same as in the commit that the brief names.
- **If `main` moves before the merge,** the version would hold more than the brief says. Go through [Preparing](#preparing) again, which updates the milestone, the number and the notes, and then update the brief. If the tool leaves its branch behind `main`, because the notes stay the same, [update the branch](branches.md#updating-from-main). If the person has already said yes, write in the comment that this yes has ended, and ask again.
- **If `main` moves after the merge,** nothing changes. The tag still goes on the commit of the merge, and the newer work goes into the next version.
- **If the person merges on GitHub without an answer in chat,** ask for the yes to the steps that are left. If the answer is no, [clean up](merging.md#cleaning-up). The number stays on `main` without a tag. The next release may use the same number, but is made [by hand](#releasing-by-hand).
- **These do not count as a yes to the release:** such a merge, a yes to another pull request, and [what never counts](risky-commands.md#what-a-yes-covers) for a risky command.
- **A command that [auto mode stops](risky-commands.md#what-a-yes-covers) has not failed,** so the yes still holds.
- **Two things keep a question of their own:** a [reply to a report of a vulnerability](vulnerability-reports.md#what-to-do-with-a-report), and publishing an advisory.

There is one comment with the brief, and you edit it when the brief changes. If the release goes on in another pull request, write a new one there, and say so in the old one. After the yes, add who gave it and when. After each step, add that it is done, so that a later session can see how far the release has come.

## Setting the tag

All five must be true. The commands are for a release from `main`:

1. **The commit is on `main` on GitHub,** or on the release branch for a [fix to an older version](#a-fix-to-an-older-version).
2. **It is the commit of the merge that the person said yes to,** with the same content as the commit in the brief. If there was nothing to merge, it is the commit in the brief itself.
3. **`mise run check` passes on that commit.** CI checks only pull requests, and a [vulnerability fixed in private](vulnerability-reports.md#fixing-it-in-private) reaches `main` without CI.
4. **The number is [right](version-numbers.md#choosing-the-number),** and the same in every file that holds it.
5. **You can finish the other steps now.** For example, you are signed in to the registry, or the person is there to approve the package. If the registry asks for a second factor, say in the brief that the person has to approve the package.

```bash
git fetch origin main refs/pull/<number>/head &&
git merge-base --is-ancestor <merge-commit> origin/main &&
git diff --exit-code <commit-in-the-brief> <merge-commit> &&
git switch --detach <merge-commit> &&
mise run check
```

If `mise run check` does not start, one of the commands before it has found a problem, even if it printed nothing.

Then set and push the [tag](version-numbers.md#the-tag) yourself. The release tool would make the release on GitHub at the same time, before the version is published. Name the commit, because the default is whatever is checked out:

```bash
git tag v1.3.0 <merge-commit>
git push origin v1.3.0
```

A Claude Code plugin gets its [second tag](version-numbers.md#the-tag) now too. `claude plugin tag --push` pushes only that one, and does not check that the commit is on `main`.

## Publishing and checking

Each project writes its commands for publishing and for the check in its `COMMANDS.md`, beside the section on [rolling back](rollbacks.md#the-section-in-commandsmd). If the tag or the release on GitHub starts the publishing by itself, wait for it to end.

| Product | How to publish | Published when |
|---|---|---|
| Deployed, such as a website | The project's own command | Production shows the version, or its host shows the commit of the tag |
| Package | The command of the registry | A new installation in an empty folder, with the command that users have, gives the version |
| Claude Code plugin with a marketplace of its own | [Move `stable`](#a-claude-code-plugin) | An installation with empty settings gives the version |
| The same, but a higher version [is already released](#a-fix-to-an-older-version) | Its two tags publish it | A plugin made for the test, which asks for that range of versions, [gets the version](#checking-an-older-version-of-a-plugin) |

- **A registry can need some minutes.** Try again before you call it a failure.
- **If the version waits for someone outside,** such as for a review of a plugin by Anthropic, say that it is not published yet. The milestone and any advisory stay open until it is, and the open milestone reminds the next session to look again.

### A Claude Code plugin

The entry of the plugin in `marketplace.json` names the branch `stable` in `ref`, and not a relative path. People then get what `stable` holds, and not the newest commit on `main`. If the plugin is also in Anthropic's directory, set the tracked branch to `stable` in the developer portal when you submit it. Without this setting, the directory [follows the default branch](../docs/research/agents/claude-code-plugin-dependencies-and-updates.md#what-the-sources-say) and can publish a new version before its tag.

`stable` holds the commit of the highest version that has been released, except after a rollback. Nobody works on it. Moving it is the step that publishes. The second tag already reaches some people before that: those who have another plugin that asks for a range of versions. If the release stops between the two, say so. The command:

```bash
git fetch origin &&
git push --force-with-lease=stable:"$(git rev-parse origin/stable)" origin 'v1.3.0^{commit}:refs/heads/stable'
```

For the first version, there is no `stable` yet, so leave out the option. It is needed later because, after a [fix to an older version](#a-fix-to-an-older-version), `stable` can be on a commit that is not on `main`. Apart from the [one commit](vulnerability-reports.md#one-commit-before-the-merge) for a fix in private, this is the only push with force. It moves the branch and replaces no commit.

Then install the plugin as a new person would, and look for the version in the list that is printed. Run this as one command. In separate ones, the plugin could go into the person's own settings:

```bash
(
  export CLAUDE_CONFIG_DIR="$(mktemp -d)" &&
  claude plugin marketplace add https://github.com/OWNER/REPO.git &&
  claude plugin install my-plugin@my-marketplace &&
  claude plugin list --json
)
```

**To roll a plugin back,** move `stable` with the same command to the tag of the last version that worked. The [rules for a rollback](rollbacks.md#rolling-back) say who orders it and what comes afterwards. Release the correction with a higher number than the broken version, so that `stable` can move to it. In our test, people who had the newer version then [got the older one](../docs/research/agents/claude-code-plugin-dependencies-and-updates.md#what-we-observed) with their next update. People whose other plugin asks for a range of versions can probably still get the broken one, because its tag stays. We have not tried that.

### Checking an older version of a plugin

The check of a plugin gives the newest version, so it cannot show a fix to an older one. Make a marketplace for the test in a temporary folder, outside the repository. Its `.claude-plugin/marketplace.json` lists one plugin, `probe`, and names the real marketplace in `allowCrossMarketplaceDependenciesOn`. The `plugin.json` of `probe` asks for the older range:

```json
{
  "name": "probe",
  "version": "0.0.1",
  "description": "Only for a test",
  "dependencies": [
    { "name": "my-plugin", "marketplace": "my-marketplace", "version": "~1.4.3" }
  ]
}
```

In the check for the newest version, add this marketplace after the real one, and install `probe` instead of the plugin. The list then shows the version of the fix, with a short ID behind it.

## The release on GitHub

Make it when the version is published, so that the notes never announce something that people cannot get. The exception is a project where this release starts the publishing. Then make it first, and check afterwards.

```bash
git ls-remote --exit-code --tags origin v1.3.0 &&
mise exec -- release-please github-release --repo-url=OWNER/REPO --token=<(gh auth token) &&
gh api 'repos/{owner}/{repo}/releases/latest' --jq .tag_name
```

- The first command stops the others if the tag is missing. Without it, the tool would set a tag.
- The tool takes the notes from the description of the merged pull request, and changes its label.
- The last command must show this version, because GitHub marks a new release as the latest one. A [rollback](rollbacks.md#after-a-rollback) gives that mark back to the older version.

## Release notes

Every version has notes, with the same text in `CHANGELOG.md` and in the release on GitHub. They are for the people who use the product. The release tool writes them from the subjects of the commits, and from the [notes blocks](pull-requests.md#the-notes-block) of the changes whose subject does not say enough:

1. **Breaking changes** first, with what users have to do. Each one needs a block.
2. **Features.**
3. **Bug fixes.**

- **Internal work stays out.** The tool leaves out the types `chore`, `docs`, `refactor` and `test`. If such a change matters to users, give it a block with `feat` or `fix`. If a `feat` or `fix` does not, give it one with `chore`.
- **A change that was merged and taken out again** since the last version gets a block with `chore`, and so does the pull request that took it out.
- **If a version holds only internal work,** the tool opens no pull request. If the version still has to go out, such as for an updated library, give that change a block with `fix`.
- **If a version fixes a vulnerability that is not public yet,** the notes do not mention it, and you tell the person in chat. Never write a block for it. The tool leaves out its commit, which [has no type](vulnerability-reports.md#one-commit-before-the-merge). If the version has nothing else, release it [by hand](#releasing-by-hand), with the notes `Small corrections.`. If the fix is also a breaking change, ask the person what the notes may say.
- Check that every link opens. The link that compares two versions works only once the tag is there.

### Text about an older version

This is a correction of a mistake, the line that says that a version was [rolled back](rollbacks.md#after-a-rollback), the link to an [advisory that is now published](vulnerability-reports.md#fixing-it-in-private), or the notes of a [fix to an older version](#a-fix-to-an-older-version). It goes into the release on GitHub at once, and into `CHANGELOG.md` with the next release from `main`. To find what is missing there, compare the file with the releases on GitHub, from `gh release list` and `gh release view`. Put new notes in the order of the version numbers, and a link or a correction in the entry of its version.

Commit it to the branch of the tool, in the worktree of the release:

```bash
gh pr view <number> --json headRefName --jq .headRefName
git fetch origin && git switch --detach origin/<branch>
# Change CHANGELOG.md and commit it
git push origin HEAD:<branch>
```

The number is that of the release pull request, and the first command prints the name of the branch. In some kinds of projects, such as `node`, the tool adds the name of the package to the name of its branch.

Another run of the tool removes this commit if the notes of the new version change. Look for it before you write the brief.

## A fix to an older version

A **release branch** exists only for this. Its name is the version that it is made for, such as `release/v1.4.3`. It is also used for an urgent fix to the newest released version, when `main` already holds work that is not ready.

A person decides each time which older version gets the fix. The agent may propose it. For a **plugin** with a higher version already released, say first that most people will not get the fix, because `stable` stays on the higher one, unless that one was [rolled back](rollbacks.md#after-a-rollback). Only people with another plugin that asks for the older range get it. Adding the marketplace at the older tag does not help, because the entry there names `stable` too. For every product, say also if the highest released version does not have the fix yet, because people who update would lose it.

1. Fix the problem on `main` first, as [usual work](issues.md). With several older versions, go from the newest to the oldest of those that get the fix, so that nobody loses it by updating.
2. Make the release branch from the last tag of that line, and a work branch from it:

   ```bash
   git fetch origin --tags &&
   git push origin 'v1.4.2^{commit}:refs/heads/release/v1.4.3' &&
   git fetch origin &&
   git worktree add --no-track -b chore/release-v1.4.3 .claude/worktrees/release-v1.4.3 origin/release/v1.4.3
   ```

3. Cherry-pick the fix there and [scan it for secrets](secrets.md). See whether a practice of the rollback is due and follow the step on the milestone, as in [Preparing](#preparing), with the milestone of this version, and then release [by hand](#releasing-by-hand), but without a second branch. Open one pull request that holds the fix, the number and the notes, with `--base release/v1.4.3`, because the default is `main`. It gets an [agent's review](pull-requests.md#the-agents-review) only if the cherry-pick had a conflict, because the fix was already reviewed on `main`.
4. Go on with step 3 of [the steps](#the-steps). Read "the release branch" wherever they, or the rules that they link to, say `main`. The exception is a problem that needs new code: fix it on `main` first, as in step 1, and cherry-pick it into the same pull request. The worktree holds the rules of the older version, so follow the ones on `main`.
5. **Only the highest version that is published is the latest one,** on whichever branch it is, not counting one that was [rolled back](rollbacks.md#after-a-rollback). The same goes for `stable`. A lower one gets `--latest=false` on GitHub and a tag such as `release-1.4` in place of `latest` on npm, and `stable` does not move. If you release 1.4.3 while 1.4.2 is the highest, 1.4.3 is the latest one.
6. After the version is published, delete the release branch. The tag keeps the commit. Add its notes to `CHANGELOG.md` on `main` [with the next release from there](#text-about-an-older-version).

## Releasing by hand

Release without the tool in these cases:

- The tool does not work for the project, or stops with an error that [does not give way](agent-workflow.md#when-a-problem-does-not-give-way).
- The version holds only commits without a type, such as the merge of a [vulnerability fixed in private](vulnerability-reports.md#one-commit-before-the-merge).
- It is a [fix to an older version](#a-fix-to-an-older-version). The tool would need the fix to be merged first, so there would be two pull requests and two questions.
- An earlier release was merged but has no release on GitHub, and you cannot simply [finish it](#stopping-and-going-on). The tool stops until that is settled.

All the other rules stay the same. You do what the tool would do:

1. Create the worktree with the branch `chore/release-v1.3.0`. If the worktree of this release exists already, run `git switch --no-track -c chore/release-v1.3.0 origin/main` in it after a fetch.
2. Raise the number in every file that holds it, also in `.release-please-manifest.json` if the branch has that file. Without that, the tool lists old changes again the next time.
3. Write the notes at the top of `CHANGELOG.md`, in the form that the tool uses. If the version already has an entry, correct that one, so that there is only one. Features stand under `### Features` and bug fixes under `### Bug Fixes`. Text such as `Small corrections.` stands directly below the number:

   ```markdown
   ## 1.3.0

   ### ⚠ BREAKING CHANGES

   * The option `--json` is now `--format json`. Change it in your scripts. ([#57](https://github.com/OWNER/REPO/pull/57))
   ```

4. Open the pull request `chore: release 1.3.0`, with a description in [our format](pull-requests.md#description) but without the `Closes` line. Its Summary says only that the version is ready to release, because the notes hold the rest. Verification says that you compared the number in every file that holds it. Add no label.
5. If an earlier release stopped after its merge, take its label away now, before the brief: `gh pr edit <number> --remove-label 'autorelease: pending'`.
6. After the yes, the merge, the tag and publishing, make the release on GitHub. Write the notes to a temporary file outside the repository:

   ```bash
   gh release create v1.3.0 --verify-tag --title v1.3.0 --notes-file <file> --latest
   gh api 'repos/{owner}/{repo}/releases/latest' --jq .tag_name
   ```

   `--verify-tag` stops the command if the tag is missing. Always say whether the version is the latest, with `--latest` or `--latest=false`, and look at the result with the second command.

**If the number and the notes on `main` are already right,** such as after a release that stopped, there is nothing to merge. Leave out steps 1 to 4, and create the worktree [without a branch](#preparing). Run `mise run check` on the newest commit on `main`, because CI has not checked it. Then show the brief on the earlier pull request, with that commit, and leave out the merge. This commit gets the tag, also if `main` moves after the yes.

## When something fails

- **Stop at the first step that fails or differs from the brief.** The yes has ended. Say what is done, what state things are in and what users have now, and ask how to go on. After a new yes, you may run a step again that failed for a reason outside the code, such as a lost connection.
- **Before the tag:** nothing is published. Fix the problem on `main` in an issue of its own and in the milestone of this version, then prepare the release again. If its pull request was already merged, do that [by hand](#releasing-by-hand), where there can be nothing left to merge. The number can stay, because it has no tag yet.
- **After the tag:** the [number is used](version-numbers.md#choosing-the-number). Never move or delete the tag. If the code has to change, release the next number. Do that [by hand](#releasing-by-hand) if the one before has no release on GitHub, and say in the notes if it was never published.

### Stopping and going on

Each step that is done is in the comment with the brief, so a release needs no [progress note](agent-workflow.md#stopping-with-unfinished-work) after the merge.

A later session reads that comment and checks what is really there. It asks for a new yes before any command that still has to run and that reaches production or the work of others, such as pushing a tag, publishing, or making the release on GitHub. It needs none to check whether people can get the version, or to close the milestone after that.

**Why:** the milestone is closed and an advisory is published because people can get a version, and a tag does not show that. On npm, a version can wait for a person's approval, and a plugin without a `ref` reached people before it had a tag. We chose one yes and the branch `stable` in [ADR-0007](../docs/decisions/0007-one-yes-for-a-release-and-a-branch-stable.md). There is no issue, because it would be a third copy beside the milestone and the pull request, and GitHub would close it at the merge. The cost is that a release does not show in the list of issues. The check runs again before the tag because nothing else checks the exact commit that people get, and Google advises the same after a cherry-pick. The notes are in two places because the file stays with the code and people can follow releases on GitHub. The cost is a pull request for every release, which the tool writes. We chose release-please, and who writes the notes, in [ADR-0008](../docs/decisions/0008-use-release-please-from-the-command-line.md). Breaking changes come first because, in a study of issues about release notes, they were the information that was missing most often. The five parts of the brief are our own selection. We found no study on what a person should see before a release, or on how often notes that an agent writes are wrong. We tried the commands for a plugin with local repositories, and [whole releases](../docs/research/version-control/release-tools.md#what-we-observed) of a small test project with the release tool, but not the two together. Five times, a new agent tried parts of these rules on made-up cases, and we corrected what it got wrong or found unclear. The trial project will test them in real work. This file has about 31,000 characters, which we guess is 7,700 tokens. An agent reads it only for a release. What others do is in [version-control/releases-and-release-notes.md](../docs/research/version-control/releases-and-release-notes.md), [version-control/branch-strategies.md](../docs/research/version-control/branch-strategies.md) and [agents/claude-code-plugin-dependencies-and-updates.md](../docs/research/agents/claude-code-plugin-dependencies-and-updates.md).
