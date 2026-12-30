# Spec: when the work on an issue is done

For [issue #194](https://github.com/vasapolrittideah/wongchon/issues/194). This is a draft: the sections Requirements, Design and Risks follow once the choices below are settled.

## To confirm

1. **How does the definition say which points apply only to some kinds of work?**

## What a person decided

| Question | Chosen | Not chosen | Who and when |
|---|---|---|---|
| What does "done" refer to? | Two points with names of their own. "Ready to merge": the agent's part is complete, and the person decides. "Done": merged, the issue closed, every acceptance criterion settled, and cleaned up | Only the pull request that is ready to merge. Only the merge. The release | @vasapolrittideah, 2026-12-30 |
| Where does the definition stand? | In `conventions/merging.md`. "Before merging" becomes the definition of "ready to merge", and "done" gets a section of its own there. The other files link to it, and `AGENTS.md` says when to read it | A new file. `conventions/handoffs.md`. `conventions/agent-workflow.md` | @vasapolrittideah, 2026-12-30 |
| When is work done if a criterion can only be checked after the merge? | The agent checks it in the clean-up if it can. Otherwise it opens an issue of its own for the check, and the first work counts as done. The box of the criterion stays unticked, with a link to that issue. If the check fails, the fix gets a new issue, as `conventions/handoffs.md` says | Not done until the check. Done as soon as the person accepts the open criterion at the merge | @vasapolrittideah, 2026-12-30 |
| What happens to an acceptance criterion that nobody can ever check? | The agent asks as soon as it knows, goes on with work that does not depend on the answer, and has the answer before it asks for review. The person changes the criterion, drops it, accepts that it stays unproven, or cancels the work. If the person accepts it, the box stays unticked, and the issue records the reason and the yes. A person who said to go on without a permission or a key has already accepted it, so the agent does not ask again | The agent goes on, and the person decides at the merge. The agent drops the criterion by itself | @vasapolrittideah, 2026-12-30 |

## What the comparison showed

Compared on 2026-12-30, at commit `bb311cb`: `AGENTS.md`, `REVIEW.md`, and in `conventions/` the files `handoffs.md`, `pull-requests.md`, `merging.md`, `issues.md`, `agent-workflow.md`, `evidence.md`, `tests.md`, `quality-bar.md`, `measured-goals.md`, `work-documents.md`, `cancelled-work.md` and `vulnerability-reports.md`.

| # | Kind | What the rules say today |
|---|---|---|
| 1 | Contradiction | "Finished" has several ends. `AGENTS.md` and "Drafts" in `pull-requests.md` open the pull request when the work is finished, so before the review. "Stopping with unfinished work" in `agent-workflow.md` calls it finished when only the decision to merge is left. `handoffs.md` ends an issue at the merge. "Archiving the sessions" in `merging.md` asks for the clean-up too |
| 2 | Contradiction | "Before merging" in `merging.md` wants every comment resolved and every `NOT TESTED` line accepted by the person. `pull-requests.md` leaves a disagreement about a `(blocking)` comment open for the decision brief, which the person gets when the pull request is ready. So such a pull request can never be ready before the person decides, and the list mixes the agent's part with the person's |
| 3 | Contradiction | The row Verify → Deploy in `handoffs.md` repeats a part of "Before merging" without its exceptions: a change that skips the agent's review, an old failure that the person accepts, and a fix in private, for which the check cannot run |
| 4 | Contradiction | A criterion that can only be checked after the merge. "Archiving the sessions" lets an issue count as finished with a criterion that stays open for an accepted reason, and links to a section in which "only after the merge" is one of the reasons. The same file says that a session must not be archived before such a criterion is checked |
| 5 | Gap | If that check fails after the merge, `issues.md` only says to tell the person. `handoffs.md` asks for a new issue, but neither links to the other |
| 6 | Contradiction | A criterion that nobody can ever check, such as when an outside service was shut down. `evidence.md` tells the agent to say so and go on. "Ticking the acceptance criteria" in `issues.md` tells it to stop and ask when a criterion is not met, and names no case for this one |
| 7 | Gap | A criterion that the agent could check, but a person said to go on without the missing permission or key. `evidence.md` allows `NOT TESTED`. The reasons in `issues.md` do not include it, so "Before merging" stops the merge |
| 8 | Gap | "Before asking for review" does not name three things that other files ask for by then: that work with a number as its goal is finished, that a weakened test or check has its yes, and the look for a lasting lesson |
| 9 | Gap | "Recording a yes" in `work-documents.md` has no row for a changed acceptance criterion, although a change of its meaning always needs a yes |
| 10 | Gap | The definition of a finished issue in `merging.md` covers an issue with a pull request and a cancelled one. It leaves out a parent issue, work without an issue and a vulnerability that is fixed in private |
| 11 | Contradiction | `cancelled-work.md` says that cancelled work ends before it is finished. `merging.md` calls a cancelled issue finished once it is closed and its branch is removed |
| 12 | Gap | `agent-workflow.md` describes the way to the merge, but its table goes on with the clean-up. No row names the check of a criterion after the merge |
