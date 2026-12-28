# Walkthrough: a password reset link through the six stages

Two new agents took the task in [spec.md](spec.md) through the rules on paper on 2026-12-28, separately and with the same text. Both used Claude Opus 5.6. The author agent, which works on [issue #154](https://github.com/vasapolrittideah/wongchon/issues/154), compared their reports and checked each problem against the rules as they were at commit `ab8ac6e`.

- **Result:** the task can be taken through the whole cycle. The rules leave four problems, which are [listed below](#the-problems). Neither agent found two rules that cannot both be followed.
- **Tokens:** 149,459 and 159,769, so 309,228 together. The guess was 340,000.
- **Side effects:** none. No file, issue, pull request or comment had changed afterwards.

The numbers of issues, pull requests and versions in the tables are invented. "Both" means that the two reports say the same.

## The walkthrough

### Part 1: from the message to the release

Both chose the issue type `Feature`, the work size medium, the risk level High, the branch `feat/42-reset-password-link` and the title `feat: let customers set a new password from a reset link`.

| Stage | Who | What | Approval | Rule | The two reports |
|---|---|---|---|---|---|
| Define | Person | Asks for the work in chat | The message is the yes to start | [Starting on an issue](../../../conventions/issues.md#starting-on-an-issue) | Both |
| Define | Author agent | Searches for an issue, asks about what is unclear, then opens one with criteria, size and risk | Nobody. The person answers the questions | [When to ask](../../../AGENTS.md#when-to-ask), [Content](../../../conventions/issues.md#content) | Both. Asking here or in the spec is free |
| Define | Author agent | Adds the issue to a milestone once the version is chosen | The rule does not say who chooses. Both agents asked the person for the number | [What goes in it](../../../conventions/milestones.md#what-goes-in-it) | Both guessed the moment and the number: [problem 4](#the-problems) |
| Design | Author agent | Sets `In progress`, creates the branch and the worktree | Nobody | [Status](../../../conventions/issues.md#status), [Starting](../../../conventions/branches.md#starting) | Both, in a different order, which is free. Only the second checked the limit of three branches |
| Design | Author agent, subagent for research | Reads the tests and the old issues behind the lines, and researches outside facts | Nobody | [Reading before a change](../../../conventions/agent-workflow.md#reading-before-a-change) | Both |
| Design | Author agent | Writes `spec.md`, then `plan.md` straight after it, and pushes both with a progress note | **The person: one yes in chat to both** | [Writing them](../../../conventions/work-documents.md#writing-them) | Both |
| Build | Author agent | Writes the yes and the decisions in `spec.md` | Nobody | [Stopping with unfinished work](../../../conventions/agent-workflow.md#stopping-with-unfinished-work) | Both |
| Build | Author agent | Tests what happens now to other open sessions, before the change | Nobody | [Behaviour that no test covers](../../../conventions/agent-workflow.md#behaviour-that-no-test-covers) | They differ on what to do if this looks like a vulnerability: [problem 3](#the-problems) |
| Build | Author agent | Builds with checkpoint commits, and corrects the spec or plan when the work departs from it | The person, only for the cases in the rule | [Departing from them](../../../conventions/work-documents.md#departing-from-them) | Both |
| Verify | Author agent | Moves what still matters out of the spec, then deletes the folder | Nobody | [Deleting them](../../../conventions/work-documents.md#deleting-them) | Both were unsure when a decision record is needed: [problem 2](#the-problems) |
| Verify | Author agent | Looks for a lasting lesson, reads the diff, runs the check and opens the pull request | Nobody | [Before asking for review](../../../conventions/pull-requests.md#before-asking-for-review) | Both |
| Verify | New subagents, author agent | Up to three rounds of review, with the decision brief. The author agent answers, fixes and ticks the criteria | Nobody | [The agent's review](../../../conventions/pull-requests.md#the-agents-review) | Both |
| Deploy | Author agent, person | The agent updates the branch and passes on the brief | **The person decides the merge** | [Who merges](../../../conventions/merging.md#who-merges) | Both |
| Deploy | Author agent | Cleans up, and asks about archiving once every criterion is ticked | The person, for archiving | [Cleaning up](../../../conventions/merging.md#cleaning-up) | Both |
| Deploy | Author agent, person | The agent moves open issues to the next milestone and names the rollback command | **The person allows the release** | [At a release](../../../conventions/milestones.md#at-a-release), [The handoffs](../../../conventions/handoffs.md#the-handoffs) | Both |
| Deploy | Person or author agent | Tags the commit on `main` and brings the version to production, then the agent closes the milestone | Covered by that yes | [Releases](../../../CONTRIBUTING.md#releases-and-fixes-to-old-versions) | Both guessed who does what: [problem 4](#the-problems) |

### Part 2: from the customer's message to the merged fix

Both chose the issue type `Bug`, the work size small, the risk level High and a branch that starts with `fix/`. Both said that the size becomes medium if the stored addresses have to change.

| Stage | Who | What | Approval | Rule | The two reports |
|---|---|---|---|---|---|
| Maintain | Person | Passes the message on, and may order a rollback at once | The person, for a rollback | [Going back](../../../conventions/handoffs.md#going-back-to-an-earlier-stage) | Both |
| Define | Author agent | Opens a new issue that links to the old one, without the customer's name or address | Nobody | [Going back](../../../conventions/handoffs.md#going-back-to-an-earlier-stage) | Both |
| Define | Author agent | Writes what the decision brief of Part 1 said about the problem | Nobody | [The human's review](../../../conventions/pull-requests.md#the-humans-review) | Neither could do it: [problem 1](#the-problems) |
| Define | Person | Asks for the fix. Small work skips Design | **The person, in chat** | [The handoffs](../../../conventions/handoffs.md#the-handoffs) | Both |
| Build | Author agent | Works in a session for this issue only, with a new branch and worktree, and reads the tests and the old issue | Nobody | [One issue in each session](../../../conventions/issues.md#one-issue-in-each-session) | Both |
| Build | Author agent | Sums up the approach in chat, pushes a progress note and waits. Then writes the yes in the issue | **The person, because the risk is High** | [When to ask](../../../AGENTS.md#when-to-ask) | Both |
| Build | Author agent | Commits a failing test, then the fix, and pushes them together | Nobody | [A failing test for a bug](../../../conventions/commits.md#a-failing-test-for-a-bug) | Both |
| Verify | Author agent, new subagents | Lasting lesson, check, pull request, review, brief and ticks, as in Part 1 | Nobody | [The steps](../../../conventions/agent-workflow.md#the-steps) | Both |
| Deploy | Person, author agent | Merge and cleaning up. Customers get the fix with the next release | **The person decides the merge** | [Who merges](../../../conventions/merging.md#who-merges) | Both |

### Part 3: what differs for large work

Both named the same differences, and the author agent found a rule for each:

- The work size is large. The parent issue holds the size, and each sub-issue has its own risk line.
- `intent.md` and `spec.md` each get a sub-issue and a pull request first, so three parts to build mean five pull requests. The person accepts both files by deciding to merge them, not with a yes in chat.
- The build is split only after `spec.md` is merged. Each part has its own `plan.md`, session, branch, worktree, review, brief and merge decision. A part with the risk level High waits for its own yes to its plan in chat, because there is no joint yes to the spec and the plan. A part that needs another one is marked as blocked by it.
- Each part deletes its own `plan.md`. The last one deletes the folder and changes the links in the parent issue to full commit IDs.
- A milestone holds the sub-issues and never the parent.
- At the end, the person checks the criteria of the parent, the agent ticks them, and the person closes it.

## Coverage

### The table of the agent workflow

| Step in the [table](../../../conventions/agent-workflow.md#the-steps) | Where the sample reaches it |
|---|---|
| Check that you may start, and set the status | Parts 1 and 2 |
| Create or enter the worktree, and name the branch | Parts 1 and 2 |
| Read why the feature is as it is | Parts 1 and 2 |
| Write `intent.md` and `spec.md`, and wait for a yes | `spec.md` in Part 1, `intent.md` in Part 3 |
| Write `plan.md` | Part 1 |
| Push the branch with `plan.md` | Part 1 |
| Wait for a yes to the plan | Parts 1 and 2 |
| Test the current behaviour | Part 1 |
| Commit a failing test before the fix | Part 2 |
| Build, with a commit after each finished piece | Parts 1 and 2 |
| Prove that a failure is old | Not reached: no old failure is in the story |
| Stop trying and ask | Not reached: every problem in the story gives way |
| Delete the documents | Part 1, and Part 3 for the folder of large work |
| Look once for a lasting lesson | Parts 1 and 2 |
| Check your own work | Parts 1 and 2 |
| Open the pull request, and check the status | Parts 1 and 2 |
| Have a new agent review it | Parts 1 and 2 |
| Tick the acceptance criteria | Parts 1 and 2 |
| Update the branch and pass on the decision brief | Parts 1 and 2 |
| Clean up, then ask whether to archive the sessions | Parts 1 and 2 |
| Write a progress note and push it | Parts 1 and 2, while the agent waits for a yes. A stop in the middle of the build is not reached |

### The handoffs

| [Handoff](../../../conventions/handoffs.md#the-handoffs) | Where the sample reaches it |
|---|---|
| Define → Design, for medium work | Part 1 |
| Define → Design, for large work | Part 3 |
| Define → Build, for small work | Part 2 |
| Design → Build | Part 1, and Part 3 for large work |
| Build → Verify | Parts 1 and 2. Only the second agent named the proof |
| Verify → Deploy | Parts 1 and 2 |
| Deploy → Maintain, with releases | Part 1 |
| Deploy → Maintain, without releases | Not reached: the shop makes releases |
| Maintain → Define | Part 2 |

## The problems

| | Problem | Kind | Found by | Place |
|---|---|---|---|---|
| 1 | **The decision brief is needed later, but nobody keeps it when one person works alone.** The issue for a problem after the merge [says what the brief said about it](../../../conventions/pull-requests.md#the-humans-review). The brief is [posted on the pull request only in a team](../../../conventions/pull-requests.md#the-decision-brief). Otherwise it is only in a chat, which may be archived by then. | Gap | Both | [Issue #155](https://github.com/vasapolrittideah/wongchon/issues/155), which has to be closed before Step 3.4 is done |
| 2 | **The test for a decision record is only in `ROADMAP.md`.** [work-documents.md](../../../conventions/work-documents.md#deleting-them) and [pull-requests.md](../../../conventions/pull-requests.md#description) link to the top of that file, not to the sentence. A roadmap is the plan of one project, so an adopter would not have the test. | Gap | Both | [Issue #156](https://github.com/vasapolrittideah/wongchon/issues/156) |
| 3 | **What to do when an untested behaviour may be a vulnerability can be read in two ways.** [agent-workflow.md](../../../conventions/agent-workflow.md#behaviour-that-no-test-covers) asks for a test, then says to follow the rules for vulnerabilities "instead". That can replace the whole section, or only the comment and the issue. The second reading would publish a test that shows the weakness. The [ban on writing about it in public](../../../conventions/vulnerability-reports.md#recording-it-in-a-draft-advisory) decides for the first, but it is in another file. | Two readings | The first agent. The second reached the first reading by itself | [Issue #156](https://github.com/vasapolrittideah/wongchon/issues/156) |
| 4 | **The release has no details yet.** `CONTRIBUTING.md` already [leaves it to Step 4.4](../../../CONTRIBUTING.md#not-decided-yet). New are five questions that `ROADMAP.md` does not name: who chooses the version that an issue goes into and when, who sets the tag, what "published" means, where the rollback command is written down, and whether a release belongs to an issue and a session. | Gap | Both | A note for Step 4.4 in `ROADMAP.md` |

**Already named by `ROADMAP.md`, in the notes for Step 4.4:** how the number of a version is chosen, and whether it or the title of the milestone leads.

@vasapolrittideah agreed to these places on 2026-12-28.

## Not counted

| Difference or report | Why it is no problem |
|---|---|
| The two agents set the status and created the branch in a different order | Both come before the first change, which is all that the rule asks for |
| The first agent did not name the limit of three branches | [branches.md](../../../conventions/branches.md) is clear. The agent did not mention it |
| The first agent did not name the proof for Build → Verify | [handoffs.md](../../../conventions/handoffs.md#the-handoffs) is clear. The agent did not mention it |
| Only the first agent considered a test for lowercase addresses in Part 2 | The rule applies only if no test covers them, and Part 1 added tests |
| Small work has no `plan.md`, but High needs a yes to a plan | [When to ask](../../../AGENTS.md#when-to-ask) says to sum up the approach in chat |
| The spec and the plan each seem to need a yes | [Writing them](../../../conventions/work-documents.md#writing-them) asks for one yes to both |
| A failing test cannot pass the check before a push | [commits.md](../../../conventions/commits.md#a-failing-test-for-a-bug) says to push it together with the fix |
| A sub-issue has no work size, although an issue needs one to be complete | [issues.md](../../../conventions/issues.md#work-size) says that the size is in the parent issue |
| Noticed by the author agent: `plan.md` belongs to Build, but is written before the yes that ends Design | The rules name this case for medium work with High risk, and both agents did the same |
| Noticed by the author agent: a criterion that only production can show stays open until the release | [issues.md](../../../conventions/issues.md#ticking-the-acceptance-criteria) says to tick it afterwards, and the sessions are not archived before that |
