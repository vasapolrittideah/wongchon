# Spec: rolling production back

For [issue #233](https://github.com/vasapolrittideah/wongchon/issues/233). This file is a draft until every topic below has an answer. The requirements and the design follow then.

## To confirm

A person settles these one at a time, in this order:

1. Where a rollback is practised, and what shows that it worked.
2. What to do when a rollback cannot undo the change.
3. What applies to a project that has no releases but deploys each merge.
4. Whether some work needs a plan for its rollback, and what happens to the template in agent-skills.
5. What happens to `main`, the milestone, the bad version and the issues after a rollback.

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
