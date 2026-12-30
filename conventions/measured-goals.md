# Work with a number as its goal

This file is for work that is done when a number has reached a value, such as a page that loads within 2 seconds or a build of at most 200 KB. It says what is fixed before the first change, what counts as a real gain, when the work stops and what the pull request shows.

**There is no fixed loop.** In which order you look for a cause, how many changes you try at a time and when you undo one is up to you. Changing one thing at a time is only advice: it shows most easily which change helped.

## When this applies

| Work | What applies |
|---|---|
| A number is the goal, and nobody knows at the start which change will reach it | This whole file |
| A number is the goal, and the change is already known, such as adding a missing index | Everything except the limit on changes. If the work is [not finished](#the-finished-work) with this change, the row above applies from then on, and this change does not count towards the limit |
| A limit or a value that all later work has to keep | The [quality bar](quality-bar.md). Reaching a goal adds no part to it. If the value should be kept, propose that to the person. If the bar already records this number, [record the better value](quality-bar.md#a-value-that-must-not-get-worse) as usual |
| A new feature that also has to meet a number | An acceptance criterion with [a test](tests.md#tests-for-the-criteria), as for any feature |

That nobody knows which change will help does not make the work medium. The [two questions](issues.md#work-size) on the work size decide that as usual. If there is a `plan.md`, it names the parts that may change, and not each change to try.

## Before the first change

These four things stand in the issue, whatever the work size. A `spec.md` links to them and does not repeat them.

| What | Where in the issue | Who settles it |
|---|---|---|
| **The target:** which number, and the value to reach | An acceptance criterion | The person. If they named no value, measure first, propose one and [wait for a yes](work-documents.md#recording-a-yes) |
| **What must not get worse:** another number that could suffer, such as the use of memory | An acceptance criterion, with the value that is still allowed | You propose it, and tell the person in chat. The person can change it |
| **The way of measuring:** the command, the data, the computer, the number of runs, the values from before the work, and the [other case](#the-finished-work) for the end | Context | You choose it |
| **The limit:** how many changes you will try at most | Context | You propose it, and tell the person in chat. The person can change it. If nothing speaks for another number, propose 10 |

```markdown
## Context

Measured with `mise run bench:orders`, with 20 orders in the test database, on
the computer of @account-name, five runs of each version in turn. Before the
work: 2.9, 3.0, 3.1, 3.1 and 3.4 s. The other case for the end is 2,000 orders.
At most 10 changes are tried.

## Acceptance criteria

- [ ] The orders page loads within 2.0 s, as the median of these runs.
- [ ] The server uses at most 300 MB of memory while the page loads, also as the
      median.
```

- **Measure what the person means.** The case has to show the problem that the issue describes. If it does not, change the case and not the code.
- **Check that the target can be proven.** It has to be farther from the old median than the farthest old value is. If it is not, choose a number that varies less, such as a count of instructions. More runs do not help, because this rule does not find smaller gains with them.
- **If the target counts only with real users,** choose a measurement that you can do before the merge, and propose a target for that one. What only real users can show stays [`NOT TESTED`](issues.md#ticking-the-acceptance-criteria) until after the merge.
- **If you change the way of measuring later,** correct the issue, tell the person, and measure the [code without your work](#the-finished-work) again. Values that were measured in different ways are never compared. If the new way changes what the target means, [ask first](../AGENTS.md#when-to-ask).
- **The target needs no automated test,** and neither does what must not get worse, because a test of a number that varies would fail now and then. The [last measurement](#the-finished-work) takes its place.
- **Behaviour stays the same** unless the issue says otherwise. Where no test covers it, [write one first](agent-workflow.md#behaviour-that-no-test-covers).

## What counts as a real gain

Measure the old and the new version **in turn**, on the same computer and in the same way, **at least five times each**. Then compare:

> **It is a real gain if the new median is better than the old one by more than the distance from the old median to the old value that is farthest from it.**

For example, the old version took 2.9, 3.0, 3.1, 3.1 and 3.4 s. The median is 3.1 s, and the farthest value is 0.3 s away. A new median of 2.7 s is a real gain, because it is 0.4 s better. One of 2.9 s is not.

- **Something is clearly worse** by the same rule in the other direction.
- **A number that does not vary,** such as the size of a file, is measured once for each version. Every difference in it is real. If it turns out to vary, measure it like the others.
- **A statistical test can take the place of this rule** if the project has a tool for it and the issue names it before the first change.

These are never a real gain:

- **A result that came after measuring the same change again,** because the first one did not pass. The number of runs is fixed before the start. Repeat a comparison only if something disturbed it, such as another program that was running, and then repeat all of it. Write down what disturbed it and the values that you dropped.
- **A change that only fits the measured case,** such as a stored answer for exactly the data that the command uses.
- **A change to the command, the data or what is counted.**

## The finished work

1. **Every change to improve the number that stays has shown a real gain** over the version without it. Changes that help only together need one comparison. If each could help by itself, compare each one, also if you measured them together before. Take out every other such change, also one that does no harm. If it is good for another reason, such as simpler code, it is [other work](issues.md#one-issue-in-each-session).
2. **Measure the result anew** once the work is finished: the code without your work against the finished code. The code without your work is the commit of `main` that your branch contains, which this prints:

   ```bash
   git merge-base origin/main HEAD
   ```

   If your branch was updated on GitHub, get the update first. Measure both versions with the same command, also if your branch added or changed it. Never add up the gains of single changes. As with all [evidence](evidence.md#what-counts), measure again after a later change that could affect the result. An update from `main` counts only if what it brought could do so.
3. **Measure the other case,** a realistic one that you did not use while you chose your changes, such as 2,000 orders instead of 20. Measure both versions with the same number of runs. It must not be clearly worse. If you change the code because of it, it is no longer unused, so take another one afterwards. If there is only one case, such as the size of a build, say so instead.

**The work is finished** if the new median of this last measurement reaches the target, the result is a real gain, the other case is not clearly worse, and the median of what must not get worse is within its value in the issue. A criterion can ask for more, such as every run within the value. If one of these is missing, go on until the limit.

## When to stop

A change counts towards the limit once you have measured it, whether it helped or not. Several changes that you measure together count as one, and comparing them one by one afterwards does not count again.

| Situation | What to do |
|---|---|
| A comparison shows that the target is reached | Try nothing more, also if you have ideas. Do the three steps for the [finished work](#the-finished-work) |
| The limit is reached, but the work is not finished | Stop and ask the person |
| You have no idea left before the limit | Stop and ask the person. Say what you measured the rest of the number to consist of, such as 1.4 of 2.3 s in one query. That it cannot get better is not enough |

These changes are not failed attempts at a problem, so they do not count towards the [three attempts](agent-workflow.md#when-a-problem-does-not-give-way). A check that does not pass on the way, such as a failing test, is a problem like any other.

**When you ask,** first do the same three steps. Say how far the number has come, and which ideas are left. The person chooses:

- **Accept what was reached.** [Write in the issue](work-documents.md#recording-a-yes) what the person accepted, also if no criterion names it, such as that the other case got worse. Change each criterion that is not met. Open an issue for the rest if it is still wanted.
- **Go on** with a new limit. The count starts at zero again.
- **[Cancel](cancelled-work.md) the work.**

Never lower the target yourself. Never open the pull request as finished before the [work is finished](#the-finished-work) or the person has accepted what was reached.

## What to write down

- **While the work goes on,** a [progress note](agent-workflow.md#failed-attempts) also says how many changes you have tried. It names each one that you took out in one line, with its values before and after. The count goes on in a new session. A comparison that you repeated because something disturbed it gets a line too.
- **In the pull request,** the lines under [Verification](pull-requests.md#verification) give the last measurement: the command, the number of runs, both medians, the difference that was needed, the result of the other case, and what must not get worse. If you repeated it, also say what disturbed it, and give the values that you dropped. A result that the person accepted although the work is not finished is a `PASSED` line that says what is missing and who accepted it. It also goes under Tradeoffs. A change that you took out goes under Tradeoffs only if the rules on [failed attempts](agent-workflow.md#failed-attempts) ask for it.

```markdown
- PASSED: `mise run bench:orders`, five runs of each version in turn on the
  same computer. The median went from 3.1 to 1.9 s. A real gain needed more than 0.3 s.
- PASSED: the same with 2,000 orders, which was not used during the work: from 7.2 to 6.8 s.
- PASSED: the server used 240 MB of memory while the page loaded, as the median. 300 MB are allowed.
```

**Why:** each step that this file fixes meets an exception in [principle 2](../docs/principles.md#2-strict-about-results-free-in-the-way-of-working). A model cannot guess the target, the limit or when a person wants to be asked. The measurements before and after are themselves the evidence. A fixed loop meets none of them as a whole. It did help in the only direct test that we found: Claude Opus 4.7 went from 5 to 11 valid results in 12 runs, but its parts were not tested apart, and another model hardly gained. If the trial project shows that agents need more order, the loop is the next thing to try.

The result needs proof because claims about speed are often not true. In one study, 57.3% of 1,343 pull requests by agents gave only reasoning or nothing for their claim, and of 82 that were measured and analysed, 32 were faster and 22 slower. The rule for a real gain uses the same measure of noise as the [quality bar](quality-bar.md#a-value-that-must-not-get-worse), so that there is one to remember. In our own simulation with five runs each, it accepted 4.7% of the comparisons without a difference and found 69.4% of the gains of two standard deviations. Of 20 changes that did nothing, at least one passed in 61% of the cases, which is why the result is measured anew. The other case is there because gains were smaller on hidden cases in one study: 37.8% instead of 58.0% in one of its two sets of tasks, and 34.3% instead of 38.5% in the other.

There is a limit because agents judge badly by themselves that nothing more can be done. One said so and later improved its own result. The limit counts changes, because an agent can count them more surely than time or tokens. The five runs, the limit of 10, and which four things the issue holds are guesses that the trial project will test. We found no study that compares such limits or places. The cost is one more file to read for such work, with about 13,100 characters, which we guess is 3,300 tokens, and the time for at least 20 runs at the end. The rule also misses gains that are smaller than the noise. See [agents/work-towards-a-measured-number.md](../docs/research/agents/work-towards-a-measured-number.md) and [tooling/comparing-varying-measurements.md](../docs/research/tooling/comparing-varying-measurements.md).
