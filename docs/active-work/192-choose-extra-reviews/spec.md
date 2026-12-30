# Extra reviews of a change

Issue: [#192](https://github.com/vasapolrittideah/wongchon/issues/192). This file is not finished. It holds only what a person has decided so far.

## What a person decided

**Does an agent run `/code-review`, and when?** Not as a regular step. A person can still ask for it. Not chosen: running it before the pull request for changes to code, and running it in place of the first round of the agent's review. The trial of Step 6.2 also compares it with a second general reviewer, because nobody has measured what it finds or costs. Decided by @vasapolrittideah on 2026-12-30.

**Which tool does a security review?** The agent that already does each round of the review, with security instructions in `REVIEW.md`. Not chosen: `/security-review`, a second agent with our own security instructions, and Anthropic's GitHub Action. Step 6.2 tests the second agent. Decided by @vasapolrittideah on 2026-12-30.

**Which changes get a security review?** Every change to something that a program runs or reads, or to instructions that agents follow. A change to nothing but documents that explain something gets none. Sensitive subjects, such as signing in, permissions, secrets and data from users, are what the reviewer looks for in those changes. Not chosen: every reviewed change, only changes to sensitive subjects, and only changes with the risk level High. Decided by @vasapolrittideah on 2026-12-30.
