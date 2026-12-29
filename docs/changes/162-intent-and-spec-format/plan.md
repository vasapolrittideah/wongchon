# Plan: the format and location of `intent.md` and `spec.md`

For [spec.md](spec.md) and [issue #162](https://github.com/vasapolrittideah/wongchon/issues/162). All of it is one pull request.

## Order

1. **`conventions/work-documents.md`:** the new section What they contain (requirements 1 to 20), the folder (22), the rows for deleting (21), the shorter paragraph on Step 4.2 (26) and the reasons.
2. **The rules that link to it:** `conventions/vulnerability-reports.md`, `conventions/pull-requests.md`, `conventions/handoffs.md`, `conventions/issues.md`, both issue templates, `AGENTS.md` and `GLOSSARY.md`.
3. **The records:** the rows in ADR-0001 and ADR-0003, and Used by in the two research files.
4. **`ROADMAP.md`:** the notes for Steps 4.1, 4.2, 5.2 and 5.3, and the status of Step 4.1.
5. **Before the pull request:** go through `spec.md` point by point, move what still matters, and delete `docs/changes/162-intent-and-spec-format/`.
6. **Pull request:** open it, set the status of the issue, have a new agent review it, tick the acceptance criteria and pass on the decision brief.

Commit after each of the steps 1 to 5.

## Checks

| What | How |
|---|---|
| Format and lint | `mise run check` passes after each step |
| No old folder name (requirement 23) | `git grep -n 'docs/changes'` finds only links with a commit ID |
| The new folder is checked and can be found (22) | Put a file with a mistake in `docs/.active-work/`, see that `mise run lint` reports it and that the command in the rules lists it, then remove the file |
| Links to headings | Open each new or changed link to a heading, and compare it with the heading in the file |
| Every section has a place when it is deleted (21) | Go through the sections in requirements 9, 14 and 16 and the table, one by one |
| Rules that must not change (25) | Read the diff of `conventions/work-documents.md` for a changed meaning in Writing them, Departing from them and Deleting them |
| The format can be used | This work's own `spec.md` has the names and the order of requirement 19 |
| Works on an advisory | Read the steps in `conventions/vulnerability-reports.md` with the new sections, from the first comment to the yes. Nobody can test this on a real advisory now |
| Criteria of the issue | Compare each one with the final text |

No test in code is added, because nothing in `scripts/` changes.
