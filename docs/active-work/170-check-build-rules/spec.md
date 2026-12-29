# Spec: check the rules for the Build stage

Accepted by @vasapolrittideah in chat on 2026-12-29, together with `plan.md`.

For [issue #170](https://github.com/vasapolrittideah/wongchon/issues/170). The order of the work is in [plan.md](plan.md).

## What a person decided

| Question | Chosen | Not chosen | Who and when |
|---|---|---|---|
| How much of the way of working does Build fix? The [table of steps](../../../conventions/agent-workflow.md#the-steps) has 11 rows that name Build, and the exception that each gives fits it | Keep every step, and add to the table the five steps that the rules already require and that it leaves out (gaps 1 to 5 below). There is no new step | Dropping `plan.md` for medium work that is not High. Leaving the table as it is | @vasapolrittideah in chat, 2026-12-29 |
| What does an agent do when the work needs a file that Git ignores? The evidence is in [ignored-files-in-worktrees.md](../../research/version-control/ignored-files-in-worktrees.md) | It provides the file itself: with the command that makes it, otherwise with a copy from the main checkout, without showing what is in it and never as a link. It asks if the file is not there or gives access to production. The rule also warns that worktrees share databases, ports and Docker volumes, so the agent checks the target as for any risky command. In the clean-up, it deletes a copy that is still the same as the original without asking | Asking every time. `.worktreeinclude`, which the documentation describes only for worktrees that Claude Code creates | @vasapolrittideah in chat, 2026-12-29 |
| How does an agent find out that a kind of problem has come back? The evidence is in [recurring-mistakes.md](../../research/agents/recurring-mistakes.md) | In every issue, after the agent's review has ended, it searches the earlier review comments, once for each kind of problem that the review found and that was real | A search on a schedule, which someone has to remember. Leaving the rule as it is, although it did not work in six pull requests | @vasapolrittideah in chat, 2026-12-29 |

## What the agent filled in

- **Two more rows in the table of steps,** besides the five. The answers to the second and third question each add a rule, so each gets a row: asking before a copied file gives access to production (Harm), and the search after the review (Agreement).
- **What counts as the same kind of problem:** one check or one rule would have caught both. Two is the number that Claude Code's documentation, Anthropic's playbook and pstack use.
- **A no is written down.** If the person does not want a check or a rule, the agent says so in a reply to the finding, and a later agent reads the replies to every earlier case that it finds before it proposes the same again. Without this, every later issue could ask again. The other option was to open an issue and close it as not planned, which is more work for the same result.
- **What the agent made outside the worktree goes in the clean-up.** The rule on shared services tells an agent to make a database of its own, so the clean-up has to remove it.
- **A rule that already exists does not stop the proposal.** If the problem came back in spite of a rule, the agent proposes a check. The "Used by" problem is such a case, because `AGENTS.md` already asks for that section.
- **The search is not a condition for the merge.** Its result is a proposal beside the decision brief.
- **"Used by" gets a note for Step 5.2** in `ROADMAP.md` and not a check here, because Step 5.2 decides which rules get one.
- **No decision record.** All of these rules are easy to change back, so they do not meet the test in `AGENTS.md`.
- **No new word in `GLOSSARY.md`.** The rules use "main checkout" and "worktree", and the glossary has the first and links to the second.

## Requirements

What must be true:

1. The table of steps has a row, with its exception, for each of these: a size or risk that turns out higher, a difference from `spec.md` or `plan.md`, one agent at a time that changes files, a check that also fails on `main`, and the scan after `git cherry-pick`, `git revert`, `git rebase` or `git am`.
2. When the work needs a file that Git ignores, the agent first runs the command that makes it, and otherwise copies it from the main checkout without showing what is in it.
3. The agent asks if the main checkout does not have the file, if the file gives access to production, or if it cannot tell.
4. The rules say that worktrees share what is outside their folders, such as a database, a port or a Docker volume, and link to the check of the target of a risky command.
5. In the clean-up, the agent deletes without asking a copy that it made itself and that is still the same as the original. For any other ignored file that no command can make again, it still asks.
6. After the agent's review has ended, the author agent searches the earlier review comments once for each kind of problem that was real. If it finds an earlier case, it proposes a check, or a rule if no tool can check it. A person still decides.
7. Each gap in the [table below](#gaps) is closed as its last column says.
8. `ROADMAP.md` marks Step 4.2 as done, names Step 4.3 as the current step and has no note left for Step 4.2. The guesses in these rules have a note for Step 6.2.

What must not happen:

9. An agent never links to an ignored file or folder in another worktree, and never commits a copied file.

What must stay the same:

10. The existing steps, and every point where an agent asks a person first, apart from the copy in requirement 5.

Edge cases:

11. A cloud session has no main checkout, so only the command that makes the file is left, and then the question.
12. If the review found nothing, was skipped, or found nothing that was real, there is no search.

## Design

The changes are to text only. Each rule is written in one place:

| File | Change |
|---|---|
| `conventions/branches.md` | A new section on files that Git ignores, under One worktree for each branch. Smaller changes for gaps 11, 12 and 15 |
| `REVIEW.md` | The search and the proposal, under Who checks what, with the command |
| `conventions/agent-workflow.md` | The rows in the table, a link from Lasting lessons to the search, and a link to the rule on ignored files where a missing secret makes an agent ask |
| `conventions/merging.md` | The ignored files of the temporary worktree, and the copy in the clean-up |
| `conventions/risky-commands.md` | The same copy, where it says what counts as the work of others |
| `conventions/work-documents.md` | The wording in gap 14 |
| `COMMANDS.md` | `mise run setup` in a new worktree |
| `ROADMAP.md`, `docs/research/` | The status of the step, the notes, and "Used by" |

The search uses the list of comments and filters it by a word, because GitHub's own search also matched replies and ordinary sentences when we tried both.

### Gaps

Compared on 2026-12-29: `AGENTS.md`, `REVIEW.md`, `COMMANDS.md`, `GLOSSARY.md`, `ROADMAP.md`, `docs/principles.md` and, in `conventions/`, the files `agent-workflow.md`, `branches.md`, `cloud-sessions.md`, `code-structure.md`, `commits.md`, `handoffs.md`, `issues.md`, `merging.md`, `prototypes.md`, `pull-requests.md`, `risky-commands.md`, `secrets.md`, `tech-stack.md`, `vulnerability-reports.md` and `work-documents.md`.

| # | Where | Gap or contradiction | What is done |
|---|---|---|---|
| 1 | `issues.md`, Work size and Risk level | The agent must stop when the size or the risk turns out higher. The table of steps leaves this out | A row |
| 2 | `work-documents.md`, Departing from them | The agent must correct `spec.md` or `plan.md` in the same commit as the change that differs. The table leaves this out | A row |
| 3 | `agent-workflow.md`, Working with subagents | Only one agent at a time changes files. The table leaves this out | A row |
| 4 | `merging.md`, When `mise run check` fails on `main` | The fix gets its own issue and comes first. The table leaves this out | A row |
| 5 | `secrets.md` | The agent must scan after a cherry-pick, revert, rebase or `git am`. The table leaves this out | A row |
| 6 | `branches.md`, One worktree for each branch | It says that ignored files such as `.env` are missing, but not what to do when the work needs them | Requirements 2, 3, 9 and 11 |
| 7 | `branches.md` | It does not say that worktrees still share what is outside the folder, such as a database, a port or a Docker volume | Requirement 4 |
| 8 | `branches.md` against `COMMANDS.md` | `mise run setup` "prepares a fresh clone". Nothing says to run it in a new worktree, where the packages of a project are missing too | `COMMANDS.md` says that `setup` can also run in a new worktree, and the new section says when |
| 9 | `merging.md`, step 1 of the check on `main` | The temporary worktree has no ignored files either, so a check can fail there for that reason and look like an old failure | The step says to provide the file there too, and that a failure because of a missing file is not the same failure |
| 10 | `merging.md`, Cleaning up | The agent asks before it deletes any `.env`. A copy that it made itself and did not change would cause a question that nobody needs | Requirement 5 |
| 11 | `branches.md` against `vulnerability-reports.md` | An agent never changes files in the folder that a repository was cloned into, but a fix in private is made in the clone of the private fork | A third exception: a clone that the agent made for this one piece of work |
| 12 | `branches.md` against `agent-workflow.md` | A branch is "worked on by one agent", but a subagent, a new agent after three attempts and a new session may also work on it, one at a time | "by one agent at a time" |
| 13 | `REVIEW.md` against `agent-workflow.md`, Lasting lessons | A problem that comes back is proposed after the review, a lasting lesson before it. Neither says how an agent finds earlier cases | Requirement 6. The two times stay, because the review comes after the look for lessons, and each place links to the other |
| 14 | `work-documents.md`, Writing them | "`spec.md` comes before any other part of the build" makes the spec a part of the build. It belongs to Design | "before the build" |
| 15 | `branches.md` against `merging.md`, Cleaning up | A session reads `AGENTS.md` from the main checkout, which agents never update. The new worktree has the latest one, but nothing says to read it | One sentence under Starting: if the two files differ, read the one in the worktree |

Rules that fix the way of working for all stages, such as research with a subagent, are not in the table. Step 4.6 of the roadmap already has a note to compare them with the principles.

## Risks

1. **A copied `.env` reaches a system that others use.** An agent could then change data there. Reduced by requirement 3, by the warning on shared services, and by the check of the target that already applies before a risky command. The agent still has to notice the danger itself.
2. **A copy holds a secret, and a tool shows it.** Reduced by copying without printing. The copy stays ignored by Git, and the scan before a commit looks for secrets.
3. **The search misses a kind of problem that was described in other words,** or an agent proposes a check for two problems that are not alike. The person decides on each proposal, and Step 6.2 counts both.
4. **The rules cost tokens in every issue.** The seven rows and the search are short, but nobody has measured them.

A revert of the pull request brings back all the old rules. Work that was done under the new ones does not change.
