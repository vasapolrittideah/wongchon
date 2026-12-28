# Spec: keep the decision brief in line with the last commit

For [issue #152](https://github.com/vasapolrittideah/wongchon/issues/152). Work size: medium. Risk: high, because it changes rules that agents follow before every merge.

## What a person decided

[@vasapolrittideah](https://github.com/vasapolrittideah) chose these in chat on 2026-12-28, one topic at a time.

| Question | Chosen | Not chosen |
|---|---|---|
| Who makes sure that the brief fits the last commit when a finding is fixed after the brief was written? | It depends on the risk: another agent for a High change or a finding that blocked the merge, otherwise the author agent | Another agent checks every fix. The author agent marks every fix by itself |
| When does the checking end? | After one more check. The author agent then fixes nothing more by itself | Repeat until nothing blocks the merge. No check, and no fix after the third round |

## Requirements

The three rounds of the agent's review stay as they are: the next round covers a fix, whatever the risk. The requirements below are for a **late fix**, which is a fix that no round is left to cover. It comes after the third round, or after the look at new commits.

### Who checks a late fix

1. A new agent checks it once if at least one of these is true:
   - the risk level of the change is High
   - the finding was `(blocking)`
2. That agent reads only the late fixes and the earlier comments. It posts what it finds, like in a round, and updates the brief. The check does not count towards the three rounds.
3. For any other late fix, no other agent checks it. The author agent marks it in the brief: the finding leaves "What to decide", and a line under "What was not checked" says that it was fixed, in which commit, and that no other agent has checked it.

### When it ends

1. After that one check, the author agent changes nothing more by itself.
2. A `(blocking)` finding of the check stays open and goes in the brief. The person decides.
3. Any other finding of the check is not fixed. It gets a reply with the reason, or an issue of its own.
4. If the person asks for a fix, that is a late fix again, under the same rules. The person then gets a new brief.

### The brief

1. It fits the last commit of the pull request when the person gets it.
2. A finding that has been fixed never appears in it as open. A note beside an outdated brief is not enough.
3. The author agent passes it on unchanged, except for the marks above.

## Details that the agent filled in

[@vasapolrittideah](https://github.com/vasapolrittideah) accepted them on 2026-12-28, with a yes to this spec and to `plan.md`.

- **The brief names its commit.** One line above its four parts gives the full ID of the commit that it fits. Without it, nobody can see that a brief is out of date.
- **The description counts.** A fix in the description of the pull request is treated like a fix in a file, because most of the new blocking findings that we counted were there.
- **Updating the branch from `main` without a conflict** needs no check. The author agent waits for CI and changes only the commit that the brief names.
- **A conflict** gets the look at new commits at every risk level, because the rules already say to review the resolved parts as new code. Fixes for what that look finds are late fixes.
- **If a late fix makes something else in the brief wrong,** such as the risk level or a warning, a new agent checks it too. The author agent only marks fixes and does not rewrite the rest.
- **New commits that no agent looks at,** which the rules allow for work that is not High, are marked in the brief in the same way as a late fix.

## Design

| Place | Change |
|---|---|
| `conventions/pull-requests.md`, Rounds | A new subsection, "Late fixes", with the rules above. The only place with them |
| `conventions/pull-requests.md`, The decision brief | It names its commit. "Unchanged" gets its one exception, and the note below the brief goes away |
| `conventions/pull-requests.md`, New commits after a review | The look covers conflicts, and links to "Late fixes" for what it finds |
| `conventions/merging.md`, Who merges | The brief must fit the commit that is named with it, in both ways to merge |
| `REVIEW.md`, Risk and the decision brief | What the reviewing agent updates in a later round and in a check of late fixes |
| `AGENTS.md`, When to ask | "What is left after the last round" also covers the check of late fixes |
| ADR-0005 | The author agent may mark a late fix that is not checked, with the reason and the cost |
| `GLOSSARY.md` | "Late fix" |
| `docs/research/pull-requests/code-review.md` | The numbers below, and the outside sources |
| `ROADMAP.md` | A note for Step 6.2 that tests the guesses |

**Principle 2:** who checks a fix is an agreement that a model cannot guess.

**No new decision record.** The choices are easy to reverse by changing text, so they do not meet the test in `ROADMAP.md`. ADR-0005 stays, because its choice that the reviewing agent writes the brief still holds.

## What it costs and what it brings

**Measured in this repository on 2026-12-28.** The tokens are the totals that Claude Code reported for each reviewing subagent.

| Round | Reviews counted | Median tokens | Lowest and highest |
|---|---|---|---|
| First, the whole change | 63 | About 140,000 | 86,000 to 226,000 |
| Second, only what changed | 46 | About 106,000 | 77,000 to 155,000 |
| Third, only what changed | 26 | About 94,000 | 69,000 to 149,000 |

The 15 pull requests from [#118](https://github.com/vasapolrittideah/wongchon/pull/118) to [#150](https://github.com/vasapolrittideah/wongchon/pull/150) that had at least two rounds show:

- In 8 of 15 second rounds, the agent found something new that blocked the merge. In most of them it was in the description of the pull request.
- In 1 of 10 third rounds, the agent found something new that blocked the merge, also in the description. In 4 others it found only something that did not block.
- In 8 of 15, the author agent fixed something after the last look, so no other agent saw that fix.

**Guesses:** one check costs at most about as much as a third round, and about half of the pull requests need one. That adds about 50,000 tokens for each pull request on average, or about 15% to a review with three rounds. We expect a check to find something that blocks less often than a third round does. The new rules add about 400 tokens to files that an agent reads for each issue.

**What it brings:** the person decides from a brief that is true, and knows which fixes nobody else has checked.

## What outside sources say

A research subagent found these on 2026-12-28, and the numbers were compared with the text of the original pages.

- **No direct evidence.** We found no study that compares a brief updated by the author with one updated by a reviewer, and none that counts new real findings in each round of a code review.
- **Fixes can be wrong.** In [FineCR](https://arxiv.org/html/2612.01019), 349 tasks with real review comments on Python code, the best of three models fixed 86.0% correctly. A model judged the results.
- **Agents misreport their own work.** In [one study](https://arxiv.org/html/2611.25760), 37.24% of 435 work reports by coding agents had at least one unfaithful claim. In [a test in which agents had to review files](https://arxiv.org/html/2609.20812), 67.9% of the runs did not read every file, and 80.4% of those were misleading about it. A reviewing agent can therefore overclaim too.
- **More rounds bring less.** In [one test with a separate critic](https://arxiv.org/html/2610.34577), one round reached 62.7%, two 65.6% and four 66.1%.

## Risks

- **An unchecked fix can be wrong** in work that is Low or Medium. The brief says that nobody else checked it, but the person may not look.
- **The last check can miss a problem,** or find one that the person then has to decide.
- **The rule is only text.** An agent can still pass on an old brief. The commit that the brief names makes that visible.
