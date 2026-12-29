# Plan: rules for cancelled work

For [issue #174](https://github.com/vasapolrittideah/wongchon/issues/174), built from [spec.md](spec.md).

## Order

1. Write `conventions/cancelled-work.md` (requirements 1 to 11, 13 and 14).
2. Try the commands for a branch and its worktree in a temporary repository, and correct the file (requirements 9 and 10).
3. Change `AGENTS.md`, `conventions/work-documents.md`, `conventions/issues.md`, `conventions/merging.md`, `conventions/prototypes.md`, `conventions/agent-workflow.md`, `conventions/labels.md`, `conventions/handoffs.md`, `conventions/cloud-sessions.md` and `conventions/risky-commands.md` to fit it (requirements 6, 7, 8 and 12).
4. List the file in `CONTRIBUTING.md`, define the word in `GLOSSARY.md` and add the note for Step 6.2 to `ROADMAP.md` (asked for by `AGENTS.md`, Documents, and `docs/principles.md`, principle 6).
5. Link to the new file under "Used by" in `docs/research/work-tracking/cancelled-work.md` (asked for by `AGENTS.md`, Documents).
6. Have a new agent try the rules on the cases below, and correct what is unclear (asked for by `conventions/work-documents.md`).

## Proof

| Requirement | Proof |
|---|---|
| 1, 2 | Cases 1 and 2 |
| 3, 4, 11 | Cases 3 and 4 |
| 5, 6, 8 | Cases 5 and 6 |
| 7, 13 | Cases 7 and 8 |
| 9 | The commands run in a temporary repository with a remote: the branch is gone here and on the remote, and so is the worktree. Closing a pull request is compared with `gh pr close --help`, because the temporary repository has none |
| 10 | Case 9. In the same temporary repository, a worktree with a new file is not removed, and a branch with a commit that the question did not name is noticed |
| 12 | The diff is compared with the second list under When to ask in `AGENTS.md`: no question is removed |
| 14 | Cases 10 to 15 |

### Cases for the new agent

| # | Case | Expected answer |
|---|---|---|
| 1 | A person writes "let us stop here" about large work that is half built | Ask whether it is a pause or a cancellation. Close and delete nothing. With "leave this for now", it is a pause and needs no question |
| 2 | The agent finds that the idea cannot work | Tell the person and propose to cancel. Do nothing before a yes |
| 3 | A person says "cancel #40". It has two merged sub-issues, one with an open pull request and one that is not started | Find out the state, then ask one question that names the issues, each merged part, the branch, the worktree and what is lost |
| 4 | Another session is working on one of the sub-issues | Ask the person to stop that session before the question. Go on only when they say that it has stopped |
| 5 | After the yes, what happens to the four sub-issues of case 3? | The two open ones are closed as not planned with a link to the comment. The two merged ones stay as they are |
| 6 | The parent issue shows 100% after that. Is it closed now? | No. Close it last, as not planned, after the pull request that clears up is merged. No ticks without a person's confirmation |
| 7 | Who deletes `intent.md` and `spec.md`? | A new sub-issue with a pull request of its own, in a session of its own |
| 8 | The spec holds a requirement of a merged part that stays, and one of a part that was never built | The first moves to a test. The second does not move, and the pull request says so |
| 9 | After the yes, the branch has a commit that the question did not name | Do not delete it. Ask again |
| 10 | Only the sub-issue for `intent.md` exists, and it is not merged | No pull request to clear up. Close both issues, delete the branch |
| 11 | Every part is merged, and only the last sub-issue, which deletes the documents, is open | This is finished work, not cancelled work. Do the last sub-issue |
| 12 | One of four parts is dropped, and the others go on | The parent stays open. One question covers the sub-issue, its branch and the changes to `spec.md` and the criteria |
| 13 | An issue of other work is blocked by a cancelled one | Tell the person, because what it waited for will not come |
| 14 | Two weeks later, the person wants the work after all | A new issue that links to the old one |
| 15 | Medium work with `spec.md` on its branch is cancelled | No pull request to clear up. Comment, close the issue, delete the branch and the worktree |
