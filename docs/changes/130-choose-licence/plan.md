# Plan: a licence for Wongchon

Builds [130-choose-licence/spec.md](spec.md). The maintainer accepted it on 2026-12-28 and chose MIT-0 for the whole repository.

1. Add `LICENSE`. Compare it with the MIT-0 text on choosealicense.com: only the copyright line may differ.
2. Add ADR-0004, then link to it from ADR-0003 and `docs/research/documents/licences.md`.
3. Add the rule on material from other projects to `AGENTS.md`.
4. Name the licence in `README.md`, and update `ROADMAP.md`.
5. Run `mise run check`, and search for mentions of the licence that no longer fit.
6. Delete this folder and open the pull request.
