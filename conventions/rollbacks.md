# Rollbacks

A rollback brings production back to an earlier version after a bad change. These rules apply to every project with a production system or a published package, with or without [releases](handoffs.md#the-handoffs). They name hosts and registries only as examples.

- **A person orders every rollback of production.** An agent may propose one, but never starts one by itself, however bad the problem is.
- **It never waits for an issue.** The [issue comes afterwards](#after-a-rollback), so any session can run the command.
- **It is a [risky command](risky-commands.md).** The yes to a [release](releases.md#what-the-yes-covers) or to a merge does not cover it.
- **A [cloud session](cloud-sessions.md#what-a-cloud-session-cannot-do) runs no command that rolls back,** also none for a package or a plugin. The person does it on a website, or asks an agent on a computer. If the rollback is a [pull request with the revert](#rolling-back), a cloud session can make it.

## The section in `COMMANDS.md`

The project's `COMMANDS.md` has a section with the fixed name `Rolling back production`, before the first release or, [without releases](#a-project-without-releases), before the first real users come. It holds five things:

1. **The command,** or the steps on a website.
2. **How to choose the version** to go back to, and how far back that is possible.
3. **How to see that it worked:** where the version shows, and what the main task of the product is.
4. **What it does not put back,** such as a database, environment variables or a payment.
5. **What the next merge does:** whether it deploys over the rollback, how to turn automatic deployments off, and how to turn them on again. Hosts [differ in this](../docs/research/version-control/rollbacks-on-hosts-registries-and-github.md#what-the-sources-say).

Never write a secret or a private host there. Whoever changes the way of deploying corrects the section in the same pull request. If the section is missing, an issue of its own adds it.

If the product cannot be rolled back at all, such as a mobile app that people have installed, the section says so, and what to do instead. Such a project practises nothing.

The short [runbook](production-problems.md#the-runbook) for a product that does not work is a section of its own, beside `Rolling back production`.

## Practising

A rollback is practised in three cases:

- before the first release to production
- when the way of deploying has changed since a rollback last worked, such as another host or another command
- when a rollback last worked more than **three months** ago, which is a guess

In a project with releases, the agent looks at this only while it [prepares a release](releases.md#preparing). Nothing has to be practised while nothing is released.

**Where:**

| Situation | Place |
|---|---|
| Before the first release | The system that will become production, because nobody uses it yet. This also proves the real permissions. Deploy two builds, so that there is one to go back to |
| Later | A test environment that is deployed and rolled back with the same commands |
| Later, without such an environment | Production, only if the present version is healthy, the version before it [can work with the present data](#when-not-to-roll-back-at-once), and a person has said yes to the command that goes back and to the one that goes forward again. [One question](risky-commands.md#asking) can hold both |
| A package or a plugin, always | A package or a marketplace made for the test, because people who install the real one during the practice would get the older version |

If the host has no command to roll back, going back is the merge of a revert, and going forward again is the merge of the same change once more. Take a small change for this. Each of these pull requests has [an issue of its own](issues.md#splitting-the-work) and needs its own yes to the merge, as always. In the other places, a practice needs a question only if a command in it is [risky](risky-commands.md#what-counts), such as in a test system that others use too.

**It has worked** when all three of these were seen:

1. After going back, the system shows the older version, and the main task works.
2. After going forward again, it shows the newer version, and the main task works.
3. Automatic deployments are as they were before. Some hosts turn them off after a rollback.

A real rollback counts as a practice too, if the system then showed the older version and the main task worked. The other two proofs fall away, because nobody goes forward to a bad version.

**Write down the date and what you saw** in the [release brief](releases.md#the-release-brief). The next release reads it there. A real rollback happens after the brief, so its date is in its [issue](#after-a-rollback).

**If a practice is due but does not work, or cannot be done,** the release waits until a rollback has worked. Fix the cause in an issue of its own. A person can decide to release without it, and the brief then says so. This does not hold for the first release, before which a rollback always has to work, unless the product [cannot be rolled back at all](#the-section-in-commandsmd).

### A project without releases

A project that deploys each merge has no release to prepare and no release brief. It practises in the same three cases, with these differences:

- **The first practice** has to work before the first real users come.
- **The date** of the last rollback that worked is a sixth line in the [section in `COMMANDS.md`](#the-section-in-commandsmd).
- **When to look at it:** when the [decision brief](pull-requests.md#the-decision-brief) is written for a pull request that will be deployed. If a practice is due, the brief says so and proposes it. The merge does not wait, so that an urgent fix is not held up.
- **A practice gets an issue of its own,** and its pull request changes the date. After a real rollback, the pull request that reverts or fixes the change does that. If this pull request is itself the rollback, the date changes later in an issue of its own, because nobody has seen it work yet.

## Rolling back

1. **Name the version to go back to.** If the person named none, it is the one that was live directly before the present one. If that one was bad too, propose the last one that worked and ask.
2. **See what changed between the two versions,** and whether one of the [three exceptions](#when-not-to-roll-back-at-once) applies. Look at migrations, at the settings and keys that the versions need, and at fixed vulnerabilities, and not at the rest. The [plan for a rollback](#a-plan-for-a-rollback), if there is one, says it directly.
3. **Have the order of a person:**
   - **If the person has already ordered it,** such as with "roll production back", say which version it goes to and go on. Ask first only if step 1 says so, if an exception applies, if you cannot tell, or if [the target](risky-commands.md#finding-out-the-target) is not clear.
   - **If you propose it,** [ask](risky-commands.md#asking) and wait. If nobody answers, do not roll back.
4. **Run the command** from `COMMANDS.md`.
5. **Check it:** the system shows the older version, and the main task works. Do not change real data for this. For a package or a plugin, use the [check of a new version](releases.md#publishing-and-checking).
6. **Tell the person** what users have now and what the rollback did not put back. In the same message, ask for the commands that are left, such as the one that turns automatic deployments off, if the next merge would deploy over the rollback, and propose the revert or the fix for `main`. Then go on with [After a rollback](#after-a-rollback).

- **One question can hold every command of the rollback:** the one that goes back, which is the move of `latest` for a package and of `stable` for a plugin, the one that turns automatic deployments off, and those that [keep others from the bad version](#packages-and-plugins). An order such as "roll production back" covers only the first.
- **If the host has no command to roll back,** a pull request that reverts the change is the rollback. It goes the usual way, with a review and a yes to the [merge](merging.md#who-merges). Open its [issue](#after-a-rollback) at the same time, and add there later what you saw.
- **If the rollback fails, or the older version does not work either,** stop. Say what state things are in, and ask how to go on.

## When not to roll back at once

Rolling back is the default. A fix made in a hurry often goes wrong too. Do not roll back at once in these three cases, also if a person has ordered it:

1. **The older version cannot work with the present data,** such as after a migration that deleted a column, or when the new version writes data that the older one cannot read.
2. **The older version needs something that is gone,** such as a key that was changed.
3. **The older version has a vulnerability that has been fixed since.**

If one of them applies, or if you cannot tell, show the person the risk and the options, and let them decide. If they still choose the rollback after that, do it. Propose the options in this order:

1. **Stop the harm first,** such as by turning off the feature or taking that part of the system offline for a while. This is a [risky command](risky-commands.md) too.
2. **Then fix it with a new version,** through a pull request as usual.

**A migration that goes back, or restoring a backup, is never a part of a rollback.** Either can delete data that users have just made. Each needs a question of its own that says which data would be lost.

### Packages and plugins

A rollback does not reach everyone who has installed the bad version. Do both:

- **Keep others from it.** For a Claude Code plugin, [move `stable` back](releases.md#a-claude-code-plugin). On npm, move `latest` back to the good version and deprecate the bad one:

  ```bash
  npm dist-tag add my-package@1.2.0 latest
  npm deprecate my-package@1.2.1 "Rolled back. Use 1.2.0."
  ```

  Moving `latest` alone is not enough, because [Yarn does not look at it for a range](../docs/research/version-control/rollbacks-on-hosts-registries-and-github.md#what-the-sources-say). Do not unpublish the bad version, because that breaks the work of people who use it. If npm asks for a second factor, the person runs the commands.
- **Release a correction with a higher number.** Only that reaches people whose lockfile names the bad version.

## After a rollback

**On `main`, the bad change is still there.** If you do not know which change it was, find that out first. Revert it by default, in a [pull request](pull-requests.md) with a title such as `revert: export totals from the new table`. Fix it forward instead if a revert is not possible, such as after data was deleted, or if a person chooses that.

- **Until the revert or the fix is on `main`,** do not release from `main`, and do not turn automatic deployments on again. As long as they are on, merge nothing else.
- **After that,** ask whether to turn them on again, because this deploys to production. Then check that the new version is live. In a project with releases, the correction goes out with the next [release](releases.md).

**Open an issue** straight after the rollback, of the type `Bug`, also if the rollback failed. If a [script has already opened one](production-problems.md#urgent-problems) for the same problem, use that one and add what is missing:

- It says who ordered the rollback, when, from which version to which, and what you saw afterwards. As with every problem after a merge, it [links to the old issue](handoffs.md#going-back-to-an-earlier-stage), which is not reopened.
- Its pull request is the revert, made [in a session that works on no other issue](issues.md#one-issue-in-each-session). The order to roll back does not cover this work, so [ask first](../AGENTS.md#when-to-ask), unless the revert is itself the rollback. If the [risk level](issues.md#risk-level) of the revert is High, show the plan and wait for the yes in every case. It needs no failing test. Bringing the change back in a corrected form is a new issue, and the [failing test](commits.md#a-failing-test-for-a-bug) belongs there. If the change is fixed forward instead, the fix and its test belong to the first issue.
- In a project with releases, put it in the [milestone](milestones.md) of the next version, and create that milestone if there is none. Whoever prepares the release then sees that `main` may not go out yet.
- If the problem is a vulnerability, [record all of this in private](vulnerability-reports.md#when-we-find-one-ourselves) instead. The revert or the fix is then [made in private](vulnerability-reports.md#fixing-it-in-private) too.

**The bad version stays part of the history:**

- Its milestone stays closed, because the version did go out.
- Its tag stays, and its [number is never used again](version-numbers.md#choosing-the-number). The next number follows the usual table and is always higher than the bad one. A [fix to the older version](releases.md#a-fix-to-an-older-version), such as 1.3.1 after 1.4.0 was rolled back, does not take its place, because it does not reach everyone who has installed 1.4.0, such as people whose lockfile names it. A revert usually raises only the third number. If people already rely on what it takes out, it can be a [breaking change](version-numbers.md#breaking-changes).
- On GitHub, mark the good version as the latest one again, and add a line to the top of the notes of the bad one, such as `This version was rolled back. Use 1.3.0.` Do not give the reason if it is a vulnerability that is not public. Ask before you change them, if the question for the rollback did not cover it:

  ```bash
  gh release edit v1.3.0 --latest
  gh release view v1.4.0 --json body --jq .body > <file>
  # Add the line at the top of the file
  gh release edit v1.4.0 --notes-file <file>
  gh api 'repos/{owner}/{repo}/releases/latest' --jq .tag_name
  ```

## A plan for a rollback

Work needs a plan for its rollback only if the command in `COMMANDS.md` alone cannot put everything back, such as when it moves or deletes data. The plan answers four questions:

1. Which sign says that it should be rolled back?
2. What has to be done, in which order, and from which point on is there no way back?
3. What happens to the data that users make after the deployment?
4. Can the work be split into versions that can each be rolled back, such as adding a new column first and deleting the old one in a later version? If you do not split it, say why.

The plan stands under [Risks](work-documents.md#specmd) in `spec.md`. For small work, it goes in the [line with the plan](work-documents.md#recording-a-yes) in the issue. The pull request that makes such a change holds the plan under [Risks](pull-requests.md#description), also while `spec.md` still exists, and the [release brief](releases.md#the-release-brief) takes it from there.

**Why:** the command has a fixed place, because someone who needs it has no time to search. It stands beside the commands for publishing, so that both are changed together. A command `mise run rollback` in every project would be easier to start by mistake, and on some hosts a website does the same. A rollback comes before the search for the cause because Google's reliability engineers advise it, and in 152 severe incidents of Microsoft Teams it was the most common way to end the effect. That study also counts code and settings that were reverted. In another study at Microsoft, a rollback was one of the fastest ways, but ended only 15.2% of the incidents in one group of services and 5.8% in the other. The exceptions exist because Amazon names data in a new form as the most common reason why a rollback is not possible, and because migrations that go back do not bring the data back. A practice shows that the command still works. Google and GitLab practise on purpose, but we found no study that measures how often is enough, or that practising helps. Three months, the four questions of the plan and the three proofs are our own judgement, and the trial project will test them. A release waits for a practice and a merge does not, because a release has a brief that a person reads anyway. The revert is the default because other work can then go out, while a fix may take days. The idea of a sign, steps and data in the plan comes from [agent-skills](../docs/decisions/0003-adapt-parts-of-agent-skills.md). We left out its numbers, because it gives no source for them, and its push to `main`. The costs are up to about four practices a year, one look at the date for each release or merge, and an urgent rollback that starts later because the exceptions are checked first. Only text keeps an agent from rolling back by itself, until Step 5.3 of the [roadmap](../ROADMAP.md) adds hooks. Four times, a new agent tried parts of these rules on made-up cases, 25 in all. Every answer was as expected, and we corrected what the agents found unclear. This file has about 17,100 characters, which we guess is 4,300 tokens. See [version-control/rollback-practice-and-limits.md](../docs/research/version-control/rollback-practice-and-limits.md) and [version-control/rollbacks-on-hosts-registries-and-github.md](../docs/research/version-control/rollbacks-on-hosts-registries-and-github.md).
