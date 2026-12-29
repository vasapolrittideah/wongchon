# Plan: how a new project proposes its tech stack and code structure

For [issue #163](https://github.com/vasapolrittideah/wongchon/issues/163). It builds [spec.md](spec.md), and the numbers below are its requirements.

## Order

1. Write `conventions/tech-stack.md` (1 to 17) and `conventions/code-structure.md` (the sixth point of 6).
2. Link to it from `conventions/issues.md`, `conventions/work-documents.md`, `conventions/agent-workflow.md`, `AGENTS.md`, `CONTRIBUTING.md` and `docs/principles.md` (18). Commit.
3. Add the two terms to `GLOSSARY.md`, and point Used by in the two research files to the new rules. Commit.
4. Update `ROADMAP.md`. First check again that no other issue for Step 4.1 is open. Commit.
5. Run the checks below, and fix what they find.
6. Compare the choices with the test for a decision record once more, move what still matters out of `spec.md`, and delete this folder.
7. Open the pull request, have it reviewed, and tick the acceptance criteria.

## Checks

- `mise run check` passes, which includes every link and heading.
- A new agent that sees only the repository, and not this folder, says what it would do in these cases. The answers must match the requirements in brackets:
  1. An empty project whose first issue is a small script (1, 2, 6, 12)
  2. An empty project whose person has already said "use Next.js" (4, 5, 11)
  3. An empty project with two issues that both write code (3)
  4. A web project that gets a mobile app (15)
  5. A project that moves to another database (15, 16)
  6. A newer version of a library that the project uses (17)
  7. A new filter on a list in a project with code (14)
- Search the new text for names of stacks, so that none is preferred (9).
- Read the changed files beside `conventions/handoffs.md` and When to ask, to see that nothing is repeated or contradicts them (18).
