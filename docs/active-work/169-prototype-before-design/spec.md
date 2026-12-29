# Spec: when an agent may build a prototype before the design is settled

Accepted by @vasapolrittideah on 2026-12-29, together with `plan.md`.

For [issue #169](https://github.com/vasapolrittideah/wongchon/issues/169). The evidence for the choices is in [agents/prototypes.md](../../research/agents/prototypes.md).

## What a person decided

@vasapolrittideah settled all four choices on 2026-12-29.

**May an agent build a prototype before the design is settled, and does it ask first?** The agent may build one by itself within narrow limits, and asks first for anything beyond them. All four limits must be met:

1. The work is medium or large. Small work has no Design stage.
2. The prototype answers one question. The answer would change the design, and reading, research or asking the person cannot give it.
3. It runs only on the computer where the agent works. It uses no real data, no secrets, no new account, no service that costs money, and no package that the project does not have yet.
4. The agent stops when it has the answer, and tells the person what it tried and what came out.

A prototype never replaces the yes to `spec.md`. Not chosen: no prototypes at all, and a prototype only after a yes each time.

**Where is the code while it is being tried, and does it count towards the limit of three work branches?** On the work branch of the issue, committed, in the folder `prototype/` inside the folder of the work in `docs/active-work/`. It adds no branch, so nothing more counts towards the limit. Not chosen: a branch of its own, and a temporary folder outside the repository.

**What happens to the code afterwards, and who deletes it?** The code is thrown away, and the real build is written anew from `spec.md`. A small part may move into the real build only if the accepted `spec.md` names it and it gets a test.

- A small part is something that works by itself, such as one function or one query. A screen is always written anew.
- The agent deletes the folder `prototype/` by itself, after the yes to `spec.md` and before the real build starts. Until then the person can open the prototype while reading the spec.
- In large work, the agent deletes it before the pull request with `spec.md` is ready for review, so that the code never reaches `main`.
- The rule in `AGENTS.md` to ask before deleting work that is not merged gets an exception for this folder.

Not chosen: throwing all of it away without exception, and building on the prototype.

**Where is the result recorded?** In a new section of `spec.md`, "What a prototype showed", only in work that had a prototype. It holds four points:

1. The question, and which result would lead to which choice. This is written before the prototype is built.
2. What was tried and what came out, with a link to the commit that still has the code.
3. What the result does not prove.
4. The small parts that will move into the real build, if there are any.

If the result ends the work, the result goes in the issue, because there will be no pull request. Not chosen: spreading the result over the existing sections, and writing it in the issue in every case.

## What the agent filled in

- **The rules get a file of their own,** `conventions/prototypes.md`, and the other files link to it. The other option was a section in `conventions/work-documents.md`. That file is already long and is read for all medium and large work, while only some of that work needs a prototype.
- **An outside service is beyond the limits even if it is free,** because the prototype then no longer runs only on the computer where the agent works. This includes a service that the project already uses. Installing the packages that the project already names is within the limits. Another program that the project does not have yet, such as a database, counts like a package.
- **A prototype that does not settle its question** is not followed by a second one for the same question, unless the person asks for one. Changing the same prototype until it runs is not a second one, and the rule on three attempts without progress applies to it. The question goes under To confirm with what was seen. This keeps the cost small. That one is enough is a guess.
- **Several versions that answer one question,** such as three layouts, are one prototype.
- **A yes to go beyond the limits** covers only that prototype and is written down under its question in `spec.md`.
- **A prototype that has to change a real file,** such as an existing page, does so in a commit of its own, which is reverted when the folder is deleted.
- **A short script that needs nothing from the project** and is finished in the same session may be in a temporary folder outside the repository. The section in `spec.md` then holds the script itself in place of the link.
- **A vulnerability that is fixed in private:** the prototype is never committed, not even in the private fork, because its commits could become public. It is in a temporary copy of the project outside the repository, and can be lost. The section goes in the comment that holds the spec, with the important lines of the code in place of the link.
- **The code of a prototype is pushed as a `wip:` commit,** because it does not have to pass `mise run check`, which runs before every other push.
- **If the result ends the work,** the comment on the issue holds the important lines of the code and no link, because no pull request keeps the commit. The agent asks in one question whether to close the issue and to delete the branch.
- **No decision record.** The choices are not hard to reverse, because a later pull request can change the text. ADR-0001 gets the answer in the row that left the question open.

## Requirements

What must always be true:

1. The rules say what a prototype is, name the four limits, and say that the agent asks first for anything beyond them. The question to the person names the limit, what will be built and why.
2. The question, and which result would lead to which choice, are committed in `spec.md` before the code of the prototype.
3. `spec.md` has the section "What a prototype showed" with the four points, exactly when the work had a prototype. Its place in the order of the sections is fixed.
4. The code is in `prototype/` inside the folder of the work, except for a change to a real file, a short script and a private fix, as described under What the agent filled in.
5. The agent deletes the folder without asking, before the first change of the real build. In large work, it does so before the pull request with `spec.md` is ready.

What must not happen:

6. No code of a prototype reaches `main`, apart from the small parts that the accepted `spec.md` names and that have a test.
7. A prototype does not count as a yes to `spec.md`, to `plan.md` or to a point of the tech stack, and is not a reason to start the build.

Existing behaviour that must not change:

8. The points where an agent waits for a person stay the same, and so do the rules on risky commands, on worktrees and on the limit of three work branches.
9. An agent still installs nothing and sets up nothing for a new project before `spec.md` is accepted, unless a person said yes to a prototype that needs it.

Edge cases and errors:

10. The rules say what happens when the prototype gives no clear answer, when it ends the work, and when the question first comes up during the build.
11. No rule still says that Step 4.2 will decide this, and ADR-0001 has the answer.

## Design

- **`conventions/prototypes.md`** is new. It holds the limits, how to ask, the steps from the question to the deletion, the small parts, the special cases and the reasons.
- **`AGENTS.md`** gets a line in the reading list, the prototype within the limits in the list of what needs no question, the prototype beyond them in the list of what does, and the exception for deleting the folder.
- **`conventions/work-documents.md`** gets the section in the table for `spec.md`, after What the agent filled in, one line on the folder `prototype/`, one row in the table on recording a yes, and one row in the table on what moves before the deletion.
- **`conventions/agent-workflow.md`** gets two rows: keep a prototype within its limits, in Design, and delete it, in Build.
- **`conventions/handoffs.md`** says that a prototype belongs to Design, and proves neither that the stage is done nor that the build may start.
- **`conventions/vulnerability-reports.md`** says that a prototype for a private fix is never committed, and links to the rule.
- **`conventions/tech-stack.md`** replaces the sentence that points to Step 4.2.
- **`CONTRIBUTING.md`** lists the new file. **`GLOSSARY.md`** defines "prototype".
- **`ROADMAP.md`** loses the note for Step 4.2 and gets one for Step 6.2, because the limits are guesses that the trial project has to test.
- **ADR-0001** gets the answer in the row on prototypes. **`docs/research/agents/prototypes.md`** links to the rule that uses it.

If a question about the design first comes up during the build and its answer would change an accepted `spec.md`, the work goes back to Design for that part, as [handoffs.md](../../../conventions/handoffs.md#going-back-to-an-earlier-stage) already says, and the same limits apply.

## Risks

The riskiest comes first. A revert of the pull request puts every rule back.

1. **An agent reads the limits too widely** and builds a large part before the person has seen a design. The limits name things that can be checked, the question is committed before the code, and the person sees the result in `spec.md`. No tool stops the agent before Phase 5 of the roadmap.
2. **The first version that works decides the design.** The question and the meaning of each result are written first, and the folder is deleted before the build. The agent can still have the code in its context, and no study that we found measures whether deleting it helps.
3. **Code of a prototype stays readable** in the commits of the pull request in a public repository. The limits exclude secrets and real data, and `AGENTS.md` already asks for a look at the text before each push.
4. **Prototypes cost tokens** that nobody has measured. One question, and one prototype for it, keep the cost small.
