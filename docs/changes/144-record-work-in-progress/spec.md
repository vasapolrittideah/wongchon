# Spec: what an agent records while it works on an issue

For [issue #144](https://github.com/vasapolrittideah/wongchon/issues/144). [@vasapolrittideah](https://github.com/vasapolrittideah) settles the choices one topic at a time. This file is not complete until all four are settled.

## Progress notes

Settled on 2026-12-28: the note goes in the body of the `wip:` commit, and nowhere else.

- It says four things:
  1. what is done, and what comes next
  2. which commands checked the work and with what result, and what has not been checked
  3. what is uncertain
  4. which answer the work waits for, and from whom
- It does not list the changed files, because Git shows them.
- If there is nothing to commit, an empty commit carries the note.
- What a person has decided goes in `spec.md` or the issue at once, not only in the note.
- A session that continues the work reads the last commit first, and compares it with the real state before it relies on it.

Not chosen: a comment on the issue, a file such as `progress.md`, and the description of a draft pull request.

## When work is pushed

Settled on 2026-12-28: an agent pushes the branch at three points.

1. Before the build, if there is a `plan.md`, whatever the risk level.
2. Each time it stops with unfinished work, which includes waiting for a person's answer. It writes the progress note first. If nothing is new since the last push, it does nothing.
3. When it opens the pull request, as before.

- The first two points need no draft pull request. The rule for drafts in `conventions/pull-requests.md` has to say so.
- If a person says not to push yet, that comes first.

Not chosen: only where a rule already demands it, and after every commit.

## Failed attempts

Open.

## Lasting lessons

Open.
