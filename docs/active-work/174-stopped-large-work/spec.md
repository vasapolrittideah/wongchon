# Spec: what happens to the documents, issues and branches of cancelled work

Accepted by @vasapolrittideah on 2026-12-29, together with `plan.md`.

For [issue #174](https://github.com/vasapolrittideah/wongchon/issues/174). The evidence is in [work-tracking/cancelled-work.md](../../research/work-tracking/cancelled-work.md).

## What a person decided

@vasapolrittideah settled all three choices on 2026-12-29.

**What happens to the parts that are already merged?** The person decides for each part, and the agent proposes to keep only what is useful without the rest. Kubernetes removed all code of an enhancement that it withdrew halfway, while Rust kept what was useful by itself. Not chosen: everything stays, and everything is taken out.

**In which pull request are `intent.md` and `spec.md` deleted?** In that of a new sub-issue of the parent, only for clearing up. Each issue still has one pull request that does what the issue says. The cost is one more issue. Not chosen: an open sub-issue that gets new content, and a pull request for the parent issue as an exception.

**Does one yes cover the whole cancellation?** Yes. One question names every issue, merged part, branch and worktree, and what is lost for good. The yes covers only what the question names. The merge of each pull request still needs its own yes. Not chosen: one question for the issues and one for each branch.

## What the agent filled in

- **The word is "cancelled", not "stopped".** The rules already use "stopping with unfinished work" for a pause, and an agent could mix up the two. The other option was "stopped", as in the title of the issue.
- **The rules get a file of their own,** `conventions/cancelled-work.md`. The other option was a section in `conventions/work-documents.md`, which is read for all medium and large work, while work is rarely cancelled.
- **The file covers small and medium work too,** because its issue, branch and worktree need the same steps. Such work has no documents on `main`.
- **The parent issue is closed last,** as not planned, after the pull request that clears up is merged. Until then it shows that something is left to do. The other option was to close it at once.
- **Merged sub-issues stay closed as completed,** because their work was done, even if it is taken out later.
- **The reason and the result are in one comment on the parent issue.** GitHub counts a sub-issue closed as not planned as completed, so the parent can show 100%, and only the comment tells what happened. The other option was a decision record each time. One is written only if the decision meets the test for it.
- **Taking out a merged part is a sub-issue of its own,** with its own risk level, before the documents are deleted. The documents may still be needed to take it out.
- **A branch without a pull request is not kept by opening one.** The question says that its commits can be lost for good. The other option was to open a pull request and close it at once, only so that GitHub keeps the commits.
- **A vulnerability that is fixed in private is left out.** It has no issue and no files, and the maintainer closes its advisory.
- **The first try by a new agent added these:** another session is stopped before the question and not after it, because it would add commits that the question does not name. The question also names the new sub-issues, and the yes counts as asking for them. The comment lists what the yes covers, so that a new session can go on. The session that finishes the last sub-issue closes the parent. An open sub-issue that only deletes the documents is used instead of a new one. One dropped part has a section of its own.
- **The second try added these:** a session that takes over finds the yes in the comment, and the general rule on risky commands does not end it. A sub-issue that takes out a merged part leaves `spec.md` as it is. For a dropped part, the correction of `spec.md` is written in the description of the sub-issue that will make it.
- **The third and fourth try were about one dropped part:** the comment goes on its own sub-issue and holds the changes to `spec.md` and the criteria. The sub-issue that takes the part out corrects `spec.md`, or otherwise the next one that builds something.
- **Sessions of a cancelled issue can be archived,** after the usual question, when the issue is closed and its branch and worktree are removed. The rule for archiving asked for a merged pull request, which such an issue never has.
- **No decision record.** A later pull request can change these rules, so they are not hard to reverse.

## Requirements

What must always be true:

1. The rules say what cancelled work is and how it differs from paused work. If the agent cannot tell which one a person means, it asks.
2. Only a person cancels work. An agent may propose it.
3. Before the question, the agent finds out the state of every sub-issue, every merged part, every branch and worktree of the work, and whether another session is working on one of them.
4. The question names the issues that will be closed, what happens to each merged part, and each branch and worktree that will be deleted, with what is lost for good. The yes covers only that.
5. A comment on the parent issue, or on the issue if there is no parent, records the yes, the reason, what was learned and what happens to each merged part.
6. Open sub-issues are closed as not planned, each with a link to that comment. Merged ones stay closed as completed.
7. A new sub-issue of the parent deletes the folder in `docs/active-work/` in a pull request of its own. What still matters moves first. What described only parts that were not built does not move, and the pull request says so.
8. The parent issue links to the last versions of `intent.md` and `spec.md`. The agent closes it as not planned after everything else is done, and ticks no criterion that a person has not confirmed.
9. The rules give the steps and the commands for removing a branch and its worktree after the yes, with and without a pull request.

What must not happen:

10. The agent does not delete a commit, a changed file or an ignored file that the question did not name. If something new has appeared since the question, it asks again. It never uses `--force`.
11. The agent does not remove a worktree in which another session is still working.

Existing behaviour that must not change:

12. Every point where an agent asks first stays, including the merge of each pull request. Nothing changes for finished or paused work.
13. A session still works on one issue only, so clearing up gets a session of its own.

Edge cases and errors:

14. The rules cover these cases: `intent.md` is not merged yet, only `intent.md` is merged, every part is already merged, only some of the sub-issues are cancelled, other work is blocked by a cancelled issue, and a person changes their mind later.

## Design

- **`conventions/cancelled-work.md`** is new. It has the difference from a pause, the question, the steps for the issues, for the documents and for the branch with its worktree, the special cases and the reasons.
- **`AGENTS.md`** gets a line in the reading list. The list under When to ask gets "cancel work" beside closing an issue without doing the work, with a link.
- **`conventions/work-documents.md`** says under Deleting them that cancelled large work follows the new file, and its first table names this case.
- **`conventions/issues.md`** says in the steps for parent issues and in the rules on the status what differs for cancelled work.
- **`conventions/merging.md`** links to the steps for the branch where it says to delete nothing and ask, and says when a cancelled issue is finished.
- **`conventions/prototypes.md`** links to the new file for a result that ends the work, and keeps only what is special about a prototype.
- **`conventions/agent-workflow.md`** gets a row in the table of steps, and a line that tells a pause from a cancellation. **`conventions/labels.md`** links to the new file.
- **`conventions/handoffs.md`** names the exception for closing a parent issue. **`conventions/cloud-sessions.md`** gets the command that closes a pull request. **`conventions/risky-commands.md`** names cancelling work as a step with a rule of its own for the yes.
- **`CONTRIBUTING.md`** lists the file. **`GLOSSARY.md`** defines "cancelled work". **`ROADMAP.md`** gets a note for Step 6.2.

## Risks

The riskiest comes first. A revert of the pull request puts every rule back, but not a branch that an agent has deleted by following them.

1. **Work is deleted that somebody still needs.** The question names each branch and what is lost, and the agent compares the branch with the question before it deletes it.
2. **An agent takes a pause for a cancellation.** Only a person cancels, and the agent asks when it is not sure.
3. **The clearing up is never done,** and the documents stay on `main`. The parent issue stays open until then. A check for this is already noted for Step 5.2 of the roadmap.
4. **The rules are rarely used,** so a mistake in them is found late. A new agent tries them on made-up cases before the merge.
