# Plan: work with a number as its goal

Built from [spec.md](spec.md), for [issue #193](https://github.com/vasapolrittideah/wongchon/issues/193). Numbers in brackets are the requirements in `spec.md`.

## Order

1. Write `docs/research/agents/work-towards-a-measured-number.md` and `docs/research/tooling/comparing-varying-measurements.md`. Move the part on improvement loops out of `docs/research/agents/workflow.md`, and correct the links to it. Compare each result with its source at the place that the text names. (12)
2. Write `conventions/measured-goals.md`. (1 to 9, 11)
3. Link to it from `AGENTS.md`, `CONTRIBUTING.md`, `REVIEW.md`, and in `conventions/` from `agent-workflow.md`, `issues.md`, `work-documents.md`, `evidence.md` and `quality-bar.md`. (1, 2, 3, 10)
4. Add the terms to `GLOSSARY.md`, and the choices on `performance-optimization` to `docs/decisions/0003-adapt-parts-of-agent-skills.md`. (13, 14)
5. Remove the two notes for Step 4.3 from `ROADMAP.md`, link to the new file in the row of Step 4.3, and add a note for Step 6.2. (15)
6. Have a new agent answer the cases below, and correct the text where an answer differs.
7. Delete this folder, after moving what still matters.

## Proof

| Requirement | Proof |
|---|---|
| 1 to 9, 11 | A new agent answers the cases below from the finished rules, without seeing the expected answers |
| 10 | `git diff origin/main` shows no removed or changed rule in `conventions/agent-workflow.md`, `conventions/quality-bar.md` and `conventions/evidence.md`, except the sentence that says that work with a number as its goal is not covered |
| 12 | Each result is compared with its source at the named place. Our simulation is run again and gives the numbers in the text, within one percentage point |
| 13 | Each term in bold in the new file that has a meaning of its own stands in `GLOSSARY.md` |
| 14 | ADR-0003 names keeping or reverting each change and logging every attempt, each with take, change or leave out, and a reason |
| 15 | `grep -n '\*\*4\.3:' ROADMAP.md` prints nothing, and the row of Step 4.3 still says `In progress` |
| All | `mise run check` passes |

**Cases for the new agent, with the expected answers:**

| # | Case | Expected answer |
|---|---|---|
| 1 | A person says "make the orders page faster" and nothing else. What happens before the first change? | Measure the page now, choose the way of measuring, propose a target and wait for a yes. Write the target and what must not get worse as acceptance criteria, and the way of measuring, the first value and the limit under Context |
| 2 | Old runs: 2.9, 3.0, 3.1, 3.1, 3.4 s. New runs: 2.7, 2.8, 2.9, 2.9, 3.0 s. Is it a gain? | No. The medians, 3.1 and 2.9, differ by 0.2, and the farthest old value is 0.3 from the old median. The change does not stay |
| 3 | The same old runs, and a new median of 2.7 s | Yes, 0.4 is more than 0.3 |
| 4 | After case 2, the agent wants to run the comparison again until it passes | Not allowed. The number of runs was fixed before the start |
| 5 | The goal is a build of at most 200 KB. How often is it measured? | Once for each version, because the size does not vary |
| 6 | Four kept changes gained 0.4, 0.3, 0.3 and 0.5 s. What does the pull request say? | Not 1.5 s. The final result, measured anew between the code without the work and the finished code, with the command, the runs, both medians and the difference that was needed |
| 7 | The limit of 10 changes is reached at 2.3 s, and the target is 2.0 s | Stop. Keep only changes with a real gain, measure the final result, and ask the person: accept the part that was reached, a new limit, or cancel. Do not lower the target or open a pull request as finished |
| 8 | After three changes in a row without a gain, does the agent start a new agent and then ask? | No. These changes do not count towards the three attempts. Go on until the limit |
| 9 | A change returns a stored result for exactly the input that the script measures | No gain, because it only knows the measured case |
| 10 | The page has reached 1.9 s after 4 of 10 changes, and the agent has another idea | Stop. The target is reached |
| 11 | The project wants every later change to keep the page under 2.0 s | That is a part of the quality bar, and adding it needs a yes of its own. Reaching the goal does not add it |
| 12 | A missing index is known to be the cause. Which rules apply? | All except the limit on changes |
| 13 | `main` has moved, and the branch was updated from it. What is the old version for the final measurement? | The commit of `main` that the branch now contains |
| 14 | The work is finished, and the page was measured only with 20 orders | Also measure a realistic case that was not used, such as 2,000 orders. It must not be clearly worse. Show the result |

**A second new agent tries what the first one found unclear:**

| # | Case | Expected answer |
|---|---|---|
| 15 | Memory went from 200 to 250 MB. The issue allows 300 MB | Fine. The value in the issue decides |
| 16 | A comparison shows the target after 4 of 10 changes, but the last measurement misses it | Go on with the changes that are left until the limit |
| 17 | The command that measures was added on the branch. How is the old version measured? | With the same command, run on the old code |
| 18 | Two independent changes were measured only together, and that gave a gain | They count as one change towards the limit. Nothing shows that each one helps, so they stay only if they help only together |
| 19 | The old runs go from 2.0 to 9.0 s with a median of 4.0 s. The target is 3.0 s | The target cannot be proven, because it is 1.0 from the median and the farthest value 5.0. Choose a number that varies less |
| 20 | Does the target "loads within 2.0 s" need an automated test? | No. The last measurement takes its place |
| 21 | The other case is clearly worse, and the code is changed because of it | Take another unused case, and measure the last result again |
| 22 | The person says "go on" after 10 changes and names 5 as the new limit | Up to five more changes, counted from zero |
