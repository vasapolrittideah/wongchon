# Plan for issue #155

What to build is in [spec.md](spec.md).

1. Change `conventions/pull-requests.md`: the rule under The human's review, the point under The decision brief, and the reason under Why.
2. Link to that rule from `conventions/handoffs.md`, under Going back to an earlier stage.
3. Add the consequence to ADR-0005.
4. Change `ROADMAP.md`: the note for Step 6.2, the row of Step 3.4 and the current step.
5. Search every Markdown file for `brief` and check that no other text says that the brief can be found later.
6. Delete `docs/changes/155-keep-decision-brief/`, run `mise run check`, and open the pull request.

There is no code, so no test. The proof is step 5, the check, and a paper test: take merged pull request #153 and write what a later issue would quote from it, using only GitHub.
