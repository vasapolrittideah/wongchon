# Spec: rolling production back

For [issue #233](https://github.com/vasapolrittideah/wongchon/issues/233). This file is a draft until every topic below has an answer. The requirements and the design follow then.

## To confirm

One topic is left:

1. What happens to `main`, the milestone, the bad version and the issues after a rollback.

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
