# Spec: rolling production back

For [issue #233](https://github.com/vasapolrittideah/wongchon/issues/233). This file is a draft until every topic below has an answer. The requirements and the design follow then.

## To confirm

A person settles these one at a time, in this order:

1. How often a rollback is practised, where, and what shows that it worked.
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
