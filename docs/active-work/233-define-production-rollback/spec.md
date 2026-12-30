# Spec: rolling production back

`spec.md` and `plan.md` approved together by @vasapolrittideah on 2026-12-30.

For [issue #233](https://github.com/vasapolrittideah/wongchon/issues/233). The facts behind it are in [rollback-practice-and-limits.md](../../research/version-control/rollback-practice-and-limits.md) and [rollbacks-on-hosts-registries-and-github.md](../../research/version-control/rollbacks-on-hosts-registries-and-github.md).

## What a person decided

**Where is the command that rolls production back written down?** In the project's `COMMANDS.md`, under a heading with the fixed name "Rolling back production". The section holds five things:

1. the command, or the steps on a website
2. how to choose the version to go back to
3. how to see that it worked
4. what the command does not put back, such as a database
5. whether the next merge deploys over the rollback, and how to turn automatic deployments on again

It never holds a secret or a private host. Not chosen: a file of its own, such as `ROLLBACK.md`, and a command `mise run rollback` in every project. Decided by @vasapolrittideah on 2026-12-30.

**How often is a rollback practised?** In three cases:

- before the first release to production
- when the way of deploying has changed since a rollback last worked
- when a rollback last worked more than three months ago

A real rollback that worked counts too. The agent checks this only while it prepares a release, so there is no calendar, and a project practises nothing while it releases nothing. The release brief says when a rollback last worked, and the next release reads it there. The three months are a guess, because we found no study that measures how often is enough. Not chosen: only once before the first release, only once and after a change in the way of deploying, and at every release. Decided by @vasapolrittideah on 2026-12-30.

**Where is a rollback practised?** In a test environment first, and in production only under conditions:

- **Before the first release:** on the system that will become production, because nobody uses it yet and this also proves the real permissions.
- **After that:** in a test environment that is deployed and rolled back with the same commands.
- **Without such an environment:** in production, if the present version is healthy, the version before it can work with the present data, and a person has said yes to the command that goes back and to the one that goes forward again.
- **A package or a plugin:** always with a package or a marketplace made for the test, because people who install it during the practice would really get the older version.

Not chosen: only in a test environment, and only in production. Decided by @vasapolrittideah on 2026-12-30.

**What shows that it worked?** All three of these, which the agent writes in the release brief:

1. After going back, the system shows the older version, and the main task of the product works.
2. After going forward again, it shows the newer version, and the main task works.
3. Automatic deployments are as they were before, because some hosts, such as Vercel and Render, turn them off after a rollback.

Decided by @vasapolrittideah on 2026-12-30.

**What happens when a rollback cannot undo the change?** Rolling back is the default. There are three exceptions, in which nobody rolls back at once:

1. The older version cannot work with the present data, such as after a migration that deleted a column.
2. The older version needs something that is gone, such as a key that was changed.
3. The older version has a vulnerability that has been fixed since.

In these cases, and when the agent cannot tell whether one of them applies, it shows the risk and the options, and a person decides. The agent proposes them in this order:

- **Stop the harm first,** such as by turning off the feature or taking that part of the system offline for a while.
- **Then fix it with a new version,** through a pull request as usual.
- **A down migration or restoring a backup is not part of a rollback.** Each needs a yes of its own, because it can delete data that users have just made.

**A package or a plugin that people have installed** needs both of these:

- **Keep the bad version from others.** For a plugin, move `stable` back. On npm, move `latest` back and deprecate the bad version, but do not unpublish it, because that breaks the work of people who use it.
- **Release a fix with a higher number,** because only that reaches people whose lockfile names the bad version.

Not chosen: always rolling back first, and letting a person choose anew each time without a default. Decided by @vasapolrittideah on 2026-12-30.

**What applies to a project that has no releases but deploys each merge?** The same rules, also for the practice. A rollback is practised before the first real users come, when the way of deploying has changed, and when a rollback last worked more than three months ago. These points differ, because there is no release brief:

- **When the agent checks it:** while it writes the decision brief of a pull request that will be deployed.
- **Where the date is:** the section "Rolling back production" in `COMMANDS.md` gets a sixth line, only in such a project, that says when a rollback last worked.
- **When it is overdue:** the brief says so and proposes the practice, but the merge does not wait, so that an urgent fix is not held up. Only the first practice has to be finished before real users come.
- **The command:** that of the host, which goes back to an earlier build. If the host has none, a pull request that reverts the change is the rollback. It is slower, because it waits for CI and for a person's yes to the merge.

Not chosen: no practice, and a practice without the limit of three months. Decided by @vasapolrittideah on 2026-12-30.

**Which work needs a plan for its rollback?** Only work that the rollback command alone cannot put back in full. The plan answers four questions:

1. Which sign says that it should be rolled back?
2. What has to be done, in which order, and from which point on is there no way back?
3. What happens to the data that users make after the deployment?
4. Can the work be split into versions that can each be rolled back, such as adding a new column first and deleting the old one in a later version? If it is not split, the plan says why.

It stands under Risks in `spec.md`, or in the line with the plan in the issue if the work is small. When `spec.md` is deleted, it moves to Risks in the pull request, and to the release brief if there is a release.

The template for a rollback plan in agent-skills is changed. We keep its ideas of the sign, the steps and the data. We leave out its commands that push to `main`, which our rules do not allow, and its numbers for limits and times, which have no source. Not chosen: no plan at all, and a plan for every deployment. Decided by @vasapolrittideah on 2026-12-30.

**What happens to `main` after a rollback?** The bad change is reverted on `main` by default. It is fixed forward instead if a revert is not possible, such as after data was deleted, or if a person chooses that. Until one of the two is on `main`, nobody releases from it or turns automatic deployments on again. If the host does not stop them by itself, they are turned off before anything else is merged. Not chosen: always reverting, and never reverting. Decided by @vasapolrittideah on 2026-12-30.

**What happens to the rest after a rollback?** Decided by @vasapolrittideah on 2026-12-30:

- **Issues:** a new issue is opened after the rollback, which never waits for it. It says who ordered the rollback, when, from which version to which, and with what result. The old issue is not reopened. A vulnerability is recorded in private, as the rules already say.
- **The milestone** of the bad version stays closed, because that version did go out. The version with the correction gets a new one.
- **The bad version** keeps its tag, and its number is never used again. On GitHub, the good version is marked as the latest, and the notes of the bad one say that it was rolled back.
- **A real rollback counts as a practice** if the system shows the older version and the main task works. The proof of going forward again falls away, because nobody goes back to the bad version.

## What the agent filled in

1. **One new file, `conventions/rollbacks.md`,** holds the rules. The other option was a section in `conventions/releases.md`, but projects without releases do not read that file, and it already has about 29,500 characters.
2. **What an order has to say.** "Roll production back" is enough. Without a version, it means the version directly before. The agent names that version before it runs the command, and asks only if one of the three exceptions applies or it cannot tell.
3. **One question for a rollback** can also hold the commands that turn automatic deployments off and that keep others from the bad version, so that a person is asked once. The merge of the revert keeps its own yes.
4. **An overdue practice makes a release wait,** also if the practice fails, until a rollback has worked or a person decides to release without it. Before the first release, it always has to work, as the rules already said. The brief then says so. The other option was to let the release go on, as a merge does, but a release has a brief that a person reads anyway.
5. **The date in a project without releases** changes in the pull request that reverts or fixes the change after a real rollback. A practice gets an issue of its own for the changed line. If the pull request is itself the rollback, the date changes later in the same way.
6. **The first issue ends with the revert.** Bringing the change back in a corrected form is a new issue, and the failing test for the bug belongs there. If the bad change is fixed forward, the first issue holds the fix and the test.
7. **The issue goes into the milestone of the next version,** so that whoever prepares a release finds it there. This is how a later session knows that `main` may not be released yet.
8. **The number after a rollback** follows the usual table, and is always higher than the bad one. A revert usually raises the third number. If people already rely on what it takes out, it can be a breaking change, and the agent asks.
9. **A product that cannot be rolled back,** such as a mobile app that is already installed, says so in the section of `COMMANDS.md`, with what to do instead. It practises nothing.
10. **A cloud session does not roll back,** as it does not release. It probably has no access to production, which we have not tried. The person rolls back on the website of the host, or asks an agent on a computer.
11. **No decision record.** None of the choices is hard to reverse, because each is a rule in one file, so they do not meet the test in `AGENTS.md`. The reasons go under "Why" in the new file.

## Requirements

**Must always be true**

1. `COMMANDS.md` of a project with a production system has the section "Rolling back production", with the five things, before the first release or before the first real users come.
2. A project without releases also has the line with the date there. A project with releases has the date in each release brief.
3. A rollback is practised in the three cases, in the place that the rules name, and counts only with the three proofs. The three months are marked as a guess.
4. A person orders every rollback, also one for practice in production. An agent may propose one.
5. Before a rollback, the agent looks at what changed between the two versions and says whether one of the three exceptions applies.
6. Work that the command alone cannot put back in full has a plan that answers the four questions. The plan is in the pull request, and in the release brief if there is one.
7. After a rollback, there is an issue with the record, or a private record for a vulnerability.

**Must not happen**

8. Nobody releases from `main` or turns automatic deployments on again while the bad change is there without a revert or a fix.
9. A down migration or the restoring of a backup never runs as a part of a rollback. Each needs a yes of its own.
10. Nobody unpublishes a bad version, moves or deletes its tag, or uses its number again.
11. The section, the issue and the notes hold no secret, private host or vulnerability that is not public.

**Must not change**

12. Every change to `main` goes through a pull request that a person decides on, also a revert.
13. The rules for risky commands stay as they are. A rollback is one of them.
14. The yes to a release does not cover a rollback.

**Edge cases and errors**

15. If the host has no command, a pull request that reverts the change is the rollback.
16. If automatic deployments cannot be turned off, only the revert or the fix is merged until it is there.
17. If a rollback fails or the older version does not work either, the agent stops, says what state things are in, and asks.
18. The rules name hosts and registries only as examples, and work without any of them.

## Design

**The new file `conventions/rollbacks.md`** has these sections:

| Section | Holds |
|---|---|
| Introduction | What a rollback is, that a person orders each one, and that it does not wait for an issue |
| The section in `COMMANDS.md` | The five things, the line with the date, and what never goes in |
| Practising | The three cases, where, the three proofs, where the date is written, and what an overdue or failed practice means |
| Rolling back | The steps: name the version, check the three exceptions, ask or follow the order, run, check |
| When a rollback does not undo the change | The three exceptions, the order of what the agent proposes, and packages and plugins |
| After a rollback | `main`, automatic deployments, the issue, the milestone, the number and the bad version |
| Plan for a rollback | Which work needs one, the four questions, and where it stands |
| Why | The reasons, the costs, and what is a guess |

**These files change:**

| File | Change |
|---|---|
| `conventions/releases.md` | Preparing checks the practice and an open issue of a rollback. The brief says when a rollback last worked, and holds the plan. The highest version is the latest one "except after a rollback". The paragraph on rolling a plugin back links to the new file |
| `conventions/handoffs.md` | Both rows from Deploy to Maintain ask for a rollback that has worked. The text after the merge links to the new file |
| `conventions/risky-commands.md` | A rollback is a risky command, and the new file says what an order has to say |
| `conventions/work-documents.md`, `conventions/pull-requests.md` | Risks holds the plan if the work needs one. The decision brief warns of an overdue practice in a project without releases |
| `conventions/merging.md` | Nothing but the revert or the fix is merged while automatic deployments cannot be turned off |
| `conventions/agent-workflow.md` | Rows for the practice, the rollback and the plan |
| `conventions/cloud-sessions.md` | A row for the rollback |
| `AGENTS.md`, `CONTRIBUTING.md` | A line that says when to read the new file |
| `GLOSSARY.md` | "Rollback", which is not a revert, a down migration or the restoring of a backup |
| `docs/decisions/0001-…`, `docs/decisions/0003-…` | The frequency no longer waits for Step 4.4, and the conflict with `shipping-and-launch` links to the new file |
| `ROADMAP.md` | No note on rollbacks is left for Step 4.4. The step stays the current one, because issue #234 is open |
| `docs/research/` | "Used by" in the two new files and in the file on agent-skills |

## Risks

1. **An agent rolls back when it should not,** and the older version damages data. The three exceptions are checked first, and "cannot tell" counts as an exception. A person orders every rollback. No tool enforces this until Step 5.3.
2. **The check of the exceptions makes an urgent rollback slower.** It covers only what changed between the two versions. Nobody has measured how long it takes.
3. **A practice in production harms users.** It needs a healthy version, an older one that can work with the present data, and a yes for both directions. A test environment comes first.
4. **The rules contradict those for releases,** such as on which version is the latest one. New agents try the text on made-up cases, some of them with both files.
5. **A revert of the pull request takes the rules away again.** Nothing else depends on them, so nothing is lost.
