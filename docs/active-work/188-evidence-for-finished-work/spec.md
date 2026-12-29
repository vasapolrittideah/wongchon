# Spec: what evidence shows that a finished change works

For [issue #188](https://github.com/vasapolrittideah/wongchon/issues/188). The requirements and the design follow when the choices below are settled.

## To confirm

The person settles these one topic at a time, in this order. The evidence for topics 1 to 3 is in [evidence-that-a-change-works.md](../../research/agents/evidence-that-a-change-works.md).

1. **For which work an agent starts the product and uses it,** and what it writes when it cannot.
2. **One rule for every project, or also instructions in each project** that start its product and use it.
3. **Whether `/verify` has a place** before the pull request.
4. **How an agent compares a screen with its design,** what applies without a design, and which differences matter. Not researched yet.
5. **What the agent shows and where,** such as a screenshot. Not researched yet.

## What a person decided

@vasapolrittideah decided these:

- **What counts as evidence and what does not (2026-12-29).** Chosen: one principle for all work, with a short table for each kind of change. Evidence is a result that was seen when the finished change was checked. It says what was done and what was seen, and someone else can repeat it. Three things do not count: code that only compiles, a result from before the last change that could affect it, and a statement by an agent or subagent that does not say what was done and seen. In the table, code needs a test that covers the behaviour, and use of the product where a later choice asks for it. Documents are compared with a named source, and the commands in them are tried. For settings and for rules that agents follow, the table links to the rules for a [proof](../../../conventions/work-documents.md#planmd). Not chosen: the principle alone, because an agent would have to guess what documents and settings need, and only the running product, because that does not fit documents and costs too much for small work.
