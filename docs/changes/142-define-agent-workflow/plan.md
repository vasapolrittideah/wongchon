# Plan: the workflow of an agent for one issue

Builds [spec.md](spec.md).

1. Check every outside claim that is used against its original page. Write `docs/research/agents/repository-history-and-untested-code.md`, and add the new facts to `agents/workflow.md` and `documents/locations-names-and-agent-reading.md`.
2. Write `conventions/agent-workflow.md`.
3. Update `AGENTS.md` and `CONTRIBUTING.md` so that they point to it.
4. Update `ROADMAP.md`: the status of Step 3.3, its two settled notes, and the notes for Steps 4.2 and 6.2.
5. Read every rule that the table links to, and compare it with the row. Search the repository for text that no longer fits, and change it or open an issue.
6. Run `mise run check`. Delete this folder, open the pull request with a link to `spec.md`, and run the agent's review.

**Proof:**

- Run the commands of section 2 on at least three lines of this repository, one of which moved between files, and reach the right issue each time.
- Try sections 3 and 4 once on a script in `scripts/`, in a copy that is not committed.
- Give a new agent only the repository and three invented tasks, one small, one medium and one large. Ask which steps it would follow. Compare the answers with the table.
- `mise run check` covers format and links. The reviewing agent compares the change with `spec.md` and the issue.

**Undo:** revert the pull request. The rules that the table links to do not depend on it.
