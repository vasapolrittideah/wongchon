# Security scans

A security scan looks for vulnerabilities in the whole project, also in code that nobody is changing. A [review](../REVIEW.md#security) looks only at one change, so a problem that is already on `main` can stay unnoticed. These rules are for every project, also for one with only one person.

## What is scanned

| What | Tool | When |
|---|---|---|
| The project's own code, with its scripts and workflows | The [Claude Security plugin](https://code.claude.com/docs/en/claude-security) for Claude Code | [Once a month](#the-monthly-scan) if the code has changed, and before the first release that people really use |
| GitHub Actions that are pinned to a commit ID | [zizmor](https://github.com/zizmorcore/zizmor), with a network | [Once a week](#the-weekly-check-of-actions) |

The scan adds to these and replaces none of them:

- **Dependabot alerts and Renovate** cover known vulnerabilities in packages. Dependabot alerts [leave out actions](repository-settings.md#dependabot-alerts-and-renovate) that are pinned to a commit ID.
- **betterleaks** covers [secrets](secrets.md) in every commit of a pull request.
- **The review** covers each change before the merge.

**Nothing scans** the tools in `mise.toml`, container images, or packages that Dependabot does not support. They get fixes only as ordinary updates, which do not say that they are about security. Tell the person this if the project publishes a container image.

## The first scan

A person starts the first scan of a project, because nobody knows before what it will cost there. An agent prepares it:

1. **Ask for a yes** to install the plugin, and to turn on Dynamic workflows if they are off, as they are by default on a Pro plan. Say that a scan uses the quota of the person's plan, with the [numbers that we measured](#what-a-scan-costs).
2. **Create the folder for all scans,** from the root of the main checkout. It belongs to no issue and stays:

   ```bash
   git fetch origin main
   git worktree add --detach .claude/worktrees/security-scan origin/main
   ```

3. **Ask the person to open Claude Code in that folder** and to type this:

   ```text
   /claude-security scan the whole codebase at medium. I accept its time and token cost.
   ```

4. [Check that it ran](#checking-that-a-scan-ran), and [go through the findings](#what-to-do-with-the-findings).
5. **Tell the person what it cost:** the time, and how far the limits of the plan have moved. If that is too much for every month, propose to scan one part of the code at a time, or to use the effort `low`, which uses fewer agents and may find less.
6. **Propose the monthly scan,** and set it up only after a yes.

## The monthly scan

A scheduled task in Claude Code's desktop app starts it, on the computer of one person and in the folder for all scans. The schedule is Custom, such as `0 10 1 * *` for the first day of each month. The task needs a permission mode in which it does not wait for answers, such as auto mode. Its text says to follow this file and that the person accepts the time and the tokens.

1. **See what the last scan covered.** Run this in the folder:

   ```bash
   git fetch origin main
   grep -E '"(generated_at|mode|commit|status)":' "$(ls CLAUDE-SECURITY-*/CLAUDE-SECURITY-REVISION-*.json | tail -1)"
   git diff --name-only <commit of the last scan> origin/main -- . ':(exclude)*.md'
   ```

2. **If the last command prints nothing,** no file except Markdown has changed. Skip this month.
3. **Otherwise bring the folder up to date** with `git checkout --detach origin/main`, and scan with the same words as the first time.
4. [Check that it ran](#checking-that-a-scan-ran), and [go through the findings](#what-to-do-with-the-findings).

- **Never scan the code in GitHub Actions or another CI.** In a public repository, everyone could read the result. In a private one, the plugin would need an API key that costs extra, and the reports would not stay together.
- **Never delete the folder.** The plugin compares each scan with the last report there. The rules for [cleaning up](merging.md#cleaning-up) do not cover it.
- **If the computer was off,** the app makes up for a run that it missed in the last seven days. If step 1 shows that a month was left out although the code had changed, tell the person.
- **If you scan one part at a time,** name the part in the request, and compare it with the last scan of that same part.
- **Before the first release that people really use,** scan the commit that will be released, and settle the findings with the person first. An earlier scan is enough if step 2 shows that no code has changed since.
- **If the plugin is gone or no longer works,** ask the person. Do not choose another tool.

## Checking that a scan ran

A scan that never started can end without an error. It counts only if all three are true:

1. There is a new folder `CLAUDE-SECURITY-<timestamp>/` with a `CLAUDE-SECURITY-RESULTS.md`.
2. The command in step 1 of [the monthly scan](#the-monthly-scan) now shows the commit that you wanted to scan, and `"status": "verified"`.
3. The section Coverage of the report leaves out nothing that should have been scanned.

If not, find the cause, such as Dynamic workflows that are off, and scan again. If the second scan fails too, tell the person.

## What to do with the findings

**Until a vulnerability is fixed, nothing about it reaches a public place:** no issue, branch, commit, pull request, comment or output of a workflow. Do not say either that a scan found something. The report stays in its folder, which Git ignores.

1. **Check every finding yourself,** also a small one, because many reports of agents are wrong. Read the code that it names and the code around it, and [run something in a copy](../REVIEW.md#proving-a-finding-about-code) if that can prove it. When unsure, count it as real.
2. **Look for a record that already covers it:** in the advisories of a public repository, [closed ones too](vulnerability-reports.md#recording-it-in-a-draft-advisory), or in the issues of a private one. If there is one, open no other, and add only what is new, in a comment. If a person closed it, tell them only about something new.
3. **Record every real one at once, without asking:**

   | What it is | Public repository | Private repository |
   |---|---|---|
   | A vulnerability: you can say who could do what, and what harm that does, or you are unsure | A [draft advisory](vulnerability-reports.md#recording-it-in-a-draft-advisory) for each | An issue for each |
   | A small improvement without a known way to do harm | One draft advisory for all of them. Later scans add to it while it is open | One issue in the same way |
   | A password or key | The steps for [secrets](secrets.md#when-the-scan-finds-something), and no advisory | The same |
   | A vulnerability in a dependency that is already published | An [ordinary update](vulnerability-reports.md#when-we-find-one-ourselves) | The same |

4. **Write down every finding that you dropped,** with the reason, in `dropped-findings.md` in the folder of this scan. In the next scan, read the file of the last one. If a dropped finding comes back and its code has not changed, the same reason still counts.
5. **Tell the person in chat:** the recorded ones with their links, and the dropped ones with the reasons. Never leave out a dropped one, not even if there are many. If nothing was found, say so, and that this does not prove that there is nothing.

The person decides what is fixed and what is closed. A fix is work for [another session](issues.md#one-issue-in-each-session), and in a public repository it is made [in private](vulnerability-reports.md#fixing-it-in-private).

## The weekly check of actions

A workflow on GitHub runs this once a week. An agent adds the workflow only after a yes:

```bash
: "${GH_TOKEN:?zizmor needs a token to look up vulnerabilities}"
mise exec -- zizmor --quiet --strict-collection .
```

- **Give it a token,** in a workflow `GH_TOKEN: ${{ github.token }}` with the permission `contents: read`. Without one, zizmor looks nothing up and still says that there are no findings. The first line of the command stops that. Leave out `--offline`, which the check of each pull request uses.
- **It can miss something:** it finds the version of a commit through its tag, so it says nothing about a commit without one.
- **Its result may be public,** because it says only what everyone can look up about a public workflow file.
- **When it fails,** GitHub [tells only the person](https://docs.github.com/en/actions/concepts/workflows-and-actions/notifications-for-workflow-runs) who made the schedule. They ask an agent to look at it.
- **If it finds an action with a known vulnerability,** update the action as usual. If there is no fixed version, ask the person.
- GitHub [turns the schedule off](../docs/research/security/scans-of-a-whole-codebase.md#what-the-sources-say) in a public repository after 60 days without activity. Turn it on again when the work goes on.

## In a private repository on GitHub's Free plan

Everything works there too. The plugin needs a paid plan of Claude, but nothing from GitHub. The findings go in issues, because GitHub has no draft advisories there. The weekly check uses a few of the free minutes of GitHub Actions.

## What a scan costs

| What | Cost |
|---|---|
| One scan with the plugin, effort `medium`, Claude Opus 5.6, 256 lines of Python in 11 files | 14 minutes and about 9.2 million tokens, mostly read from the cache. $12.69 at API prices. **Measured once** |
| A scan that did not start because Dynamic workflows were off | $1.43 at API prices. **Measured once** |
| A larger project | **Not known.** Another company paid $225 to $255 for one scan of 80,000 lines, with the hosted Claude Security and another model |
| The weekly check of actions | No tokens, and a few seconds |

Checking the findings afterwards costs tokens too. We have not measured how many.

**Why:** in a study with known flaws in Java, agents found many more of them than tools with fixed rules: Claude Code 82%, CodeQL 14% and Semgrep 7%. CodeQL is also not free for private code. The plugin works for one person on a paid plan, checks its findings before the report, and found all six flaws in our trial. That trial was one small project with flaws that we had planted, and we found no independent test of the plugin. The cost is that it is a beta, that two scans of the same code can find different things, and that it uses the quota of a person.

The month and the week are guesses, because we found no study that compares frequencies. Others advise a scan every week or even every day. We scan the code less often, because every change is already reviewed, and a scan every week would cost about four times as much. The cost is that a problem can stay on `main` for a month longer. A check that costs nothing can run every week.

An agent checks every finding, because in real projects 74% to 82% of the reports of Claude Code were wrong in the same study. It never drops one in silence, because an agent called 22% of the real ones false in another test. It records the real ones at once, because a finding that is only in a chat or on one computer can be lost. The cost is that a wrong draft can be closed but, as far as we found, not deleted. We have not run the plugin in a scheduled task, and nothing enforces these rules yet. See [security/scans-of-a-whole-codebase.md](../docs/research/security/scans-of-a-whole-codebase.md) and [security/known-vulnerabilities-in-dependencies.md](../docs/research/security/known-vulnerabilities-in-dependencies.md).
