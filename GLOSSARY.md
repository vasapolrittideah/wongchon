# Glossary

These words have one fixed meaning in this project. Use them exactly this way in documents, code and chat.

Add a term when its meaning is agreed and people could misread it. Say what the word means here, not how something is built.

| Term | Meaning | Watch out for |
|---|---|---|
| **ADR** | Architecture decision record: a file in [docs/decisions/](docs/decisions/) that says what we chose and why. Each one is called by its number, such as ADR-0001. | Not a research file, which says what outside sources say. |
| **Adjustable value** | A value in a rule that an adopter may change, within limits. The [list](docs/principles.md#what-adopters-may-adjust) names every one. | Not a fact that each project fills in, such as its commit scopes, and not an exception to a rule. |
| **Adopter** | A person, team or project that uses Wongchon. | Do not say "user", which could also mean someone who uses the adopter's product. |
| **Agent workflow** | The [steps](conventions/agent-workflow.md) an agent follows to take one issue from start to finish. One run covers one issue. | Not one workflow for each stage: a single run can pass through several. Not a GitHub Actions workflow. |
| **Attempt** | One or more changes meant to solve a problem, and then the same check again. An agent [counts the failed ones](conventions/agent-workflow.md#when-a-problem-does-not-give-way) to know when to stop and ask. | Not every run of a check, and not a round of the agent's review. |
| **Board** | The one [shared view](conventions/issues.md#board) on a repository's Issues page that shows open issues by status. | Not a GitHub Project, which we do not use. |
| **Checkpoint commit** | A [commit](conventions/commits.md) on a work branch that records one piece of progress. | Not the squash commit, which is the single commit that reaches `main`. |
| **Cloud session** | A Claude Code [session](conventions/cloud-sessions.md) that runs on a machine of Anthropic, with a clone of its own. | Not a session in the desktop app or the terminal that works on a person's computer. |
| **Decision brief** | The [short text](conventions/pull-requests.md#the-decision-brief) from which a person decides whether to merge, written by the reviewing agent. | Not the description of the pull request, which the author writes, and not the agent's review, which lists the findings. |
| **Draft advisory** | A [private record of a vulnerability](conventions/vulnerability-reports.md#recording-it-in-a-draft-advisory) on GitHub, which only admins and the people added to it can read. | Not a draft pull request, which everyone who can see the repository can read. |
| **Eval** | A test of an agent: a piece of work with a known correct result, which shows how well the agent does it. | Not a test of the code. |
| **Handoff** | What one stage gives to the next, who approves it, and what proves that it is done. See the [list of handoffs](conventions/handoffs.md). | Not an agent that stops and gives a step to a person. |
| **Intent** | What is wanted and why, for one piece of large work. It is written in `intent.md`. See [ADR-0001](docs/decisions/0001-adapt-the-two-ai-native-sdlc-articles.md#sizes-of-work-and-their-documents). | Not the spec, which adds the requirements and the design. |
| **Issue status** | How far an issue has come, such as `Backlog` or `In progress`. It is [GitHub's own field](conventions/issues.md#status). | Not the status of a step in the [roadmap](ROADMAP.md), such as Done. |
| **Issue type** | What sort of work an issue is: `Bug`, `Feature` or `Task`. It is [GitHub's own field](conventions/issues.md#type), not a label. | Not the commit type, such as `feat` or `docs`. Do not say "type" alone where either could be meant. |
| **Lasting lesson** | Something that one piece of work showed and that later work needs, but that the code, the tests and the tools do not already say. A fact and a rule [reach the documents in different ways](conventions/agent-workflow.md#lasting-lessons). | Not a failed attempt, which matters only for the problem at hand unless later work would probably repeat it. |
| **Late fix** | A fix to a pull request that [no round of the agent's review is left to cover](conventions/pull-requests.md#late-fixes). | Not a late finding, which is a problem that an agent comes across in a part that has not changed since an earlier round. |
| **Main checkout** | The folder that the repository was cloned into, as opposed to a [worktree](conventions/branches.md#one-worktree-for-each-branch). | Not the branch `main`. The main checkout can have another branch checked out. |
| **Phase** | A numbered group of steps in the [roadmap](ROADMAP.md), such as Phase 1. | Not a stage. |
| **Plan** | How one issue will be built: what will be done, in which order, and which tests prove it. It is written in `plan.md`. See [ADR-0001](docs/decisions/0001-adapt-the-two-ai-native-sdlc-articles.md#where-each-document-lives). | Not a stage. `plan.md` is written in the stage Build, while the stage Define decides what is wanted. |
| **Progress note** | The body of a [`wip:` commit](conventions/commits.md#unfinished-work), from which a session that has not seen the conversation goes on with unfinished work. For a vulnerability that is fixed in private, it is a comment on the advisory. | Not `plan.md`, which holds only the plan, and not a file. The research files also use the words for notes that other tools keep in a file. |
| **Quality bar** | The measurable minimum that work must meet before it ships. | Do not say "constraints", except in the file name `CONSTRAINTS.md`. |
| **Risk level** | How much harm a change could do if it is wrong: [Low, Medium or High](conventions/issues.md#risk-level). It decides what a person approves and reads. | Not the work size, which has a medium of its own. A change of one line can be High. |
| **Session** | One conversation with an AI agent, such as a Claude Code session. | Not a step. |
| **Side session** | A session that is [nested under another one](conventions/merging.md#archiving-the-sessions) in Claude Code's desktop app. | Not a subagent, which belongs to the session that started it. |
| **Spec** | The requirements and the design of medium or large work, written in `spec.md` before the build and deleted after it. See [ADR-0001](docs/decisions/0001-adapt-the-two-ai-native-sdlc-articles.md#where-each-document-lives). | Not a lasting description of a feature. Tests say what a feature must do now. |
| **Stage** | One of the six parts of the development cycle: Define, Design, Build, Verify, Deploy and Maintain. | Not a phase. Anthropic's [playbook](docs/research/agents/ai-native-sdlc.md) calls Define "Plan" and Verify "Test", and the research files keep the names of their sources. |
| **Step** | A numbered unit of work in the roadmap, such as Step 1.2. One step may take several sessions. | Not a session. In a list of instructions, "step 1" with a small letter keeps its ordinary meaning. |
| **Work size** | Small, medium or large, decided by two questions: does the work need design, and does it need several pull requests? It decides which documents the work gets. See [ADR-0001](docs/decisions/0001-adapt-the-two-ai-native-sdlc-articles.md#sizes-of-work-and-their-documents). | Not the number of changed lines, and not the risk level. |
