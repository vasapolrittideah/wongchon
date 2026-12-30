# Plan: check the format of pull request descriptions

For [issue #225](https://github.com/vasapolrittideah/wongchon/issues/225), from [spec.md](spec.md). The numbers in brackets are its requirements.

## Order

1. Write `scripts/check_description.py` and `scripts/test_check_description.py` (1 to 8, 10, 14).
2. Run the script on the descriptions of all merged pull requests, and read each one that fails (the fourth criterion of the issue).
3. Add the step to `.github/workflows/pull-request-checks.yml` (7, 9, 11, 13).
4. Change the limit in the template and in `conventions/pull-requests.md`, with the other changes that the Design names for that file (12).
5. Describe the check in `COMMANDS.md`, and fit `REVIEW.md` and `CONTRIBUTING.md` to it (the sixth and eighth criterion).
6. Move the counts and the facts to `docs/research/`, with "Used by" and the links back (asked for by [work-documents.md](../../../conventions/work-documents.md#deleting-them)).
7. Remove the note on this check from `ROADMAP.md` (the eighth criterion).
8. Have a new agent try the changed rule on the cases below, and test the check as [quality-bar.md](../../../conventions/quality-bar.md#testing-a-check) asks.
9. Delete this folder, after moving what still matters, and open the pull request.
10. On that pull request, break the description on purpose and repair it, to see the check fail and pass on GitHub (7, 9).

## Proof

| Requirement | Proof |
|---|---|
| 1 to 6 | A test for each: a description that keeps the rule and passes, and one for each way to break it that fails with the expected message. For 5, summaries with five and with six sentences, and with "e.g.", a file name and a version |
| 7 | A test with several problems in one run, and one with `draft` set to true. On GitHub, the check fails in step 10 of the order |
| 8 | A test for a clean description, and one for `renovate[bot]`. A test that another bot is checked |
| 9 | In step 10 of the order, the check passes after an edit of the description, and the last commit is the same |
| 10 | A test for each case: no variable, no file, broken JSON, and an event without a pull request. Each exits with 2 |
| 11 | The step in the workflow holds no `${{ github.event` in `run`, and `mise run lint` passes with zizmor. A test with a description that holds shell code |
| 12 | `git grep -n -i 'sentences' -- .github conventions/pull-requests.md` names one to five for Summary and no other limit |
| 13 | The diff of the workflow only adds lines. In step 10 of the order, the other steps still run and pass |
| 14 | A test for each case |
| The merged pull requests | The script reports #69 for its six sentences, and #140 and #149 for `FAILED, then fixed:`. Any other result is explained |
| The changed rule | A new agent answers the cases below as expected. It gets the finished files, but not this folder or the Git history |

**Cases for the new agent,** which writes or judges a description from the rules:

| Case | Expected answer |
|---|---|
| A summary with four sentences | Allowed |
| A summary with six short sentences | Not allowed. Shorten it to five or fewer |
| Work on the branch `feat/42-reset-password-link` | The first line is `Closes #42` |
| A typo corrected on the branch `chore/correct-readme-typos` | No `Closes` line, and no other line in its place |
| A check failed, was repaired and now passes | One `PASSED` bullet with what was done and seen. No `FAILED, then fixed` |
| One result that could not be tested and two that passed | `NOT TESTED` first |
| Is a missing link to `spec.md` found by CI? | No. The author and the review look for it |
| A draft for unfinished work | The same format. What is not checked yet is `NOT TESTED` |
