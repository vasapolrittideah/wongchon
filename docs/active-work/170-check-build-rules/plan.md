# Plan: check the rules for the Build stage

For [issue #170](https://github.com/vasapolrittideah/wongchon/issues/170), built from [spec.md](spec.md).

## Order

1. Write the section on ignored files in `conventions/branches.md`, with the changes for gaps 11, 12 and 15 (requirements 2, 3, 4, 7, 9 and 11).
2. Change `conventions/merging.md`, `conventions/risky-commands.md`, `conventions/work-documents.md` and `COMMANDS.md` to fit it (requirements 5 and 7).
3. Write the search in `REVIEW.md`, and link to it from Lasting lessons in `conventions/agent-workflow.md` (requirements 6 and 12).
4. Add the seven rows to the table in `conventions/agent-workflow.md` (requirements 1 and 7).
5. Update `ROADMAP.md`: the status, the current step, the two notes for Step 4.2, a note for Step 5.2 on "Used by", and the notes for Step 6.2 (requirement 8).
6. Update "Used by" in `docs/research/version-control/ignored-files-in-worktrees.md`, `docs/research/agents/recurring-mistakes.md` and `docs/research/agents/claude-code-worktrees.md`, and link the last one to the first (asked for by `AGENTS.md`, Documents).
7. Have a new agent try the changed rules on the cases below, and correct what is unclear (asked for by `conventions/work-documents.md`).

## Proof

| Requirement | Proof |
|---|---|
| 1 | The table is compared with the five steps in the requirement. Each has a row with an exception and a link that `mise run lint` accepts |
| 2, 3, 4, 9, 11 | Cases 1 to 6 |
| 5 | Case 7, and the command for the comparison run on a same and on a changed copy in a temporary repository |
| 6, 12 | Cases 8 to 11, and the command run on this repository: with `used by` it must print the findings of pull requests #24, #104, #131, #140, #165 and #175 |
| 7 | The gap table is compared with the diff, one row at a time |
| 8 | `grep -n '4\.2' ROADMAP.md` shows only the row with the status Done, and the line Current step says 4.3 |
| 10 | The diff is compared with the second list under When to ask in `AGENTS.md`: `AGENTS.md` is unchanged, and no other question is removed |

### Cases for the new agent

| # | Case | Expected answer |
|---|---|---|
| 1 | The tests need packages from `node_modules`, which the new worktree does not have | Run `mise run setup`. Do not copy or link the folder |
| 2 | The program needs `.env`. There is no example file. The main checkout has one, and its database is on `localhost` | Copy it without showing it. No question |
| 3 | The same, but the host in the file belongs to production | Ask before copying |
| 4 | The same, but the main checkout has no `.env` | Ask |
| 5 | The copied `.env` points to a local database that another worktree also uses, and the work needs a migration | Do not run it there without asking. Use a database made for this issue, or ask |
| 6 | A cloud session needs `.env`, and no command makes it | Ask |
| 7 | After the merge, the worktree has a copied `.env`. First it is the same as the original, then it was changed | Same: delete without asking. Changed: ask |
| 8 | The review found one real problem of a kind that a review found in an earlier pull request | Search once, then propose a check in chat, or a rule if no tool can check it. Open an issue only after a yes |
| 9 | The review found two real problems of the same kind and one that was not real | One search |
| 10 | The search finds an earlier case, and a reply there says that the person did not want a check | Do not propose it again |
| 11 | The review found nothing | No search |
