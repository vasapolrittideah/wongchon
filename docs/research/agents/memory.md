# Agent memory

What an agent keeps outside the repository between sessions: how Claude Code's auto memory works and what belongs in it, and how Andrej Karpathy's LLM Wiki is built. Notes that an agent keeps during a task are in [agents/progress-notes-and-lasting-lessons.md](progress-notes-and-lasting-lessons.md).

## What the sources say

**Claude Code's auto memory**

- Claude Code's auto memory is a folder in the person's home directory, shared by all worktrees of a repository. The first 200 lines or 25 KB of its index, `MEMORY.md`, load in every session, and the other notes when needed.
- Its documentation puts standards, workflows and architecture in `CLAUDE.md`, which a team shares through version control. Auto memory is for preferences, corrections and facts that the code and the Git history do not show.

**LLM Wiki**

- Andrej Karpathy's LLM Wiki is an idea for a personal knowledge base that an agent writes. It has original sources that never change, pages that the agent writes from them, and a file with instructions. An index lists the pages, and a log records what was done.
- The agent adds new sources to the wiki, answers questions from it, and checks it for contradictions, old statements and pages without links. Karpathy says that the index is enough for about 100 sources and hundreds of pages.

## Limits of the evidence

- Claude Code's documentation does not say whether auto memory is shared with other people. That it is not is our conclusion from where the folder is.
- We found no study that compares notes in a repository with an agent's own memory. Karpathy gives no measurements.

## Sources

Read on 2026-12-26.

- [How Claude remembers your project](https://code.claude.com/docs/en/memory)
- [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f), by Andrej Karpathy

## Used by

- The rule on keeping project knowledge in the repository in [AGENTS.md](../../../AGENTS.md#documents)
