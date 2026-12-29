# Tests from acceptance criteria

Whether tests written from the code miss its faults, how someone can check that a test really covers a criterion, how the two are linked, and what published processes do with a criterion that no automated test can check. What counts as evidence without a test is in [agents/evidence-that-a-change-works.md](evidence-that-a-change-works.md).

## What the sources say

**Tests that follow the code**

- In a study with five models, Claude Haiku 4.5 among them, tests that were written after faulty code found 14% of the faults. Tests written without that code found 25%. A new conversation with only the task found 11.7% more faults than going on in the one that wrote the code.
- Another study reports in its abstract that tests written from faulty code of real projects found 47% fewer bugs.
- In Spec2Repo, agents built programs from a description. In 31.5% of the failures that the authors looked at, a test by the agent itself reached the requirement that failed. In 200 of those 299 cases, the test expected the same wrong output as the code. The agent had misread the requirement, and its test repeated the mistake.

**Whether a test really covers a criterion**

- pstack imagines that the behaviour breaks and asks whether the test would fail. It takes the expected value from the requirement. This needs only reading.
- agent-skills wants an experiment instead of reading: turn one condition around, run the tests, and put the file back. An agent that may not change files cannot do this.
- OpenSpec's check looks for a test for each scenario of the spec, but does not ask whether the test expects the right thing.
- superpowers has its reviewer treat the report of the author as a claim, and list separately what the change alone cannot show.
- We found no study of how well a model judges whether a test in a pull request checks a criterion. In the nearest one, models chose the correct one of two test cases from the text of a task, where guessing gives 50%. Claude Sonnet 4 chose right in 77.3% and Claude Opus 4 in 71.8%.
- People find it hard too. In a study with programmers, they recognised 73.9% of the correct assertions, but only 49.0% of the wrong ones.
- A test file by itself shows little. Of 86,156 changes to test files by agents, 80.2% had weak checks or none that could be seen. In new files, Claude Code had strong ones in 67%.

**How a criterion and its test are linked**

- BMAD-METHOD writes a table with one row for each criterion: the code, the test or command, and the result that was seen. What was not run is marked as not verified.
- OpenSpec has no link, and its agent searches for the test. In the files that we read of agent-skills, superpowers and pstack, we found no format for one.
- We found no measurement of what such a link costs, or of whether it helps a reviewer.

**Criteria that no automated test can check**

- No source that we found says where "cannot be tested" ends and "hard to test" begins.
- pstack's steps for fixing a bug let the agent skip a test that would be impractical, such as one with a slow or expensive setup. The agent then uses the closest check that can be run, and says why.
- superpowers rejects testing by hand as an excuse. Its exceptions need a person's permission.
- Spec Kit leaves results that show only after a release, such as fewer support tickets, out of its count of covered requirements. Its tasks for writing tests are optional.
- BMAD-METHOD marks work that a person has to do, and names the step.
- NASA knows four ways to verify a requirement: test, demonstration, inspection and analysis.

## Limits of the evidence

- The processes are advice, not measurements.
- Most studies use small tasks and older or smaller models. None gives a number for Opus 5.6, Sonnet 5.6 or Fable 5.2.
- Against the first group of findings, a study with Elixir programs found no difference between tests by the same model and by another one. Its authors showed the code to every model that wrote tests, because more faults were found that way in their first tries. We did not check this against its text.

## Sources

Read on 2026-12-29 by a research subagent. Except for the Elixir study, the author agent checked the numbers against the text of the papers, and the rules against the files of the projects.

- Studies: [tests after faulty code](https://arxiv.org/html/2607.05139), [tests from faulty code of real projects](https://arxiv.org/abs/2409.09464), of which we read only the abstract, [Spec2Repo](https://arxiv.org/html/2612.13254), [choosing between two test cases](https://arxiv.org/html/2507.10535), [programmers and assertions](https://arxiv.org/html/2607.08885), [changes to test files by agents](https://arxiv.org/html/2606.18168v1) and [the Elixir study](https://drops.dagstuhl.de/storage/00lipics/lipics-vol394-esem2026/LIPIcs.ESEM.2026.11/LIPIcs.ESEM.2026.11.pdf)
- pstack: [testing behaviour](https://github.com/cursor/plugins/blob/21a2ea88a5d73022a8f8079f6a710399e343113b/pstack/skills/principle-test-behavior-not-implementation/SKILL.md) and [`tdd`](https://github.com/cursor/plugins/blob/21a2ea88a5d73022a8f8079f6a710399e343113b/pstack/skills/tdd/SKILL.md)
- agent-skills: [`code-review-and-quality`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/code-review-and-quality/SKILL.md)
- superpowers: [`test-driven-development`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/test-driven-development/SKILL.md) and [the prompt for its reviewer](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/subagent-driven-development/task-reviewer-prompt.md)
- BMAD-METHOD: [the last steps of the developer](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/method/bmad-agent-dev/references/finalize.md) and [tickets](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/method/bmad-agent-po/references/ticket.md)
- OpenSpec: [the check of a finished change](https://github.com/Fission-AI/OpenSpec/blob/7c853de78c51fc31a2728296f38eae754b9798d5/src/core/templates/workflows/verify-change.ts)
- Spec Kit: [`analyze`](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/templates/commands/analyze.md) and [`tasks`](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/templates/commands/tasks.md)
- NASA: [product verification](https://www.nasa.gov/reference/5-3-product-verification/)

## Used by

- The rules for [tests for the criteria](../../../conventions/tests.md#tests-for-the-criteria)
- What the reviewing agent [compares](../../../REVIEW.md#tests)
