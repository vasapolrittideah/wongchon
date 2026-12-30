# Plan: check the "Used by" sections in `docs/research/`

For [issue #224](https://github.com/vasapolrittideah/wongchon/issues/224), from [spec.md](spec.md). The numbers in brackets are its requirements.

## Order

1. Write `scripts/check_used_by.py` and `scripts/test_check_used_by.py` (1 to 9, 12 to 14).
2. Run the script on the repository, without adding it to `mise.toml` yet. Compare its result with the counts in the spec: 9 missing entries, 71 entries without a link back, and 3 entries with other steps. Explain each difference before going on (6).
3. Go through the entries without a link back, one file in `conventions/` or at the root at a time. Add the link or remove the entry, as the Design says. Keep a list of the removed ones with the reasons for the pull request (4, 10, 11).
4. Add the missing entries and correct the steps in `docs/research/` (2, 3).
5. Remove the note on this check from `ROADMAP.md`, fit the text around it to the two checks that are left, and take Step 4.7 out of the entry in `docs/research/agents/recurring-mistakes.md` (3, and the last criterion of the issue).
6. Add the script to `lint` in `mise.toml` (6).
7. Add the rule to `AGENTS.md`, describe the check in `COMMANDS.md`, and change the example and the table "Who checks what" in `REVIEW.md` (the first, sixth and seventh criterion of the issue).
8. Test the check as [quality-bar.md](../../../conventions/quality-bar.md#testing-a-check) asks, and have a new agent try the rule on the cases below.
9. Delete this folder, after moving what still matters (asked for by [work-documents.md](../../../conventions/work-documents.md#deleting-them)).

## Proof

| Requirement | Proof |
|---|---|
| 1 to 5 | A test for each: one made-up repository that keeps the rule and passes, and one that breaks it and fails with the expected message. For 3, also a step that is missing, a step without a link, a nested list item and a table row |
| 6 | A test with several problems in one run. `mise run check` on a copy with a known violation reports a failure |
| 7 | `mise run check` passes on the finished branch, and in CI |
| 8 | `git status` is the same before and after a run of the script |
| 9 | A test for each case. `mise run lint` in a folder without a Git repository fails too |
| 10 | `git diff origin/main -- docs/research` shows every removed line of a "Used by" section. Each is named in the pull request, or is there again with other words |
| 11 | The other commands in `lint` and their settings are unchanged in the diff. The reviewing agent compares each changed line in `conventions/` with the old one |
| 12 to 14 | A test for each case |
| The rule in `AGENTS.md` | A new agent answers the cases below as expected. It gets the finished files, but not this folder or the Git history |

**Cases for the new agent,** each with the question what has to change, and where:

| Case | Expected answer |
|---|---|
| A new sentence in `conventions/tests.md` links to `docs/research/agents/memory.md` | "Used by" in `memory.md` gets a link to `conventions/tests.md` |
| One research file gets a link to another one | Nothing |
| A note for Step 6.2 in `ROADMAP.md` gets a link to a research file that already lists `ROADMAP.md` with Step 4.5 | The entry names Step 6.2 too |
| "Used by" lists `conventions/commits.md`, whose rule rests on the research but has no link to it | Add the link in `commits.md`. Keep the entry |
| "Used by" lists `conventions/labels.md`, but the rule that used the research is gone | Remove the entry |
| A setting in `biome.json` was chosen because of the research | List `biome.json`. It needs no link back |
| A new rule rests on research, has no link to it, and `mise run check` passes | Add the link and the entry anyway, because the check cannot find this |
