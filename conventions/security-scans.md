# Security scans

A security scan looks for vulnerabilities in the whole project, also in code that nobody is changing. A [review](../REVIEW.md#security) looks only at one change, so a problem that is already on `main` can stay unnoticed. These rules are for every project, also for one with only one person. This repository has set up neither of the two scans yet.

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

3. **Ask the person to note how much of the limits of their plan is used,** to open Claude Code in that folder, and to type the first line. When the scan has ended, they type the second one, so that the same session goes on:

   ```text
   /claude-security scan the whole codebase at medium. I accept its time and token cost.
   Follow conventions/security-scans.md, from "Checking that a scan ran" on.
   ```

4. [Check that it ran](#checking-that-a-scan-ran), and [go through the findings](#what-to-do-with-the-findings).
5. **Tell the person what it cost:** the time, and how far the limits of the plan have moved. If that is too much for every month, propose to [scan one part at a time](#one-part-at-a-time), or to use the effort `low`, which uses fewer agents and may find less.
6. **Propose the monthly scan,** and set it up only after a yes. Ask also if the person wanted monthly scans from the start, because only now is the cost known.
7. **Propose the [weekly check of actions](#the-weekly-check-of-actions)** if the project uses GitHub Actions.

## The monthly scan

A scheduled task in Claude Code's desktop app starts it, on the computer of one person and in the folder for all scans. The schedule is Custom, such as `0 10 1 * *` for the first day of each month. The task needs a permission mode in which it does not wait for answers, such as auto mode. Its text says to follow this file and that the person accepts the time and the tokens.

1. **See what the last scan covered.** Run this in the folder:

   ```bash
   git fetch origin main
   jq -c '[.generated_at, .mode, .scope, .revision.commit, .verification.status]' CLAUDE-SECURITY-*/CLAUDE-SECURITY-REVISION-*.json
   git diff --name-only <commit of the last scan> origin/main -- . ':(exclude)*.md'
   ```

   The second command prints one line for each scan. The last scan is the newest one that [counts](#checking-that-a-scan-ran). If there is none, scan.

2. **If the last command prints nothing,** no file except Markdown has changed. Skip this month, and say so in chat.
3. **Otherwise bring the folder up to date** with `git checkout --detach origin/main`, and scan with the words that the person agreed to.
4. [Check that it ran](#checking-that-a-scan-ran), and [go through the findings](#what-to-do-with-the-findings).

- **Never scan the code in GitHub Actions or another CI.** In a public repository, everyone could read the result. In a private one, the plugin would need an API key that costs extra, and the reports would not stay together. A scheduled task in the cloud does not keep them together either. If the computer is often off, the person starts the scan by hand.
- **Never delete the folder.** The plugin compares each scan with the last report there. The rules for [cleaning up](merging.md#cleaning-up) do not cover it.
- **If the computer was off,** the app makes up for a run that it missed in the last seven days. If step 1 shows that a month was left out although the code had changed, tell the person.
- **Before the first release that people really use,** propose a scan of the newest `main`, before the [release is prepared](releases.md#preparing). An earlier scan is enough if step 2 shows that no code has changed since. The person decides for each finding whether it is fixed before the release. These fixes need no new scan, because each one is reviewed. Neither does the pull request of the release, if it changes only the version number and the notes. Any other change to the code does.
- **If the plugin is gone or no longer works,** ask the person. Do not choose another tool.

### One part at a time

This is for a project in which a scan of everything costs too much.

- Agree with the person on the parts, such as one for each main folder, and name the part in the request.
- Each month, scan the part whose last scan is the oldest, and leave out a part whose files have not changed. The third value that the `jq` command prints is the part. It is empty for a scan of everything.
- Before the first release, every part needs a scan that is still up to date.

## Checking that a scan ran

A scan that never started can end without an error. It counts only if all three are true:

1. There is a new folder `CLAUDE-SECURITY-<timestamp>/` with a `CLAUDE-SECURITY-RESULTS.md`.
2. The `jq` command of [the monthly scan](#the-monthly-scan) shows `scan.full`, the commit that you wanted to scan and `verified`.
3. The section Coverage of the report leaves out nothing that should have been scanned.

If not, find the cause and scan again. If the second scan fails too, or if the cause can be removed only with a yes, such as turning on Dynamic workflows, tell the person and stop. A month that was skipped because no code has changed needs no report.

## What to do with the findings

**Until a vulnerability is fixed, nothing about it reaches a public place:** no issue, branch, commit, pull request, comment or output of a workflow. Do not say either that a scan found something. The report stays in its folder. The plugin puts a `.gitignore` there, which keeps it out of Git, and you never add it by force. Only a vulnerability in an action or a package that is already published is no secret.

1. **Read `dropped-findings.md` of every earlier scan.** If a dropped finding is back, and neither its code nor the code that the reason relies on has changed, drop it again for the same reason. It needs no new check. Ask the person again about each secret in a `waiting-secrets.md` that has no answer yet.
2. **Check every other finding yourself,** also a small one, because many reports of agents are wrong. Read the code that it names and the code around it, and [run something in a copy](../REVIEW.md#proving-a-finding-about-code) if that can prove it. When unsure, count it as real.
3. **Look for a record that already covers it,** open or closed: in the [advisories](vulnerability-reports.md#recording-it-in-a-draft-advisory) of a public repository, or in the issues of a private one.
   - **It is still open:** open no other. Add only what is new, in a comment. If an outsider is on the advisory, [ask first](vulnerability-reports.md#work-size-risk-and-documents).
   - **A person closed it without a fix:** open no other and write no comment. Name it in chat, with what is new.
   - **It was fixed, and the problem is back:** record it as a new one that links to the old one. Never comment on a published advisory, because everyone may be able to read that.
4. **Record every real one at once, without asking:**

   | What it is | Public repository | Private repository |
   |---|---|---|
   | A vulnerability: you can say who could do what, and what harm that does, or you are unsure | A [draft advisory](vulnerability-reports.md#recording-it-in-a-draft-advisory) for each | An issue for each |
   | A small improvement: you checked it and found no way to do harm | One draft advisory for all of them, with the severity `low`. Later scans add to it while it is open | One issue in the same way |
   | A password or key | The steps for [secrets](secrets.md#when-the-scan-finds-something), which ask the person first, and no advisory. Until they answer, keep the file, the line and the commit, but never the value, in `waiting-secrets.md` in the folder of this scan. Then add the answer and its date there | The same |
   | A vulnerability in a dependency that is already published | An [ordinary update](vulnerability-reports.md#when-we-find-one-ourselves) | The same |

5. **Write down every finding that you dropped,** also one from step 1, with the reason, in `dropped-findings.md` in the folder of this scan.
6. **Tell the person in chat:** the recorded ones with their links, and the dropped ones with the reasons. Never leave out a dropped one, not even if there are many. If nothing was found, say so, and that this does not prove that there is nothing.

The person decides what is fixed and what is closed. A fix is work for [another session](issues.md#one-issue-in-each-session), and in a public repository it is made [in private](vulnerability-reports.md#fixing-it-in-private).

## The weekly check of actions

A workflow on GitHub runs this once a week. An agent adds the workflow only after a yes:

```bash
set -eu
: "${GH_TOKEN:?zizmor needs a token to look up vulnerabilities}"
mise exec -- zizmor --quiet --strict-collection --no-exit-codes --format=json-v1 . > "$RUNNER_TEMP/zizmor.json"
jq -r '.[] | select(.ident == "known-vulnerable-actions") | .locations[] | [.symbolic.key.Local.verbatim_path, .concrete.location.start_point.row + 1, .symbolic.annotation] | @tsv' "$RUNNER_TEMP/zizmor.json" > "$RUNNER_TEMP/found.txt"
cat "$RUNNER_TEMP/found.txt"
test ! -s "$RUNNER_TEMP/found.txt"
```

It prints the file, the line and the advisory of each action with a known vulnerability, and then fails.

- **Give it a token,** in a workflow `GH_TOKEN: ${{ github.token }}` with the permission `contents: read`. Without one, zizmor looks nothing up and still says that there are no findings. The second line stops that. Leave out `--offline`, which the check of each pull request uses.
- **It can miss something:** it finds the version of a commit through its tag, so it says nothing about a commit without one.
- **Its result may be public,** because it says only what everyone can look up: that a published advisory names an action in a public file.
- **Never print the other results of zizmor,** and never upload the JSON file. They can show a weakness in the project's own workflows that nobody has fixed yet. The check of each pull request and the monthly scan look for most of those. Nothing reports what only the [three other checks with a network](../docs/research/security/known-vulnerabilities-in-dependencies.md#what-the-sources-say) find.
- **When it fails,** GitHub [tells only the person](https://docs.github.com/en/actions/concepts/workflows-and-actions/notifications-for-workflow-runs) who made the schedule. They ask an agent to look at it.
- **If it finds an action with a known vulnerability,** update the action as usual. If there is no fixed version, ask the person.
- **If it fails for another reason,** such as a missing token, repair that.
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

The month and the week are guesses, because we found no study that compares frequencies. Others advise a scan every week or even every day. We scan the code less often, because every change is already reviewed, and a scan every week would cost about four times as much. The cost is that a problem can stay on `main` for a month longer. A change to a Markdown file starts no scan, not even one to instructions for agents, because most such changes hold nothing that runs, and the review [looks at instructions](../REVIEW.md#security). A check that costs nothing can run every week.

An agent checks every finding, because in real projects 74% to 82% of the reports of Claude Code were wrong in the same study. It never drops one in silence, because an agent called 22% of the real ones false in another test. It records the real ones at once, because a finding that is only in a chat or on one computer can be lost. The cost is that a wrong draft can be closed but, as far as we found, not deleted. We have not run the plugin in a scheduled task, and nothing enforces these rules yet. See [security/scans-of-a-whole-codebase.md](../docs/research/security/scans-of-a-whole-codebase.md) and [security/known-vulnerabilities-in-dependencies.md](../docs/research/security/known-vulnerabilities-in-dependencies.md).
