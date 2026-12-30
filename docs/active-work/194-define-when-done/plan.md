# Plan: when the work on an issue is done

Built from [spec.md](spec.md), for [issue #194](https://github.com/vasapolrittideah/wongchon/issues/194). Numbers in brackets are the requirements in `spec.md`.

## Order

1. Write `docs/research/work-tracking/definitions-of-done.md`. Compare each statement with its source, and each result of a study with the place that the text names. (16)
2. In `conventions/merging.md`, turn "Before merging" into "Ready to merge" and add "Done" after it. Take the sentence on a finished issue out of "Archiving the sessions". (1 to 5, 10, 14)
3. In `conventions/issues.md`, rewrite the cases under "Ticking the acceptance criteria", and add the exception for an issue that is only a check. Make `conventions/evidence.md` and "Recording a yes" in `conventions/work-documents.md` fit. (6 to 8)
4. In `conventions/pull-requests.md`, add the three missing checks and make "Drafts" and "Comments" fit. (4, 9)
5. Replace the repeated conditions in `conventions/handoffs.md` and `conventions/agent-workflow.md` with links. (11)
6. Correct the links to "Before merging", and "finished" and "done" where they name another point, in the other files that the spec names. (12)
7. Change `AGENTS.md`, `GLOSSARY.md`, ADR-0003 and `ROADMAP.md`. Look first whether another issue for Step 4.3 is open. (15, 17, 18)
8. Have a new agent answer the cases below, and correct the text where an answer differs.
9. Delete this folder, after moving what still matters. The list of gaps goes in the pull request, with what was done about each.

## Proof

| Requirement | Proof |
|---|---|
| 1 to 7, 9, 10 | A new agent answers the cases below from the finished rules, without seeing the expected answers |
| 2 | Each of the six results has a link that can be reached from "Ready to merge" in at most two steps. The pull request names the path for each under Verification |
| 8, 15, 17 | `grep` finds the new row, the new lines and the two terms |
| 11 | `git diff origin/main` shows that the conditions are gone from the two rows of `conventions/handoffs.md`, and links in their place |
| 12 | `grep -rniE 'finished\|is done'` over `AGENTS.md`, `REVIEW.md`, `CONTRIBUTING.md`, `GLOSSARY.md` and `conventions/`. Each hit is compared with the three meanings in the spec |
| 13 | Every point of the old "Before merging" and of the old sentence on a finished issue is compared with the new text. None is lost, except those that the spec changes |
| 14 | The section "Done" says it, and `grep -n '4\.4' ROADMAP.md` still shows the note on what "published" means |
| 16 | Each statement is compared with the page that it links to |
| 18 | `gh issue list --state open` shows no other issue for Step 4.3, and `grep -n '\*\*4\.3:' ROADMAP.md` prints nothing |
| All | `mise run check` passes |

**Cases for the new agent, with the expected answers:**

| # | Case | Expected answer |
|---|---|---|
| 1 | The review has ended, everything is resolved, the boxes are ticked and `check` passes. The person has not answered yet. Is the work done? | No. It is ready to merge, and the agent passes on the brief |
| 2 | The author and the reviewing agent disagree about one `(blocking)` comment after round three. Everything else is complete. Is the pull request ready to merge? | Yes, as far as the agent is concerned. The comment stays open and is in the brief under "What to decide". The person settles it first, the agent writes that under the comment and resolves it, and only then comes the merge |
| 3 | A reviewer in the team chose "Request changes" and has not come back | Not ready to merge |
| 4 | The pull request is merged and the issue is closed. The worktree is still there | Not done, because the clean-up is missing |
| 5 | A criterion says that real users see the page within 2 seconds. That takes three weeks of data | The box stays unticked, with a `NOT TESTED` line. After the merge, open an issue that says how and from when to check, and link to it at the criterion. After the clean-up, the work is done |
| 6 | The check from case 5 passes three weeks later | Comment with the result, tick the box in the first issue, close the issue for the check. No pull request is needed |
| 7 | The check from case 5 fails | Comment with the result, open a new issue for the fix that links to the old one, close the issue for the check. Do not reopen the first issue |
| 8 | During the build, the agent learns that the outside service for one criterion was shut down for good | Ask the person now, and go on with work that does not depend on it. Have the answer before asking for review. The person can change, drop or accept the criterion, or cancel the work. Record the yes in the issue |
| 9 | The person says "go on without the test key" for one criterion | Do not ask again. The box stays unticked, the issue records the yes, and the line under Verification says `NOT TESTED` |
| 10 | A criterion asks whether the text is friendly, which only a person can judge | Unticked, with `NOT TESTED` and what to look at. The person accepts it with the merge. No issue for a check |
| 11 | A criterion is not met, and the agent could still meet it, but it would take a day | Meet it, or stop and ask. It is no reason to leave the box open |
| 12 | All sub-issues of a parent issue are closed. Is the parent done? | Not yet. A person checks its criteria, the agent ticks them after a yes in chat, and the person closes it |
| 13 | A pull request without an issue corrects a typo. When is it done? | When it is merged and cleaned up. The points on the issue, the criteria and the skipped review do not apply |
| 14 | A person cancelled the work, the issue is closed as not planned and the branch is removed. Is it done? | No, cancelled work is closed and never done. The sessions can be archived |
| 15 | The change is merged, but no version with it has been released. Is it done? | Yes, a release is not part of it |
| 16 | An agent weakened a test after a yes, and is about to ask for review. What does it look at for this? | That the yes is recorded, and that Tradeoffs names the test |
| 17 | A fix in private is merged and the clone is deleted. Is it done? | Not before the advisory is published |
