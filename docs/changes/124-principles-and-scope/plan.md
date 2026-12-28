# Plan: Wongchon's principles, scope and adjustable values

What to build and why is in [spec.md](spec.md). This file says only in which order, and how each part is checked.

1. **Research.** Open the sources again, then write one file in `docs/research/tooling/` on how other tools let projects adjust their rules, and one in `docs/research/agents/` on the settings of a Claude Code plugin.
   - Check: every claim is found in the text of its source, or the file says that only a subagent read it.
2. **Principles and decision record.** Write `docs/principles.md` and ADR-0002, with links to the research.
   - Check: each principle has a reason, something it supports and something it rules out. Compare both files with ADR-0001 and `README.md`.
3. **Documents that change with them.** `README.md`, `AGENTS.md`, `conventions/branches.md`, ADR-0001, `GLOSSARY.md`, and the "Used by" sections.
   - Check: search the repository for text that contradicts the principles or repeats them.
4. **Roadmap.** Finish Step 2.2, remove its notes and add the new ones.
   - Check: no reference to an open Step 2.2 is left.
5. **Delete `docs/changes/124-principles-and-scope/`** after going through the spec point by point.
   - Check: every point has a new place, and no link to the folder is left.
6. **Pull request and review.** Run `mise run check`, open the pull request, run up to three rounds of the agent's review, and tick the acceptance criteria.

No tests are added, because only documents change. `mise run check` covers format and links.
