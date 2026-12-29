# Spec: what evidence shows that a finished change works

This spec and [plan.md](plan.md) were approved by @vasapolrittideah on 2026-12-29.

For [issue #188](https://github.com/vasapolrittideah/wongchon/issues/188), which holds the problem, the acceptance criteria and what is out of scope.

## What a person decided

@vasapolrittideah decided these:

- **What counts as evidence and what does not (2026-12-29).** Chosen: one principle for all work, with a short table for each kind of change. Evidence is a result that was seen when the finished change was checked. It says what was done and what was seen, and someone else can repeat it. Three things do not count: code that only compiles, a result from before the last change that could affect it, and a statement by an agent or subagent that does not say what was done and seen. In the table, code needs a test that covers the behaviour, and use of the product where a later choice asks for it. Documents are compared with a named source, and the commands in them are tried. For settings and for rules that agents follow, the table links to the rules for a [proof](../../../conventions/work-documents.md#planmd). Not chosen: the principle alone, because an agent would have to guess what documents and settings need, and only the running product, because that does not fit documents and costs too much for small work.
- **For which work an agent starts the product and uses it (2026-12-29).** Chosen: every change to the product whose [risk level](../../../conventions/issues.md#risk-level) is not Low, because the product could then behave differently, even by mistake. The product is what a user or another system uses, such as a page, a command, an API or a library. The agent uses only the paths that the change affects. It does not repeat a path that an automated test already takes through the real product in the way a user does. Not chosen: only changes that a user is meant to notice, because that misses old behaviour that breaks by mistake, and only criteria that no test can check, because agents often misjudge when a test is enough.
- **What an agent does when it cannot start the product or use all of the path (2026-12-29).** It checks what it can, and writes `NOT TESTED` with where it stopped and what was missing. A stand-in for an outside service is allowed if the line says so, and what needs the real service stays `NOT TESTED`. If a person can give what is missing, such as a permission or a secret, it asks first, as the existing rules say. It never uses production or real data instead.
- **Whether each project has instructions of its own for starting and using its product (2026-12-29).** Chosen: one rule for every project, and notes in the project's `COMMANDS.md` only when they are needed. An agent writes them the first time it has to find out something that the files of the project do not say, such as a database that has to run first. They hold the command that starts the product, what has to be there first, how to see that it is ready, how to use it with test data, and how to stop it, without a secret. Only what was tried and worked is written down. If a note leads an agent wrong, the agent corrects it in the same pull request. Not chosen: only the general rule, because each session would have to find out the same things again, and a skill in every project from the start, because it is a burden for a project that starts with one command. Whether setup writes a skill stays with Step 4.5 of the roadmap.
- **Whether `/verify` has a place in the steps of an agent (2026-12-29).** Chosen: no. The agent follows the rule on using the product, and a person can start `/verify` at any time. `/verify` can save what worked as a project skill named `verify`, which Claude is then told to run before each commit. An agent moves what worked to `COMMANDS.md` instead and does not commit that skill, until Step 4.5 of the roadmap decides about skills in a project. Not chosen: asking the person to start it for High work, because the work would wait without evidence that this helps, and a project skill named `verify`, because it runs before nearly every commit and belongs to Step 4.5.
- **How an agent compares a screen with its design (2026-12-29).** Chosen: it looks at pictures and reads values. It compares a screenshot with the design for missing parts, text and layout. If the design gives values, it reads the colours, sizes, spacing and fonts from the running screen and compares them. Not chosen: only looking, because models miss most small differences, and a comparison of every pixel, because a design and a real screen almost never match and it needs a tool.
  - **Has to be fixed:** a missing or extra part, wrong text, a wrong layout, and a value that differs from the design.
  - **Acceptable:** a small difference that comes from the computer or the browser, and a value of the project's design system that conflicts with the design, which the agent names.
  - **Any other difference that is kept on purpose** goes under Tradeoffs, and the person decides.
  - **States and sizes:** those that the design shows and those that the change affects.
  - **The result** names the design and what was compared. "It looks the same" does not count.
  - **Without a design,** the agent compares with a similar screen of the project, which it names, with the design system, and with the criteria in the issue. If there is nothing to compare with, such as for the first screen of a project, it asks the person how the screen should look before it builds it.
  - **The number of rounds is not fixed,** because the rule on when an agent stops trying already covers it.
- **What the agent shows and where (2026-12-29).** Chosen: text under Verification, and pictures when something that people see on a screen changes. The text gives the command or the action and the part of the result that decides, not a whole log. If the screen existed before, there is a picture from before and one from after. A picture does not replace the text, because it does not show that something was saved. The agent uses test data and looks at every picture for secrets and personal data before it uploads it, and takes a new one if the screen changes afterwards. In a cloud session, where `gh pr` does not work, it shows the pictures in chat and says under Verification that they are not attached. Not chosen: only text, because the person could not judge how a screen looks, and the full output with pictures or a video for all work, because it is long and shows private data more easily.

The evidence for these choices is in [evidence-that-a-change-works.md](../../research/agents/evidence-that-a-change-works.md), [comparing-screens-with-designs.md](../../research/agents/comparing-screens-with-designs.md) and [evidence-and-pictures.md](../../research/pull-requests/evidence-and-pictures.md).

## What the agent filled in

- **The rules get a file of their own,** `conventions/evidence.md`. The other option was to put them under Verification in `conventions/pull-requests.md`, but that file is already long, and the rules are needed before the pull request is written.
- **Rules that agents follow, in small work, are only compared with their source,** as other documents are. The trial by a new agent stays for work that has a `plan.md`, as [now](../../../conventions/work-documents.md#planmd), because one trial took about 71,000 to 105,000 tokens.
- **A path that an automated test already takes gets one line** under Verification that names the test, although CI shows its result. Otherwise nobody can see why the agent did not use the product.
- **The notes in `COMMANDS.md` go under the heading "Using the product".** This repository gets no such heading, because it has no product yet.
- **No decision record.** The choices can be changed with one pull request, so they do not meet the first point of the [test](../../../AGENTS.md#documents), which is that a decision is hard to reverse. The reasons go under Why in the new file.
- **Which tool uses the product is up to the agent.** `/run` of Claude Code is one that it may start by itself.

## Requirements

What must always be true:

1. The rules say what evidence is: a result that was seen when the finished change was checked, with what was done and what was seen, so that someone else can repeat it.
2. They name three things that never count: code that only compiles, a result from before the last change that could affect it, and a statement by an agent or subagent that does not say what was done and seen.
3. A table says what evidence code, documents, settings and rules for agents need.
4. An agent uses the product for every change to it whose risk level is not Low, on the paths that the change affects. An automated test that takes such a path through the real product in the way a user does takes its place, and is named under Verification.
5. The rules say what the product is, so that they fit a page, a command, an API and a library.
6. If the agent has to find out something about starting or using the product that no file of the project says, it notes in `COMMANDS.md` what worked, without a secret. If a note is wrong, it corrects it in the same pull request.
7. For a screen, the agent compares a screenshot with the design, and reads the values that the design gives from the running screen. The rules say which differences have to be fixed, which are acceptable, and where one that is kept on purpose goes.
8. Without a design, the agent compares with a named screen of the project, its design system and the criteria in the issue. If there is nothing to compare with, it asks the person before it builds the screen.
9. The evidence is under Verification, in the format that exists. A change that people see on a screen also has a picture, and one from before if the screen existed.

What must not happen:

10. An agent never uses production or real data to get evidence.
11. It never uploads a picture that it has not looked at for secrets and personal data.
12. It does not commit the project skill `verify` that `/verify` can write, and no step tells it to run `/verify` or to ask a person to.
13. The rules choose no test framework and no tool for a project.

What must not change:

14. The three words `PASSED`, `FAILED` and `NOT TESTED`, their order, and the rule that a command which checked nothing is not `PASSED`.
15. The meaning of a [proof](../../../conventions/work-documents.md#planmd). The new rules link to it and do not repeat it.
16. Which tests a change needs, which [issue #189](https://github.com/vasapolrittideah/wongchon/issues/189) decides.

Edge cases and errors:

17. If the agent cannot start the product or use the whole path, it checks what it can and writes `NOT TESTED` with where it stopped and what was missing. A stand-in for an outside service is named, and what needs the real one stays `NOT TESTED`. If a person can give what is missing, it asks first.
18. If a later change can affect a result or a picture, also a fix during the review, the agent checks again or takes a new picture.
19. In a cloud session, the pictures are in chat, and a line under Verification says that they are not attached.

## Design

| File | Change |
|---|---|
| `conventions/evidence.md` | New. It holds requirements 1 to 13 and 17 to 19, with the reasons and the costs under Why |
| `conventions/pull-requests.md` | Verification links to the new file for what counts, and allows the line that names a test. "Before asking for review" gets a last point: the evidence is there and still fits the change. The sentence on what to repeat after a fix names it too |
| `conventions/agent-workflow.md` | The table of steps gets a row at the start of Verify: use the product and collect the evidence |
| `conventions/work-documents.md` | One sentence: a proof that was carried out on the finished change is evidence |
| `conventions/secrets.md` | "What the scan can miss" names pictures attached to a pull request, and says that removing the link does not delete the file |
| `conventions/cloud-sessions.md` | The table of what a cloud session cannot do gets attaching a picture |
| `AGENTS.md` and `CONTRIBUTING.md` | The lists of rules name the new file |
| `GLOSSARY.md` | The new terms Evidence and Product. The entry for Proof points to Evidence |
| `docs/decisions/0001-adapt-the-two-ai-native-sdlc-articles.md` | The row on screenshots links to the new file. The row on `/code-review` and `/verify` becomes two: `/code-review` stays Later, and `/verify` is left out as a step |
| `ROADMAP.md` | Step 4.3 is In progress. The parts of its notes that this work settles go away. The note for Step 4.5 on a skill for testing points to the notes in `COMMANDS.md` |
| `docs/research/` | The three new files. What `agents/workflow.md` says about `/verify` and pstack's skills for proving that work is done moves to the new file on evidence, so that each fact is in one place |

## Risks

1. **Agents spend tokens on checks that find nothing.** Reduced by using only the affected paths, by accepting an automated test, and by leaving out Low changes. We have not measured the cost. The trial project does.
2. **A private value in a picture becomes public.** This is the one part that a revert does not undo, because removing the link may not delete the file. Reduced by test data and by looking at each picture before the upload.
3. **A `PASSED` line gives too much confidence,** because an agent can use the product and still miss a fault. Reduced by lines that say what was done and seen, by the agent's review, and by the brief, which says what the checks could have missed.
4. **The rules for tests or the definition of done need another wording later.** Issues [#189](https://github.com/vasapolrittideah/wongchon/issues/189) and [#194](https://github.com/vasapolrittideah/wongchon/issues/194) can change this file in their own pull requests.

A revert of the pull request puts all rules back.
