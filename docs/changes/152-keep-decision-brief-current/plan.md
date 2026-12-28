# Plan: keep the decision brief in line with the last commit

For [spec.md](spec.md). Nothing here adds to it.

1. **Test the old rules.** Give a new agent the rules from `main` and the cases below, without the spec, and ask what it does and what the person gets. This shows whether the test can fail.
2. **Change the rules** in the places that the Design table names, starting with "Late fixes" in `conventions/pull-requests.md`. Merge `main` first if [pull request #151](https://github.com/vasapolrittideah/wongchon/pull/151) has been merged by then.
3. **Test the new rules** with the same cases and another new agent. Correct what it gets wrong or cannot answer.
4. **Add the research, the glossary term and the note for Step 6.2.**
5. **Compare every place that mentions the brief or the rounds,** found with a search, with the new rules.
6. **Finish:** go through `spec.md` point by point, delete this folder, run `mise run check`, open the pull request and have it reviewed. The new rules apply to this pull request itself.

## The cases

| | Case | Expected |
|---|---|---|
| 1 | High, a finding that does not block is fixed after the third round | A new agent checks once and updates the brief |
| 2 | Medium, a `(blocking)` finding is fixed after the third round | The same |
| 3 | Medium, a finding that does not block is fixed after the third round | The author agent marks it as fixed but not checked |
| 4 | High, the look after a merge of `main` with a conflict finds two problems, as in pull request #150 | Both are fixed, a new agent checks once, and the brief shows neither as open |
| 5 | The check in case 4 finds one problem that blocks and one that does not | Nothing is fixed. The first goes in the brief as open, the second gets a reply or an issue |
| 6 | The person then asks for a fix | It is fixed and checked once, and the person gets a new brief |
| 7 | `main` moves without a conflict after the brief was written | No check. CI passes, and the brief names the new commit |

## How to undo it

Revert the pull request. The rules are only text, so nothing else has to be put back.
