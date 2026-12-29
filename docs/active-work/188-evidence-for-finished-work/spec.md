# Spec: what evidence shows that a finished change works

For [issue #188](https://github.com/vasapolrittideah/wongchon/issues/188). The requirements and the design follow when the choices below are settled.

## To confirm

The person settles these one topic at a time, in this order. The evidence for topic 1 is in [evidence-that-a-change-works.md](../../research/agents/evidence-that-a-change-works.md).

1. **Whether `/verify` has a place** before the pull request.
2. **How an agent compares a screen with its design,** what applies without a design, and which differences matter. Not researched yet.
3. **What the agent shows and where,** such as a screenshot. Not researched yet.

## What a person decided

@vasapolrittideah decided these:

- **What counts as evidence and what does not (2026-12-29).** Chosen: one principle for all work, with a short table for each kind of change. Evidence is a result that was seen when the finished change was checked. It says what was done and what was seen, and someone else can repeat it. Three things do not count: code that only compiles, a result from before the last change that could affect it, and a statement by an agent or subagent that does not say what was done and seen. In the table, code needs a test that covers the behaviour, and use of the product where a later choice asks for it. Documents are compared with a named source, and the commands in them are tried. For settings and for rules that agents follow, the table links to the rules for a [proof](../../../conventions/work-documents.md#planmd). Not chosen: the principle alone, because an agent would have to guess what documents and settings need, and only the running product, because that does not fit documents and costs too much for small work.
- **For which work an agent starts the product and uses it (2026-12-29).** Chosen: every change to the product whose [risk level](../../../conventions/issues.md#risk-level) is not Low, because the product could then behave differently, even by mistake. The product is what a user or another system uses, such as a page, a command, an API or a library. The agent uses only the paths that the change affects. It does not repeat a path that an automated test already takes through the real product in the way a user does. Not chosen: only changes that a user is meant to notice, because that misses old behaviour that breaks by mistake, and only criteria that no test can check, because agents often misjudge when a test is enough.
- **What an agent does when it cannot start the product or use all of the path (2026-12-29).** It checks what it can, and writes `NOT TESTED` with where it stopped and what was missing. A stand-in for an outside service is allowed if the line says so, and what needs the real service stays `NOT TESTED`. If a person can give what is missing, such as a permission or a secret, it asks first, as the existing rules say. It never uses production or real data instead.
- **Whether each project has instructions of its own for starting and using its product (2026-12-29).** Chosen: one rule for every project, and notes in the project's `COMMANDS.md` only when they are needed. An agent writes them the first time it has to find out something that the files of the project do not say, such as a database that has to run first. They hold the command that starts the product, what has to be there first, how to see that it is ready, how to use it with test data, and how to stop it, without a secret. Only what was tried and worked is written down. If a note leads an agent wrong, the agent corrects it in the same pull request. Not chosen: only the general rule, because each session would have to find out the same things again, and a skill in every project from the start, because it is a burden for a project that starts with one command. Whether setup writes a skill stays with Step 4.5 of the roadmap.
