# Plan formats

Which parts published formats give to a plan for building software that is already designed, how detailed its steps are, what they accept as proof, when a plan counts as ready, where its approval is recorded, and what the earlier plans in this repository looked like.

## What the sources say

**Parts, detail and proof**

| Source | Parts | Detail of a step | Proof |
|---|---|---|---|
| Playbook, sample `plan.md` | Files that change, order of work, risks, proof. The text does not say which are required | One line | Test files, and a screenshot that matches the mock |
| superpowers, `writing-plans` | A header with the goal, the spec and constraints for the whole work, then tasks | Exact paths, signatures, test code, commands and their expected output. Few function bodies | A test that fails first and then passes |
| spec-kit | `plan.md` holds the technical context and the structure. `tasks.md` holds the steps in phases | One line with an ID and a file path | A way to test each user story alone |
| OpenSpec, `tasks.md` | Groups of checkboxes with numbers | One line, small enough for one session | Every task says how it is verified: a test, a command, behaviour that can be observed, or something that was delivered |
| BMAD-METHOD, `bmad-build` | Intent, boundaries, edge cases, a map of the code, tasks, design notes, verification | A file, an action and the reason | Commands with the expected result, or what to look at by hand |
| agent-skills, `planning-and-task-breakdown` | Overview, architecture decisions, tasks, risks, open questions | Files and criteria, at most about five files | Commands for tests and the build, or a check by hand |
| Kiro, one example in its repository | Overview, tasks with numbers, notes | Names of files and functions | Tasks for tests, mostly marked as optional |
| OpenAI, ExecPlans | Four required sections: progress, surprises, decisions, and what came out of it. The sample adds others | Full paths, exact commands and expected output | Behaviour that a person can observe |

- BMAD-METHOD deletes a section that does not apply and does not write "N/A".
- Claude Code's documentation of plan mode describes no format.

**Work without tests**

- OpenSpec has one rule for all work: each task names its proof, and a test is only one of four kinds. Its example task writes a document and proves it by running the command in that document. Tests and documents belong to the group of tasks that needs them, not to a last group.
- BMAD-METHOD asks what to look at by hand when no command applies.

**When a plan is ready**

| Source | Who checks | What is checked |
|---|---|---|
| Playbook | An engineer, by asking what could break, what is riskiest and which options were left out | Someone who has never seen the conversation could build it from the plan alone |
| superpowers | The agent itself, then a person | Every requirement has a task, nothing is vague, names agree, and the plan is not several times longer than the spec |
| spec-kit, `analyze` | An agent that may only read | Requirements without a task, tasks without a requirement, contradictions and ambiguity |
| OpenSpec | A person, with a checklist for about two minutes | Tasks without a requirement, one huge task, and work outside the agreed scope |
| BMAD-METHOD | The agent itself, then a person | A standard that includes: no known gap is open, and nothing contradicts itself |
| ExecPlans | Not said | A newcomer without knowledge of the repository could finish it from the plan alone |

- superpowers first had a second agent review the plan, and replaced it with a check by the author. Its notes say that this finds three to five real problems in about 30 seconds instead of about 25 minutes, with a similar rate of defects. These are the project's own figures.

**Where the approval is recorded**

- BMAD-METHOD sets `status: ready-for-dev` at the top of the plan, without a name or a date in the template. A new session can then start the build. From then on only a person may change the part with the intent.
- The playbook commits the approved plan and counts it as part of the audit trail.
- We found no place for the approval in the files that we read of superpowers, spec-kit, OpenSpec, agent-skills, Kiro and ExecPlans, nor in the documentation of Claude Code's plan mode.

**Keeping requirements and design out**

- OpenSpec, spec-kit and Kiro's example link tasks to requirements, mostly by number. This lets a reader look for gaps in both directions.
- superpowers links to the spec but copies the constraints for the whole work. BMAD-METHOD keeps intent and plan in one file.
- ExecPlans does the opposite: the plan repeats everything that the reader needs.

## What we observed

On 2026-12-29 we read the last version of all 15 `plan.md` files that merged pull requests of this repository had on their branches, from [pull request #125](https://github.com/vasapolrittideah/wongchon/pull/125) to [pull request #171](https://github.com/vasapolrittideah/wongchon/pull/171). No format was fixed when agents wrote them.

- All 15 have numbered steps in order, and name the files in the steps. None has a separate list of files.
- Fourteen say what proves the work, apart from the steps or for each step. The part has several names, such as What proves it, How it is checked, Checks and Proof. The other one only has checks as steps.
- None of the work changed the code of a product. The proof is `mise run check`, a search for text that no longer fits, a comparison with each criterion or source, or a new agent that applies the new rules to made-up cases. Seven plans use such an agent.
- Six say how to undo the work or what could go wrong, which belongs in `spec.md` today.
- None records a yes to the plan itself. Two mention that the spec was accepted.
- They have 94 to 438 words, with a median of 243.

## Limits of the evidence

- The sources show what their authors prescribe, not that it works.
- "We found no place" covers the files that we read, not each whole repository.
- Nothing was installed or run. Kiro's format comes from one example.
- All 15 plans of this repository are about rules and documents. None is about code.

## Sources

Read on 2026-12-29 by a research subagent. The author agent checked the main statements on the playbook, superpowers, spec-kit, OpenSpec, BMAD-METHOD, agent-skills, Kiro's example and ExecPlans against the files below. It did not check the documentation of Claude Code again.

- [The AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook), the stage Build
- superpowers: [`writing-plans`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/writing-plans/SKILL.md) and the [release notes](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/RELEASE-NOTES.md)
- spec-kit: the templates for the [plan](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/templates/plan-template.md) and the [tasks](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/templates/tasks-template.md), and the command [`analyze`](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/templates/commands/analyze.md)
- OpenSpec: [the schema](https://github.com/Fission-AI/OpenSpec/blob/7c853de78c51fc31a2728296f38eae754b9798d5/schemas/spec-driven/schema.yaml) and [how to review a change](https://github.com/Fission-AI/OpenSpec/blob/7c853de78c51fc31a2728296f38eae754b9798d5/docs/reviewing-changes.md)
- BMAD-METHOD, `bmad-build`: [the template](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/method/bmad-build/plan-template.md), [the workflow](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/method/bmad-build/workflow.md) and [the planning step](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/method/bmad-build/step-02-plan.md)
- [agent-skills' `planning-and-task-breakdown`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/planning-and-task-breakdown/SKILL.md)
- [A task list in Kiro's repository](https://github.com/kirodotdev/Kiro/blob/efac9e3a1e15f48b347d83bf6e8d1488e6808520/.kiro/specs/github-issue-automation/tasks.md)
- [OpenAI's article on ExecPlans](https://github.com/openai/openai-cookbook/blob/c57984af4a98bdca7fc46ac461f32e184ee98ad9/articles/codex_exec_plans.md)
- [Claude Code: permission modes](https://code.claude.com/docs/en/permission-modes)

Whether a plan or a check of it helps is in [documents/what-helps-in-a-plan.md](what-helps-in-a-plan.md).

## Used by

- [conventions/work-documents.md](../../../conventions/work-documents.md#what-they-contain): what `plan.md` contains and when it is ready
