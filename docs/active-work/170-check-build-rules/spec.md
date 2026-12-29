# Spec: check the rules for the Build stage

Draft for [issue #170](https://github.com/vasapolrittideah/wongchon/issues/170). The sections Requirements, Design and Risks are written after the questions below are settled.

## To confirm

1. **Files that Git ignores in a new worktree.** The evidence is in [ignored-files-in-worktrees.md](../../research/version-control/ignored-files-in-worktrees.md). If the choice is wrong, an agent stops for a file that it could have provided, or uses a database or a credential that it should not. Proposal: the agent provides what the work needs by itself, in this order:
   - Run the command that makes the file, such as `mise run setup` for packages or a copy of an example file.
   - Otherwise copy the file from the main checkout, without showing what is in it, and never link to it.
   - Ask if the file is not there, or if it gives access to production.
   - Not chosen: asking every time, which stops work that is safe, and `.worktreeinclude`, which the documentation describes only for worktrees that Claude Code creates.
2. **How an agent finds out that a kind of problem has come back.** The evidence is in [recurring-mistakes.md](../../research/agents/recurring-mistakes.md). Reviews in this repository found the same kind of problem in six pull requests, and nobody proposed a check. If the choice is wrong, mistakes keep coming back or each issue costs tokens for nothing. Proposal: when the agent's review has ended, the author agent searches the earlier review comments once for each kind of problem that was real, with one command that filters by a word. It proposes a check when it finds an earlier case.
   - Not chosen: a search on a schedule, which someone has to start and remember, and no change, because the rule did not work in the six cases.

## What a person decided

| Question | Chosen | Not chosen | Who and when |
|---|---|---|---|
| How much of the way of working does Build fix? The [table of steps](../../../conventions/agent-workflow.md#the-steps) has 11 rows that name Build, and the exception that each gives fits it | Keep every step, and add to the table the five steps that the rules already require and that it leaves out (gaps 1 to 5 below). There is no new step | Dropping `plan.md` for medium work that is not High. Leaving the table as it is | @vasapolrittideah in chat, 2026-12-29 |

## What the comparison found

Compared on 2026-12-29: `AGENTS.md`, `REVIEW.md`, `COMMANDS.md`, `GLOSSARY.md`, `ROADMAP.md`, `docs/principles.md` and, in `conventions/`, the files `agent-workflow.md`, `branches.md`, `cloud-sessions.md`, `code-structure.md`, `commits.md`, `handoffs.md`, `issues.md`, `merging.md`, `prototypes.md`, `pull-requests.md`, `risky-commands.md`, `secrets.md`, `tech-stack.md`, `vulnerability-reports.md` and `work-documents.md`.

| # | Where | Gap or contradiction |
|---|---|---|
| 1 | `issues.md`, Work size and Risk level | The agent must stop when the size or the risk turns out higher. The table of steps leaves this out |
| 2 | `work-documents.md`, Departing from them | The agent must correct `spec.md` or `plan.md` in the same commit as the change that differs. The table leaves this out |
| 3 | `agent-workflow.md`, Working with subagents | Only one agent at a time changes files. The table leaves this out |
| 4 | `merging.md`, When `mise run check` fails on `main` | The fix gets its own issue and comes first. The table leaves this out |
| 5 | `secrets.md` | The agent must scan after a cherry-pick, revert, rebase or `git am`. The table leaves this out |
| 6 | `branches.md`, One worktree for each branch | It says that ignored files such as `.env` are missing, but not what to do when the work needs them |
| 7 | `branches.md` | It does not say that worktrees still share what is outside the folder, such as a database, a port or a Docker volume |
| 8 | `branches.md` against `COMMANDS.md` | `mise run setup` "prepares a fresh clone". Nothing says to run it in a new worktree, where the packages of a project are missing too |
| 9 | `merging.md`, step 1 of the check on `main` | The temporary worktree has no ignored files either, so a check can fail there for that reason and look like an old failure |
| 10 | `merging.md`, Cleaning up | The agent asks before it deletes any `.env`. A copy that it made itself and did not change would cause a question that nobody needs |
| 11 | `branches.md` against `vulnerability-reports.md` | An agent never changes files in the folder that a repository was cloned into, but a fix in private is made in the clone of the private fork |
| 12 | `branches.md` against `agent-workflow.md` | A branch is "worked on by one agent", but a subagent, a new agent after three attempts and a new session may also work on it, one at a time |
| 13 | `REVIEW.md` against `agent-workflow.md`, Lasting lessons | A problem that comes back is proposed after the review, a lasting lesson before it. Neither says how an agent finds earlier cases |
| 14 | `work-documents.md`, Writing them | "`spec.md` comes before any other part of the build" makes the spec a part of the build. It belongs to Design |
