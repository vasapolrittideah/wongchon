# Plan for issue #138

How the [spec](spec.md) becomes rules. Each numbered step is at least one commit.

1. **Research.** Check each outside figure against its source, then write three files and link them from the rules:
   - `docs/research/pull-requests/risk-levels.md`: how others sort changes by risk, and what predicts harm.
   - `docs/research/pull-requests/human-reading-and-decision-briefs.md`: what people read, and how safe summaries are.
   - `docs/research/agents/when-to-ask.md`: when agents stop, how often people approve, and how questions are asked.
2. **Rules for issues.** `conventions/issues.md`, `conventions/labels.md` and both issue templates.
3. **Rules for reviews and merges.** `REVIEW.md`, `conventions/pull-requests.md` and `conventions/merging.md`.
4. **When to ask.** `AGENTS.md`, `conventions/handoffs.md`, `conventions/work-documents.md` and `conventions/vulnerability-reports.md`.
5. **Decision record.** ADR-0005, and links to it from the replaced parts of ADR-0001.
6. **Other documents.** `docs/principles.md`, `GLOSSARY.md` and `ROADMAP.md`.
7. **Delete** this folder, after going through the spec point by point.

## How it is checked

- `mise run check` passes, which also finds links to files and headings that do not exist.
- A search finds no remaining link to "Read every line" or to the temporary definition of high risk, and no rule that still asks at every difference from `spec.md`.
- Each row of the tables in the spec is found in the rules.
- Three made-up changes, one for each level, are rated with the new text by an agent that has not seen this work.
