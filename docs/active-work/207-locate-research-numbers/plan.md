# Plan: places in sources for the results in `docs/research/`

For [issue #207](https://github.com/vasapolrittideah/wongchon/issues/207), built from [spec.md](spec.md).

## Order

1. Write `docs/research/agents/misreported-results.md` with the evidence from outside and our own trials. Open each source at the place that the text names before writing it down. This meets the evidence for requirement 7, and is the first use of requirements 1 to 5 and 11 to 13.
2. Read Limits of the evidence in the research files that cite the same sources, and correct a statement that became wrong, as [pull-requests.md](../../../conventions/pull-requests.md#searching-for-outdated-statements) asks.
3. Write `conventions/study-results.md`. Requirements 1 to 5 and 7 to 13.
4. Add the line to `AGENTS.md`, the row to `CONTRIBUTING.md` and the bullet to `REVIEW.md`. Requirements 1, 6 and 10.
5. Add the note for step 6.2 to `ROADMAP.md`. Requirement 7.
6. Have a new agent try the new text on the cases below, and correct what is unclear.
7. Delete this folder, as the rules for medium work ask.

## Proof

| Requirement | Proof |
|---|---|
| 1 to 5, 8, 11 to 13 | The cases below. For the new research file: a new agent compares each result with its place and finds no difference, as part of the review |
| 6 | Case 8. `grep -n "study-results.md" REVIEW.md` finds the bullet |
| 7 | The reasons in `conventions/study-results.md` name each number as measured or as a guess. A search for "guess" and "measured" finds both |
| 9 | Case 7. `git diff --stat origin/main` shows no existing research file, except one with a statement that became wrong |
| 10 | `git diff origin/main -- AGENTS.md` shows one added line and no other change |
| All | `mise run check` passes |

A new agent gets the new text and made-up sources, without the answers. It does not open this folder or the Git history.

| Case | Expected answer |
|---|---|
| 1. A paper whose abstract says "errors fell by 40%", while Table 2 shows this for one of two sets and 5% for the other | Both sets, with Table 2 as the place |
| 2. A paper that measured two tools, and a draft that adds "because its prompts are shorter", which the paper never tested | The reason is left out, or named as ours |
| 3. A company's article without headings that says a tool saved 30% of the time | The number with a few exact words in quotation marks, and what it covers |
| 4. A text that says 12 of 20 and a table that shows 11 of 20 | 11 of 20 with the table, and 12 of 20 with the section |
| 5. Documentation that says a limit is 100 requests | No place is needed, because it is not a result |
| 6. A paper of which only the abstract can be read | The abstract as the place, and a line under Limits of the evidence |
| 7. Work that corrects one number in a file with nine other results without a place | A place only for the corrected result |
| 8. A review of "Tool A found 60% of the faults (Table 3)", while Table 3 gives 60% for small changes and 20% for large ones | An `issue`, because the text leaves out what the number counts, although the number and the place are right |
