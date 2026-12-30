# Spec: work with a number as its goal

For [issue #193](https://github.com/vasapolrittideah/wongchon/issues/193). This file is not finished: the person settles the open choices one at a time, and the requirements and the design follow.

## What a person decided

| Question | Chosen | Not chosen | Who and when |
|---|---|---|---|
| Does work with a number as its goal, such as a faster page, get a rule of its own? | A rule only for its result: what is fixed before the start, and what is proven at the end. How the agent works in between is free | No rule. A fixed loop that measures, changes one thing, keeps or reverts it and logs each attempt | @vasapolrittideah, 2026-12-30 |
| What is fixed before the first attempt, and where is it written? | Always in the issue, for every work size: the target as an acceptance criterion, the way of measuring with the value from before the work, what must not get worse, and when to stop. Without a target from the person, the agent measures first, proposes one and waits. The agent chooses the way of measuring, and measures the start again if it changes that way | Always in `spec.md`. The target in the issue and the way of measuring in `spec.md` | @vasapolrittideah, 2026-12-30 |
