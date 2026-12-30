# Spec: work with a number as its goal

@vasapolrittideah said yes to this file and to `plan.md` on 2026-12-30, and later that day to the row on automated tests.

For [issue #193](https://github.com/vasapolrittideah/wongchon/issues/193). What will be done, in which order, and what proves it is in [plan.md](plan.md).

## What a person decided

@vasapolrittideah decided all of these on 2026-12-30.

| Question | Chosen | Not chosen |
|---|---|---|
| Does work with a number as its goal, such as a faster page, get a rule of its own? | A rule only for its result: what is fixed before the start, and what is proven at the end. How the agent works in between is free | No rule. A fixed loop that measures, changes one thing, keeps or reverts it and logs each attempt |
| What is fixed before the first change, and where is it written? | Always in the issue, for every work size: the target, the way of measuring with the value from before the work, what must not get worse, and when to stop | Always in `spec.md`. The target in the issue and the way of measuring in `spec.md` |
| How is a real gain told from noise? | One simple rule: measure the old and the new version in turn, at least five times each. It is a gain if the medians differ by more than the farthest old value lies from the old median | Leaving the method to the agent. Always a statistical test with at least ten runs each |
| Where is a change without a clear gain written down? | Where the existing rules on failed attempts say | A table of every change in the pull request. A file of its own, such as `PERF.md` |
| When does the agent stop if it has not reached the target? | At a limit on the number of changes, which stands in the issue. The agent proposes it before the start, and the person can change it | The agent's own judgement. A fixed number in the rule |
| Does the agent also measure one realistic case that it did not use while it chose its changes? | Yes, once, on the finished work. The case must not be clearly worse, and the pull request shows its result. It is left out if there is only one case, such as the size of a build | No such measurement |
| Does the target also need an automated test? | No. The last measurement takes the place of a test for the target and for the numbers that must not get worse. Behaviour still needs its tests | A test in CI for every target |

## What the agent filled in

The first eight were part of the proposals in chat that the person answered, but the answers did not name them. The others are new here.

1. **Without a target from the person,** the agent measures first, proposes a target and waits for a yes.
2. **The agent chooses the way of measuring.** If it changes that way later, it measures the start again.
3. **The final result is measured anew,** from the code without the work to the finished code. Gains of single changes are never added up. In our simulation, 20 changes that do nothing led to at least one false gain in 61% of the cases.
4. **A number that does not vary is measured once,** such as the size of a file.
5. **A statistical test may take the place of the simple rule** if the issue names it before the start.
6. **A change without a real gain is not in the finished work.** Changes that help only together are measured as one. Another option was to keep a change that simplifies the code. That is other work, so it is left out.
7. **Such a change does not count towards the three attempts** after which an agent stops, because several of them are part of the work.
8. **The proposed limit is 10 changes** if nothing speaks for another number. This is a guess. The agent stops at once when the target is reached, and may stop before the limit if it has no idea left, but then says what it measured the remaining value to consist of. When it stops without the target, it asks the person: accept the part that was reached, go on with a new limit, or cancel.
9. **The rules get a file of their own,** `conventions/measured-goals.md`. The other option was a section in `conventions/agent-workflow.md`, which every agent reads for every issue.
10. **The target and what must not get worse are acceptance criteria.** The way of measuring, the first value and the limit stand under Context in the issue.
11. **If the change that will help is already known,** such as adding a missing index, everything applies except the limit.
12. **That nobody knows which change will help does not make the work medium** by itself.
13. **`plan.md`, if there is one, names the parts that may change** and not each change to try.
14. **A change that only knows the measured case is no gain,** and neither is one of the script, the data or what is counted.
15. **No decision record.** The choices are easy to change later, so they do not meet the test for one. What we took from `performance-optimization` goes in ADR-0003, which already holds such lists.

## Requirements

What must always be true:

1. The rules say that work with a number as its goal has rules for its result and no fixed loop, and for each step that they fix, which exception in principle 2 it meets.
2. They say when they apply, and where they end and the quality bar begins.
3. They name the four things that the issue holds before the first change, and who settles each.
4. They define a real gain so that two agents with the same measurements reach the same answer.
5. They say that the finished work holds only changes with a real gain, how the final result is measured, and that one more case is measured that the agent did not use while it chose its changes.
6. They say when the agent stops, and what it does if the target is not reached.
7. They say what the pull request shows, and that the last measurement takes the place of an automated test for the numbers.

What must not happen:

8. An agent lowers the target, or opens a pull request as finished, without the target and without a yes.
9. A gain counts that comes from another way of measuring, from the measured case alone, or from measuring again until the result fits.

What must not change:

10. The rules on failed attempts, on when an agent stops trying, on the quality bar and on evidence keep their meaning. The new file links to them and does not repeat them.

Edge cases:

11. The rules cover a number that does not vary, a gain that is smaller than the noise, a target that shows only with real users, a `main` that moves during the work, and work that goes on in another session.

The rest of the change:

12. `docs/research/` holds the outside facts that the choices rely on, with the place of each result.
13. `GLOSSARY.md` has the new terms that people could misread.
14. ADR-0003 says what is taken, changed or left out of `performance-optimization`, with the reasons.
15. `ROADMAP.md` has no note left for Step 4.3 on this subject, has a note for Step 6.2 that says what to test, and keeps Step 4.3 `In progress`.

## Design

**`conventions/measured-goals.md`,** the new file, has these sections:

| Section | Holds |
|---|---|
| When this applies | A table: a number as the goal, a known change, a limit for all work, a feature with a limit on a number |
| Before the first change | The four things, where each stands in the issue, and who settles it, with an example |
| What counts as a real gain | The simple rule with an example, and what never counts |
| The finished work | Which changes stay, and the final measurement |
| When to stop | The target, the limit, no idea left, and the question to the person |
| What to write down | Notes between sessions, and the lines in the pull request |
| Why | The reasons, the costs and the guesses, with links to the research |

**A real gain** uses the same measure of noise as the allowed difference in `conventions/quality-bar.md`, so that there is one to remember.

**The code without the work** is the commit of `main` that the branch contains, from `git merge-base origin/main HEAD`. This stays right when the branch is updated.

**Other files:**

| File | Change |
|---|---|
| `AGENTS.md`, `CONTRIBUTING.md` | A line that says when to read the new file |
| `conventions/agent-workflow.md` | Rows in the table of steps, with the exception in principle 2. A link in place of the sentence that such work is not covered |
| `conventions/issues.md`, `conventions/work-documents.md` | Where the four things stand, and where a yes to a proposed target goes |
| `conventions/evidence.md`, `conventions/quality-bar.md`, `REVIEW.md` | A link where a reader would look for the rule |
| `conventions/tests.md`, `REVIEW.md` | The numbers of such work need no test |
| `docs/research/agents/work-towards-a-measured-number.md` | What tools prescribe, and what studies of agents found. The part on improvement loops moves here from `docs/research/agents/workflow.md` |
| `docs/research/tooling/comparing-varying-measurements.md` | How much measurements vary, how tools compare them, and our simulation |
| `docs/decisions/0003-adapt-parts-of-agent-skills.md`, `GLOSSARY.md`, `ROADMAP.md` | As in requirements 13 to 15 |

## Risks

The risk level is High, because the change adds a rule that agents follow in later work. A revert of the one pull request takes everything back, and no other rule depends on it.

1. **The agent chooses a way of measuring that makes the target easy.** The issue holds it before the first change, so the person can object, and the final measurement uses the same one.
2. **The simple rule misses small gains or accepts false ones.** In our simulation with five runs each, 4.7% of the comparisons without a difference counted as a gain, and 31% of the gains of two standard deviations were missed. Real noise can be worse. The final measurement lowers the first risk, and a statistical test is allowed.
3. **The limit of 10 ends the work too early or costs too much.** The person can change it before the start and at the end.
4. **The rules slow down small work.** They are in a file of their own that is read only for such work, and a known change needs no limit.
