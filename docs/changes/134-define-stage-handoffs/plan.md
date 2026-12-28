# Plan for the handoffs between the six stages

What to build and why is in [spec.md](spec.md). The acceptance criteria are in [issue #134](https://github.com/vasapolrittideah/wongchon/issues/134).

1. Write `conventions/handoffs.md`.
2. Point to it from `AGENTS.md`, `CONTRIBUTING.md`, `docs/principles.md`, `GLOSSARY.md` and `README.md`, and change the item under "When to ask" in `AGENTS.md`.
3. Move the five rows about review in ADR-0001 and add the note.
4. Close Step 3.1 in `ROADMAP.md`.
5. Go through `spec.md` point by point, check that each point has a place, and delete this folder.
6. Open the pull request.

## What proves it

- `mise run check` passes, which includes the links between files.
- A search for the stages, the handoffs and the review in every rule file finds nothing that contradicts `conventions/handoffs.md`.
- Each acceptance criterion is compared with the final files.
