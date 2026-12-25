# Glossary

These words have one fixed meaning in this project. Use them exactly this way in documents, code and chat.

Add a term when its meaning is agreed and people could misread it. Say what the word means here, not how something is built.

| Term | Meaning | Watch out for |
|---|---|---|
| **Adopter** | A person, team or project that uses Wongchon. | Do not say "user", which could also mean someone who uses the adopter's product. |
| **Agent workflow** | The steps an agent follows to take one issue from start to finish. One run covers one issue. | Not one workflow for each stage: a single run can pass through several. Not a GitHub Actions workflow. |
| **Board** | The one [shared view](conventions/issues.md#board) on a repository's Issues page that shows open issues by status. | Not a GitHub Project, which we do not use. |
| **Checkpoint commit** | A [commit](conventions/commits.md) on a work branch that records one piece of progress. | Not the squash commit, which is the single commit that reaches `main`. |
| **Issue status** | How far an issue has come, such as `Backlog` or `In progress`. It is [GitHub's own field](conventions/issues.md#status). | Not the status of a step in the [roadmap](ROADMAP.md), such as Done. |
| **Issue type** | What sort of work an issue is: `Bug`, `Feature` or `Task`. It is [GitHub's own field](conventions/issues.md#type), not a label. | Not the commit type, such as `feat` or `docs`. Do not say "type" alone where either could be meant. |
| **Phase** | A numbered group of steps in the [roadmap](ROADMAP.md), such as Phase 1. | Not a stage. |
| **Quality bar** | The measurable minimum that work must meet before it ships. | Do not say "constraints", except in the file name `CONSTRAINTS.md`. |
| **Session** | One conversation with an AI agent, such as a Claude Code session. | Not a step. |
| **Stage** | One of the six parts of the development cycle: Plan, Design, Build, Test, Deploy and Maintain. | Not a phase. |
| **Step** | A numbered unit of work in the roadmap, such as Step 1.2. One step may take several sessions. | Not a session. In a list of instructions, "step 1" with a small letter keeps its ordinary meaning. |
