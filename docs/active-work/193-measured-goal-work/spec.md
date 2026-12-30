# Spec: work with a number as its goal

For [issue #193](https://github.com/vasapolrittideah/wongchon/issues/193). This file is not finished: the person settles the open choices one at a time, and the requirements and the design follow.

## What a person decided

| Question | Chosen | Not chosen | Who and when |
|---|---|---|---|
| Does work with a number as its goal, such as a faster page, get a rule of its own? | A rule only for its result: what is fixed before the start, and what is proven at the end. How the agent works in between is free | No rule. A fixed loop that measures, changes one thing, keeps or reverts it and logs each attempt | @vasapolrittideah, 2026-12-30 |
| What is fixed before the first attempt, and where is it written? | Always in the issue, for every work size: the target as an acceptance criterion, the way of measuring with the value from before the work, what must not get worse, and when to stop. Without a target from the person, the agent measures first, proposes one and waits. The agent chooses the way of measuring, and measures the start again if it changes that way | Always in `spec.md`. The target in the issue and the way of measuring in `spec.md` | @vasapolrittideah, 2026-12-30 |
| How is a real gain told from noise? | One simple rule: measure the old and the new version in turn, at least five times each. It is a gain if the medians differ by more than the farthest old value lies from the old median. The final result is measured anew, from the start of the work to its end. A number that does not vary is measured once. A statistical test may take the place of the rule if the issue names it before the start | Leaving the method to the agent. Always a statistical test with at least ten runs each | @vasapolrittideah, 2026-12-30 |
| What happens to a change without a clear gain, and where is it written down? | It is not in the finished work. Changes that help only together are measured as one. The existing rules on failed attempts say where it is written, with one line for each change and its values before and after. It does not count towards the three attempts after which an agent stops | A table of every change in the pull request. A file of its own, such as `PERF.md` | @vasapolrittideah, 2026-12-30 |
