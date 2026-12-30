# Issues

An issue describes one piece of work: why it is needed, and how we will know it is done. Humans and agents start work from it, so it must make sense on its own.

## When an issue is required

Open an issue before starting any change. There are only four exceptions:

- Fixing typos, broken links or formatting, when the meaning and behaviour stay the same.
- Dependency updates that a bot opens as a pull request.
- Fixing a vulnerability [in private](vulnerability-reports.md#fixing-it-in-private), because an issue would make it public.
- A [release](releases.md#preparing). Its milestone and its pull request already hold everything that an issue would.

When unsure, open an issue. If the problem may be a vulnerability in a public repository, [record it in private](vulnerability-reports.md#when-we-find-one-ourselves) instead.

## Where work is tracked

- Track all work that changes the repository in GitHub Issues, and nowhere else.
- Other tools, such as Jira or ClickUp, may hold work outside the repository. Never sync them with GitHub Issues. When something in them becomes work in the repository, open an issue for it.
- Do not use GitHub Projects. The [board](#board) gives the overview.

## Type

Give every issue one of GitHub's issue types.

| Issue type | Use it when | Template |
|---|---|---|
| `Bug` | Something that exists does not work as agreed | Bug report |
| `Feature` | The work adds or changes something that people who use the product can see | Work item |
| `Task` | Any other work, such as documents, tools, refactoring or research | Work item |

The bug template sets the type. For any other work, set it yourself.

Do not add, rename or delete a type. Types are managed for a whole account, so a change affects every repository in it.

## Title

- For a bug, state the problem: `Local branch stays after a squash merge`.
- For any other work, start with a verb and say what will be done: `Define the issue title format`.
- Make the work clear, and leave only one way to read it. This matters more than keeping the title short.
- Aim for at most **72 characters**, the same as a [commit subject](commits.md#subject). Go over only when a shorter title would be unclear.
- Follow the rule for [backticks](commits.md#backticks), which covers code such as a command or a file name.
- Do not add a prefix such as `[Bug]`. The [issue type](#type) already shows it.

Before creating an issue, read its title alone, as it appears in a list. Fix the title if:

- it needs the chat, the parent issue or the roadmap to make sense, such as `Run the checks` when nothing says which checks
- it sounds like a single action, but the work sets up something that keeps running, such as `Scan for secrets`
- it leaves out a main part of the acceptance criteria

An agent does not [wait for a yes](../AGENTS.md#when-to-ask) to the title. After creating an issue, it tells the human the exact title in chat, not a translation or a summary.

## Content

Start from a template. Each one explains its own sections.

- [Bug report](../.github/ISSUE_TEMPLATE/1-bug-report.md): something does not work as agreed. If a merged pull request caused it, the issue also says [what that pull request said about the problem](pull-requests.md#the-humans-review).
- [Work item](../.github/ISSUE_TEMPLATE/2-work-item.md): any other work.

Give the reason for each item under Out of scope. In medium and large work, [some of the content](work-documents.md#what-they-contain) belongs in `intent.md` or `spec.md` instead, and the issue does not hold it in full. An issue whose goal is a number also holds [the target and how it is measured](measured-goals.md#before-the-first-change).

### Sources

End an issue with a Sources section only when it relies on facts from outside the repository. Otherwise, leave the section out.

- Write a list with one source on each line: the name of the source as a link, a colon, then what the issue uses it for.
- Add the date when the content depends on time, such as a post or an article.
- Add a limit when there is one, such as figures that a company reports about itself.
- List only sources that support a statement in the issue. The full research belongs in [docs/research/](../docs/research/).

```markdown
- [Claude Code: costs](https://code.claude.com/docs/en/costs): what the conversation history costs on each request
```

## Splitting the work

- One issue leads to one pull request. The exception is an [issue that is only a check](#an-issue-that-is-only-a-check).
- Split the work if it will not fit within the [branch time limit](branches.md), or if the title needs "and" to join two pieces of work.
- Make each issue something that can be checked on its own.

## Work size

The size says which documents the work gets. Two questions decide it:

1. **Does the work need design first?** Yes, if there is more than one reasonable way with real trade-offs, or if it changes something that other parts rely on, such as an API, the structure of the data, a new service or a main dependency.
2. **Does it need several pull requests?**

| Size | Needs design | Pull requests | Issue | `intent.md` | `spec.md` | `plan.md` |
|---|---|---|---|---|---|---|
| **Small** | No | One | Yes | No | No | No |
| **Small, in several pieces**, such as a new name everywhere | No | Several | Parent and sub-issues | No | No | No |
| **Medium** | Yes | One | Yes | No | Yes | Yes |
| **Large** | Yes | Several | Parent and sub-issues | Yes | Yes | One for each sub-issue that builds a part |

How to write these documents, where they live and when to delete them is in [work-documents.md](work-documents.md). The reasons for the sizes are in [ADR-0001](../docs/decisions/0001-adapt-the-two-ai-native-sdlc-articles.md#sizes-of-work-and-their-documents). What the two articles say about `intent.md` and `spec.md` is in [agents/ai-native-sdlc.md](../docs/research/agents/ai-native-sdlc.md).

- The agent proposes the size at the end of the Context section, with the reason: `Work size: small, because there is only one reasonable way to do it.` The [risk level](#risk-level) follows on the next line. A person can change the size.
- If the agent cannot tell small from medium, it chooses medium.
- The first work that writes code in a project, and later work that adds or changes one of the [six points of its tech stack and code structure](tech-stack.md#what-the-proposal-covers), is at least medium.
- A vulnerability that is fixed in private has no issue. Its size and risk go in a [comment on the advisory](vulnerability-reports.md#work-size-risk-and-documents).
- A sub-issue has no size of its own. The size is in the parent issue.
- If the work turns out to be larger, the agent stops, tells the person, corrects the size in the issue and writes the missing document before it goes on.

## Risk level

The risk level says how much harm a change could do if it is wrong. It decides [what a person approves and reads](pull-requests.md#the-humans-review). It does not depend on the work size or on the number of changed lines.

| Level | A change belongs here when | Examples |
|---|---|---|
| **Low** | Nothing can behave differently, not even by mistake | A clearer explanation in a document, a comment in the code, a new test |
| **Medium** | Behaviour changes in a contained place, and a revert puts everything back | A new filter on a list, code that is reorganised inside one feature |
| **High** | At least one is true: a revert does not put everything back, CI cannot show that it is right, such as when that depends on real data, or it reaches beyond the part it was meant for | Moving data, changing what a user is allowed to do, changing a helper that many features share |

- **Always High:** a change to how sign-in or permissions, secrets, money, deleting or moving data, or CI works. A corrected comment in such a file is still Low. CI means the workflows and what the checks demand, not a new test or a small update of a tool. These do not make a change High either: a [better recorded value](quality-bar.md#a-value-that-must-not-get-worse), its entries moved together with a file, a single [wrong finding](quality-bar.md#a-finding-that-is-wrong) that is silenced with a source, and an [exception](quality-bar.md#exceptions) or a silencing comment that is removed because it is no longer needed.
- **Rules and instructions that agents follow** are High when their meaning changes, because they reach all later work. New wording with the same meaning is Low.
- **A project can name sensitive areas of its own.** They only raise a level and never lower it.
- **When in doubt,** choose the higher level.

Who sets it:

- The agent proposes the level on the line after the work size, with the reason: `Risk: high, because a revert does not bring back the deleted data.` In work with sub-issues, each sub-issue has this line instead of the parent. A change without an issue, such as an update from a bot, has its level only in the [decision brief](pull-requests.md#the-decision-brief), and no plan to approve. For a vulnerability that is fixed in private, it goes in a [comment on the advisory](vulnerability-reports.md#work-size-risk-and-documents).
- For small work with the level High, the line after it records the [yes to the approach](work-documents.md#recording-a-yes).
- A person can change it. An agent can propose a lower level later, but only a person can agree to it.
- The [reviewing agent](pull-requests.md#the-agents-review) rates the finished change again. If the two differ, the higher level counts until a person decides.
- If the risk turns out higher during the work, the agent corrects the issue and tells the person. If it becomes High before the build is finished, the agent stops, adds the [Risks](work-documents.md#specmd) to `spec.md` if there is one, and waits for a [yes to the plan](../AGENTS.md#when-to-ask) for the rest. If only the review finds that it is High, the brief says that nobody approved a plan, and the person decides at the merge.

**Why:** the cost of a mistake, and not the size of a change, decides where a person's time is worth the most. The levels are close to those that GitLab uses in one of its projects. A list of areas alone would call a corrected comment risky. See [ADR-0005](../docs/decisions/0005-let-a-person-decide-from-a-brief.md) and [pull-requests/risk-levels.md](../docs/research/pull-requests/risk-levels.md).

## Parent issues and sub-issues

Work that needs several pull requests gets a parent issue with sub-issues, one level deep. The parent states the overall goal and has no branch or pull request of its own.

1. Open the parent issue. If the work [needs no design](#work-size), go to step 4.
2. Open a first sub-issue for writing `intent.md`. The parent issue sums the file up briefly and links to it, [showing the folder and the file name](pull-requests.md#link-to-specmd), such as `42-reset-password-link/intent.md`.
3. When `intent.md` is merged, open a sub-issue for writing `spec.md`, and link to that file in the parent issue in the same way.
4. Split the work into sub-issues, after `spec.md` is merged if there is one.
5. Give each sub-issue its own branch and pull request. The last one [deletes the documents](work-documents.md#deleting-them).
6. When every sub-issue is closed, a human checks the parent's acceptance criteria and then closes it. The agent [ticks them](#ticking-the-acceptance-criteria) once the human confirms in chat that they are met.

If the work is [cancelled](cancelled-work.md) before that, the agent closes the parent as not planned after a yes.

## Work that waits for other work

Record it with GitHub's **Blocked by** relationship. Do not only mention it in the text.

## One issue in each session

A session works on one issue only. There are no exceptions, not even for small issues that change the same files. One issue can still take several sessions, such as one to plan and one to build.

Working on an issue means planning how to do it, or changing the repository for it. A session may still read, open and update other issues.

A [release](releases.md#preparing) also gets a session of its own, although it has no issue.

- **The agent finds other work:** it opens an issue and leaves the work for another session. For a vulnerability in a public repository, it [records it in private](vulnerability-reports.md#when-we-find-one-ourselves) instead.
- **A person asks for work on another issue:** the agent opens the issue if there is none, and offers to start a new session for it. It starts the session only if the person agrees. If it has no tool for that, it asks the person to start one.
- **The other work [needs no issue](#when-an-issue-is-required),** such as fixing a typo in an unrelated file: it still belongs in another session, whoever brought it up. The agent tells the person so.
- **The session has no issue yet,** because it began with research or a discussion: it can open several issues, but works on only one of them.

Claude Code's desktop app nests a session that an agent starts under the one that started it. The first session is then told each time the nested one ends a turn, and can start working again because of it. Archiving the first also archives a nested one that shares its worktree, or that is idle and has no open pull request. See [our test](../docs/research/agents/claude-code-session-archiving.md#what-we-observed). When an agent starts a session:

- **For another issue, or for work that needs no issue,** it gives the new session a worktree of its own and only what the work needs, not a copy of the conversation. It then moves the session to the top level at once. If it cannot, it asks the person to do so.
- **For the same issue,** the session may stay nested.

Subagents belong to the session that started them. When the work on the issue is [done](merging.md#done) or has ended because it was cancelled, the agent asks whether to [archive its sessions](merging.md#archiving-the-sessions).

**Why:** an agent such as Claude Code sends the whole conversation with every request. After nine unrelated issues, the tenth would pay for the history of all nine and have it in its context without needing it. Related issues would gain from sharing a session, but "related" is hard to judge, and one fixed rule also shows when a session can be archived. The cost is that a new session reads the rules and files again and does not see the earlier conversation. We have not measured either side. See [agents/workflow.md](../docs/research/agents/workflow.md).

## Status

GitHub gives every new issue a status and changes most of them by itself. The agent sets `In progress` when it starts:

| Status | Set by | When |
|---|---|---|
| `Backlog` | GitHub | The issue is opened or reopened |
| `Todo` | GitHub | A person is assigned. Treat it as not started |
| `In progress` | The agent | Before the first change |
| `In progress` | GitHub | A draft pull request is linked, or the last ready one is closed without merging or becomes a draft |
| `In review` | GitHub | A pull request that is ready for review and says `Closes #42` is opened |
| `Done`, `Not planned`, `Duplicate` | GitHub | The issue is closed, depending on the reason |

1. **Before the first change,** read the status of the issue. Set `In progress` only if it is `Backlog` or `Todo`, or if an old issue that is still open has no status:

   ```bash
   gh api 'repos/{owner}/{repo}/issues/42' --jq '[.state, .status.name] | @tsv'
   gh api -X PATCH 'repos/{owner}/{repo}/issues/42' -f status="In progress"
   ```

   For any other status, ask the human first. The one exception is `In progress` when that person asked you to [continue the work](agent-workflow.md#continuing-unfinished-work). Then leave the status as it is. `In progress` can mean that someone else is working on it, and `In review` that it already has a pull request. Setting a status on a closed issue would reopen it.
2. **After opening a pull request that is ready for review,** or marking a draft as ready, check that the status is `In review`. GitHub can take a few seconds to change it. If it has not changed by then, set it the same way. While the pull request is a draft, leave the issue `In progress`.
3. **If the work stops** and nobody is continuing it for now, set the status back to `Backlog`. If it ends for good, follow the rules for [cancelled work](cancelled-work.md).

Read the status from the issue itself, as above. Search can be a little behind.

Do not set `Draft` or `Todo` yourself, because they [have no use here](#starting-on-an-issue). Never set `Done` by hand, because that closes the issue. GitHub's `Done` says only that the issue is closed, and not that the work is [done](merging.md#done).

## Ticking the acceptance criteria

The author agent ticks the acceptance criteria in the issue after the [agent's review](pull-requests.md#the-agents-review) ends, and before it tells the human that the pull request is ready to merge. If the change skips that review, it ticks them after its own check.

A tick means that an agent checked the criterion and saw that it is met. In a [parent issue](#parent-issues-and-sub-issues), it means that a human checked the criterion and confirmed it in chat. A tick is not an approval. That is still the human's decision to merge.

- Tick only what you checked on the latest commit, or what the human confirmed in a parent issue. Never tick a box because the work should have met it.
- If a later commit affects a criterion, check it again. Remove the tick if it is no longer met.
- **If a criterion is not met,** meet it. If you cannot, [stop and ask the human](pull-requests.md#before-asking-for-review). If the human accepts less than a target, [the criterion changes](measured-goals.md#when-to-stop) and is then met.
- **In a parent issue,** the reasons below apply too. It has no Verification and no clean-up, so name the open box and its reason in chat when you ask the human to check the criteria. A check that is not possible yet gets its issue then. The human accepts the open box by closing the parent.

**A box may stay open only for one of these reasons.** That a check is hard, slow or expensive is none of them. Write each one as `NOT TESTED`, with the reason, under [Verification](pull-requests.md#verification):

| Reason | What to do |
|---|---|
| The check is only possible after the merge | Check it in the [clean-up](merging.md#cleaning-up), then tick it. If it is not possible by then, open an [issue that is only a check](#an-issue-that-is-only-a-check) and add the link behind the criterion. If the criterion is not met, tell the human and open a [new issue for the fix](handoffs.md#going-back-to-an-earlier-stage) |
| [Only a person can judge it, or it depends on an outside system](tests.md#when-no-automated-test-can-check-it) that a test cannot reach | Nothing more. The human accepts it by deciding to merge |
| A person said to go on without what the check needs, such as a permission or a test key | [Record the yes](work-documents.md#recording-a-yes) in the issue. Do not ask again |
| Nobody can ever check it, or a person refused what the check needs, and a person accepted that it stays unproven | See below |

**When nobody can ever check a criterion,** such as when an outside service was shut down for good, or when the human refuses what the check needs, ask the human what happens to it as soon as you know. Go on with work that does not depend on the answer, and have it before you ask for review. If you learn it only later, have it before you say that the pull request is [ready to merge](merging.md#ready-to-merge). The human can change the criterion into one that someone can check, drop it, accept that it stays unproven, or [cancel the work](cancelled-work.md). [Record the yes](work-documents.md#recording-a-yes) in the issue.

`gh` has no command for a single box, so it replaces the whole text of the issue. Read the issue again just before the change, or you can overwrite what someone else has just written. Change only the boxes, and the link to an [issue for a check](#an-issue-that-is-only-a-check):

```bash
gh issue view 42 --json body --jq .body > issue.md
# In issue.md, change "- [ ]" to "- [x]" for each criterion that is met
gh issue edit 42 --body-file issue.md
```

### An issue that is only a check

This is for a criterion that can be checked only some time after the merge, such as the speed with real users over three weeks. The first work is then [done](merging.md#done) without it.

The issue is a `Task` and changes nothing in the repository, so it has no branch and no pull request. It says:

- which criterion of which issue it checks, with a link
- how to check it, and which result counts as met
- from which day on the check is possible

When someone asks for the check on or after that day, set the [status](#status) to `In progress`, do it, and write what you did and saw in a comment. If it needs real data or access to production, [ask first](risky-commands.md).

- **The criterion is met:** tick its box in the first issue too, in a parent issue only after the human has confirmed it.
- **It is not met:** open a [new issue for the fix](handoffs.md#going-back-to-an-earlier-stage) that links to both. Do not reopen the first one.
- **It turns out that nobody can check it:** ask the human whether to change the criterion, drop it or accept it as unproven, and [record the yes](work-documents.md#recording-a-yes) in the first issue. A changed criterion that can only be checked later gets a new issue for its check.

Then close the issue as completed, whatever the result was, because the check was made or the human has decided.

## Starting on an issue

No label or status marks an issue as ready. An agent may start when all three are true:

1. **A person asked for it in chat,** by naming the issue or by agreeing when the agent proposed it. One message can name several issues. Each still gets [a session of its own](#one-issue-in-each-session).
2. **It is free:** the [status](#status) is `Backlog` or `Todo`, or `In progress` if the person asked you to [continue the work](agent-workflow.md#continuing-unfinished-work), and nothing that [blocks it](#work-that-waits-for-other-work) is still open.
3. **It is complete:** someone can check the acceptance criteria, and the lines with the work size and the risk level are there. The agent adds a missing line itself. If the goal or a criterion is unclear, it asks before it starts.

**Why:** an agent uses the account of the person it works for, so a mark on GitHub would not show who allowed the work.

## Choosing the next issue

Issues have no priority. Do not set GitHub's Priority field or add a label for it.

If the human has not said what comes next, propose the issue with the lowest number that is in the [milestone](milestones.md) of the next version, is not blocked and has not been started. If there is no milestone, choose from all open issues in the same way. Skip parent issues, because the work is in their sub-issues, and an [issue that is only a check](#an-issue-that-is-only-a-check) until its day has come. Work that the [roadmap](../ROADMAP.md) lists still follows the order of its steps.

For urgent work, the human says so in chat. An urgent fix to a released version gets a [milestone](milestones.md) of its own, such as `v1.2.1`.

## Board

Every repository has one board: a shared view on its Issues page that shows the open issues by status. A person creates it once on the website, because we found no way to do it with `gh` or the API.

| Setting | Value |
|---|---|
| Name | `Board` |
| Filter | `is:issue is:open` |
| Layout | Board, with a column for each status |
| Hidden column | Done |

Nobody adds issues to it. It shows every issue that matches the filter. Do not put `status:` in the filter, because people who are not signed in may then see an empty board.

Only a person who is signed in can check the hidden column. The board still [shows Done to a visitor who is not signed in](../docs/research/work-tracking/projects-and-boards.md#what-we-observed), even when the setting is correct.

## Creating an issue with `gh`

`gh issue create` does not read the templates when you pass a body. Copy the sections from the template into a file, fill them in, and pass that file with an [issue type](#type):

```bash
gh issue create --title 'Let customers set a new password from a reset link' --body-file issue.md --type Feature --parent 40 --blocked-by 42
```

Leave out `--parent` and `--blocked-by` when they do not apply. When an agent writes the issue, add the [closing line](../CONTRIBUTING.md#text-written-by-an-agent) at the end of the file.

If the command fails, check whether the issue exists before running it again. `gh` creates the issue first, then sets its type and links, so a second run can create a duplicate.

**Why:** one issue for each pull request keeps a clear path from a commit back to the reason for it. Clear criteria tell an agent when to stop and a reviewer what to check. Saying what each source is used for lets a reader check one statement without opening every link. GitHub allows only one type for each issue, so an issue cannot be marked as two sorts of work. The status shows the one thing GitHub cannot see by itself, which is work that has started but has no pull request yet. The boxes are ticked after the agent's review because an agent tends to call its own work finished too early, and by then a second agent has compared the change with the criteria. A check that has to wait gets an issue of its own, because an open issue still shows it, while a closed one with an open box is easy to forget. That someone then asks for it is a guess, because nothing reminds anyone of the day. A criterion that nobody can check leads to a question at once, because the work itself may no longer make sense without it. The board shows the issues directly, while a GitHub Project must first be set up to add them and follow their status. A second tracker would be another record to keep correct. Priority is left out because the milestone and Blocked by already say most of what comes next. See [work-tracking/issue-content.md](../docs/research/work-tracking/issue-content.md), [work-tracking/issue-types.md](../docs/research/work-tracking/issue-types.md), [work-tracking/issue-status.md](../docs/research/work-tracking/issue-status.md), [work-tracking/issue-checkboxes.md](../docs/research/work-tracking/issue-checkboxes.md), [work-tracking/definitions-of-done.md](../docs/research/work-tracking/definitions-of-done.md), [work-tracking/issue-priority.md](../docs/research/work-tracking/issue-priority.md) and [work-tracking/task-trackers-outside-github.md](../docs/research/work-tracking/task-trackers-outside-github.md).
