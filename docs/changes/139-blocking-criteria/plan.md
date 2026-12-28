# Plan: criteria for blocking findings

Builds option B of [spec.md](spec.md). If the maintainer chooses option A, steps 1 and 4 stay the same, step 2 is left out, and step 3 says that nothing changes.

1. Check every outside claim against its original page. Write `docs/research/pull-requests/severity-of-findings.md` with the outside facts, our two results and their limits. Link to it from `code-review.md`.
2. Change the two cases and add the sentence in `REVIEW.md`, with a short reason that links to the research file.
3. Update `ROADMAP.md`: remove the note for Step 3.2, mark the step as done, name Step 3.3 as the current step, and extend the note for Step 6.2.
4. Search the repository for text that repeats the old cases, and make it fit.
5. Run `mise run check`. Delete this folder, open the pull request with a link to `spec.md`, and run the agent's review.

**Proof:** the sorting in `spec.md` used exactly the wording of step 2, so it is repeated only if the wording changes. `mise run check` covers format and links. The reviewing agent compares the change with `spec.md` and the issue.

**Undo:** revert the pull request. Nothing else depends on the wording.
