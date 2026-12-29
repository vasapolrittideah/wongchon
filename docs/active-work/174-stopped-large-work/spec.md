# Spec: what happens to the documents, issues and branches of cancelled work

For [issue #174](https://github.com/vasapolrittideah/wongchon/issues/174). The evidence is in [work-tracking/cancelled-work.md](../../research/work-tracking/cancelled-work.md).

## To confirm

**1. What happens to the parts that are already merged?** Cancelled large work can leave merged parts on `main`, such as a table that no page uses.

- Evidence: Kubernetes removed all code of an enhancement that it withdrew halfway. Rust kept what was useful by itself. Unused code can do harm years later, as at Knight Capital. We found no study on features that were cancelled halfway.
- If the choice is wrong: unused code stays and later work builds on it, or something useful is taken out.
- Options: (a) the person decides for each part, and the agent proposes to keep only what is useful without the rest. (b) Everything stays. (c) Everything is taken out.
- Proposal: (a).

**2. In which pull request are `intent.md` and `spec.md` deleted?** The parent issue has no pull request of its own, and the sub-issue that would have deleted the folder will never be built.

- Evidence: agents tend to follow a document that is out of date, so the files cannot stay on `main`. This is about our own rules, and no outside source settles it.
- If the choice is wrong: the files stay on `main` longer than needed, or an issue ends up with a pull request that does something else than it says.
- Options: (a) a new sub-issue of the parent, only for clearing up, with a pull request of its own. (b) An open sub-issue gets new content. (c) The parent issue gets a pull request, as an exception.
- Proposal: (a). Each issue still has one pull request that does what the issue says. The cost is one more issue.

**3. Does one yes cover the whole cancellation?** `AGENTS.md` asks for a yes before closing an issue without doing the work and before deleting work that is not merged.

- Evidence: the rule for a prototype that ends the work already asks for both in one question. People tend to approve without reading when they are asked often.
- If the choice is wrong: a person overlooks something in a long question, and work is lost, or answers many small questions.
- Options: (a) one question that names every issue, merged part, branch and worktree. The yes covers only what it names. (b) One question for the issues and one for each branch.
- Proposal: (a). The merge of the pull request that clears up still needs its own yes.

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
- **`conventions/merging.md`** links to the steps for the branch where it says to delete nothing and ask.
- **`conventions/prototypes.md`** links to the new file for a result that ends the work, and keeps only what is special about a prototype.
- **`conventions/agent-workflow.md`** gets a row in the table of steps, and a line that tells a pause from a cancellation. **`conventions/labels.md`** links to the new file.
- **`CONTRIBUTING.md`** lists the file. **`GLOSSARY.md`** defines "cancelled work". **`ROADMAP.md`** gets a note for Step 6.2.

## Risks

The riskiest comes first. A revert of the pull request puts every rule back, but not a branch that an agent has deleted by following them.

1. **Work is deleted that somebody still needs.** The question names each branch and what is lost, and the agent compares the branch with the question before it deletes it.
2. **An agent takes a pause for a cancellation.** Only a person cancels, and the agent asks when it is not sure.
3. **The clearing up is never done,** and the documents stay on `main`. The parent issue stays open until then. A check for this is already noted for Step 5.2 of the roadmap.
4. **The rules are rarely used,** so a mistake in them is found late. A new agent tries them on made-up cases before the merge.
