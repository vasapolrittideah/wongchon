# Spec: when the work on an issue is done

@vasapolrittideah said yes to this file and to `plan.md` on 2026-12-30.

For [issue #194](https://github.com/vasapolrittideah/wongchon/issues/194). What will be done, in which order, and what proves it is in [plan.md](plan.md).

## What a person decided

| Question | Chosen | Not chosen | Who and when |
|---|---|---|---|
| What does "done" refer to? | Two points with names of their own. "Ready to merge": the agent's part is complete, and the person decides. "Done": merged, the issue closed, every acceptance criterion settled, and cleaned up | Only the pull request that is ready to merge. Only the merge. The release | @vasapolrittideah, 2026-12-30 |
| Where does the definition stand? | In `conventions/merging.md`. "Before merging" becomes the definition of "ready to merge", and "done" gets a section of its own there. The other files link to it, and `AGENTS.md` says when to read it | A new file. `conventions/handoffs.md`. `conventions/agent-workflow.md` | @vasapolrittideah, 2026-12-30 |
| When is work done if a criterion can only be checked after the merge? | The agent checks it in the clean-up if it can. Otherwise it opens an issue of its own for the check, and the first work counts as done. The box of the criterion stays unticked, with a link to that issue. If the check fails, the fix gets a new issue, as `conventions/handoffs.md` says | Not done until the check. Done as soon as the person accepts the open criterion at the merge | @vasapolrittideah, 2026-12-30 |
| What happens to an acceptance criterion that nobody can ever check? | The agent asks as soon as it knows, goes on with work that does not depend on the answer, and has the answer before it asks for review. The person changes the criterion, drops it, accepts that it stays unproven, or cancels the work. If the person accepts it, the box stays unticked, and the issue records the reason and the yes. A person who said to go on without a permission or a key has already accepted it, so the agent does not ask again | The agent goes on, and the person decides at the merge. The agent drops the criterion by itself | @vasapolrittideah, 2026-12-30 |
| How does the definition say which points apply only to some kinds of work? | One list. A point that applies only to some work says so itself. A short table covers only work whose end is different, such as a parent issue | A list for each kind of work. One list, with a written reason for each point that does not apply | @vasapolrittideah, 2026-12-30 |

## What the agent filled in

1. **Three words, each with one meaning.** "Finished" is the change that is built and not reviewed yet, as in "evidence that a finished change works". "Ready to merge" and "done" are the two points. Another option was to replace "finished" everywhere, which would touch many rules that are right.
2. **"Before merging" gets the new name "Ready to merge",** and the seven files that link to it are corrected. The other option was to keep the old heading, but a reader looks for the words that the rules use.
3. **"Ready to merge" holds only what the agent can bring about.** A `(blocking)` comment that the rules leave to the person stays open and is named in the decision brief. The person settles it, the agent writes the answer under the comment and resolves it, and then the merge can happen. With the yes to the merge, the person accepts each `NOT TESTED` line, each criterion that stays open and an old failure.
4. **The list before the review stays where it is.** "Ready to merge" links to it as one point. The three missing checks go in that list.
5. **An issue for a check after the merge** says how to check, from which day, and which criterion of which issue it belongs to. It has no pull request, so it is an exception to "one issue leads to one pull request". It is done when a comment gives the result and it is closed. If the check passed, the agent also ticks the box in the first issue. If it failed, it opens an issue for the fix.
6. **A criterion that only a person can judge, or that depends on an outside system that no test can reach,** stays as it is today: unticked, and accepted with the merge. No issue is opened for it.
7. **The yes to a changed, dropped or unproven criterion** goes in the issue that holds the criterion, on the line after the risk.
8. **Cancelled work is never done.** It is closed. The conditions for that stay the same.
9. **A fix in private is done** when it is merged, the clone is deleted and the advisory is published, because publishing is the last of its steps.
10. **An open question about archiving the sessions does not keep the work from being done.** The agent asks it afterwards.
11. **No decision record.** The choices are easy to change later, so they do not meet the test for one. What we took from the definition of done of agent-skills goes in ADR-0003, which already holds such lists.

## Requirements

What must always be true:

1. `conventions/merging.md` says in one section when a pull request is ready to merge, and in the next one when the work on an issue is done. An agent can check each point.
2. The two sections cover evidence, tests, the quality bar, proven findings, the security review, review commands and work with a number as its goal, with links and without repeating the rules.
3. "Ready to merge" has no point that only the person can bring about.
4. The rules say what the person accepts with the yes to the merge, and how an open `(blocking)` comment is settled before it.
5. Work counts as done only when the pull request is merged, the issue is closed, every acceptance criterion is settled and the clean-up is finished.
6. "Ticking the acceptance criteria" in `conventions/issues.md` names every case in which a box stays unticked, and what the agent does in each. A criterion that nobody can ever check leads to a question as soon as the agent knows, and `conventions/evidence.md` agrees.
7. A check that is only possible after the merge happens in the clean-up or gets an issue of its own. If it fails, the fix gets a new issue.
8. "Recording a yes" has a row for a changed, dropped or unproven criterion.
9. "Before asking for review" also names the goal of work with a number, the yes for a weakened test or check, and the look for a lasting lesson, each with its condition.
10. A table names the end of a parent issue, an issue that is only a check, work without an issue, a fix in private and cancelled work.

What must not happen:

11. Two files list the conditions for the same point. `handoffs.md` and `agent-workflow.md` link to the two sections instead, and `agent-workflow.md` goes to the end of the work and names the check after the merge.
12. A file uses "finished" or "done" for another point than the ones above, where that could mislead an agent.

What must not change:

13. Who decides the merge, the rounds of the review, the rules on late fixes, what blocks a merge, and the steps of the clean-up.
14. A release is part of neither point. Step 4.4 of the roadmap decides when one counts as published.

The rest of the change:

15. `AGENTS.md` says when to read the two sections, and to ask about a criterion that nobody can ever check.
16. `docs/research/work-tracking/definitions-of-done.md` holds the outside facts, with the place of each result of a study.
17. `GLOSSARY.md` has "done" and "ready to merge".
18. `ROADMAP.md` marks Step 4.3 as done, names Step 4.7 as the current step, and has a note for Step 6.2 that says what to test.

## Design

**`conventions/merging.md`** starts with these two sections:

| Section | Holds |
|---|---|
| Ready to merge | A numbered list for the last commit: the points before the review were checked, and repeated after fixes as that section says. The agent's review has ended, unless the change skips it. Comments are answered and resolved, except those that the rules leave to the person. No "Request changes" is open. The branch has the latest `main` and `check` passes. The title and the description fit. Each criterion is ticked, or open for a reason in `issues.md`. No line says `FAILED`, except the old failure that is allowed today. The decision brief fits the last commit and names everything that is open. Below the list: what the person settles and accepts |
| Done | A numbered list: merged and closed, each criterion settled, cleaned up. Then the table of requirement 10, and one sentence on releases |

**"Ticking the acceptance criteria"** gets a table in place of its bullets on open boxes:

| Case | Box | What the agent does |
|---|---|---|
| Checked on the latest commit, and met | Ticked | |
| Not met | Unticked | Stops and asks |
| Nobody can ever check it | Unticked, unless the person changes or drops it | Asks as soon as it knows, and has the answer before it asks for review |
| A person said to go on without what the check needs | Unticked | Records the yes |
| Only possible after the merge | Unticked, with a link to the issue for the check if there is one | Checks in the clean-up, or opens that issue |
| Only a person can judge it, or it depends on an outside system | Unticked | Says why under Verification. The person accepts it with the merge |

**Other files:**

| File | Change |
|---|---|
| `conventions/pull-requests.md` | The three missing checks before the review. "Drafts" and the settling of open comments fit the new words |
| `conventions/handoffs.md` | The rows Verify → Deploy and Deploy → Maintain link to the two sections. A failed check after the merge is named where a new issue is asked for |
| `conventions/agent-workflow.md` | The introduction, the rows for the last steps, and the sentence that calls the work finished before the merge |
| `conventions/evidence.md`, `conventions/work-documents.md`, `conventions/cancelled-work.md`, `conventions/issues.md`, `conventions/repository-settings.md`, `conventions/cloud-sessions.md`, `REVIEW.md` | Links, the new row for a yes, the exception for an issue that is only a check, and the words "finished" and "done" |
| `AGENTS.md`, `GLOSSARY.md`, `ROADMAP.md`, `docs/decisions/0003-adapt-parts-of-agent-skills.md` | As in requirements 15, 17 and 18, and point 11 above |

## Risks

The risk level is High, because the change decides when agents call their work finished. A revert of the one pull request takes everything back.

1. **An agent leaves a criterion open too easily,** with "only possible after the merge" as an excuse. Each open box needs one of the named reasons, a line under Verification and a place in the brief, and the reviewing agent compares them.
2. **The issue for a check is never picked up.** It is open and says from which day the check is possible, but nothing reminds anyone. The note for Step 6.2 counts this.
3. **A changed list loses a condition that was there.** The plan compares every old point with the new text.
4. **A list alone may not stop an agent from claiming too early.** We found no study that tests a definition of done. The review by another agent and the person's decision stay as they are.
5. **More questions to the person,** about criteria that nobody can check. We expect them to be rare: on 2026-12-30, none of the 74 closed issues with ticked boxes in this repository had an open one.

## What the comparison showed

Compared on 2026-12-30, at commit `bb311cb`: `AGENTS.md`, `REVIEW.md`, and in `conventions/` the files `handoffs.md`, `pull-requests.md`, `merging.md`, `issues.md`, `agent-workflow.md`, `evidence.md`, `tests.md`, `quality-bar.md`, `measured-goals.md`, `work-documents.md`, `cancelled-work.md` and `vulnerability-reports.md`.

| # | Kind | What the rules say today | Solved by |
|---|---|---|---|
| 1 | Contradiction | "Finished" has several ends. `AGENTS.md` and "Drafts" in `pull-requests.md` open the pull request when the work is finished, so before the review. "Stopping with unfinished work" in `agent-workflow.md` calls it finished when only the decision to merge is left. `handoffs.md` ends an issue at the merge. "Archiving the sessions" in `merging.md` asks for the clean-up too | Requirements 1, 2 and 12 |
| 2 | Contradiction | "Before merging" in `merging.md` wants every comment resolved and every `NOT TESTED` line accepted by the person. `pull-requests.md` leaves a disagreement about a `(blocking)` comment open for the decision brief, which the person gets when the pull request is ready. So such a pull request can never be ready before the person decides, and the list mixes the agent's part with the person's | Requirements 3 and 4 |
| 3 | Contradiction | The row Verify → Deploy in `handoffs.md` repeats a part of "Before merging" without its exceptions: a change that skips the agent's review, an old failure that the person accepts, and a fix in private, for which the check cannot run | Requirement 11 |
| 4 | Contradiction | A criterion that can only be checked after the merge. "Archiving the sessions" lets an issue count as finished with a criterion that stays open for an accepted reason, and links to a section in which "only after the merge" is one of the reasons. The same file says that a session must not be archived before such a criterion is checked | Requirements 5 and 7 |
| 5 | Gap | If that check fails after the merge, `issues.md` only says to tell the person. `handoffs.md` asks for a new issue, but neither links to the other | Requirement 7 |
| 6 | Contradiction | A criterion that nobody can ever check, such as when an outside service was shut down. `evidence.md` tells the agent to say so and go on. "Ticking the acceptance criteria" in `issues.md` tells it to stop and ask when a criterion is not met, and names no case for this one | Requirement 6 |
| 7 | Gap | A criterion that the agent could check, but a person said to go on without the missing permission or key. `evidence.md` allows `NOT TESTED`. The reasons in `issues.md` do not include it, so "Before merging" stops the merge | Requirement 6 |
| 8 | Gap | "Before asking for review" does not name three things that other files ask for by then: that work with a number as its goal is finished, that a weakened test or check has its yes, and the look for a lasting lesson | Requirement 9 |
| 9 | Gap | "Recording a yes" in `work-documents.md` has no row for a changed acceptance criterion, although a change of its meaning always needs a yes | Requirement 8 |
| 10 | Gap | The definition of a finished issue in `merging.md` covers an issue with a pull request and a cancelled one. It leaves out a parent issue, work without an issue and a vulnerability that is fixed in private | Requirement 10 |
| 11 | Contradiction | `cancelled-work.md` says that cancelled work ends before it is finished. `merging.md` calls a cancelled issue finished once it is closed and its branch is removed | Requirement 10 |
| 12 | Gap | `agent-workflow.md` describes the way to the merge, but its table goes on with the clean-up. No row names the check of a criterion after the merge | Requirement 11 |
