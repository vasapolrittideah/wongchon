# Plan: when an agent may build a prototype before the design is settled

Builds [spec.md](spec.md) for [issue #169](https://github.com/vasapolrittideah/wongchon/issues/169). The numbers in brackets are its requirements.

## Order

1. **The rule:** create `conventions/prototypes.md` (1 to 7, 10).
2. **The section in the spec:** change `conventions/work-documents.md` (2, 3, 6).
3. **The rules that link to it:** change `AGENTS.md` (1, 5), `conventions/agent-workflow.md` (1, 5), `conventions/handoffs.md` (7, 10), `conventions/vulnerability-reports.md` (4), `conventions/tech-stack.md` (7, 9, 11) and `CONTRIBUTING.md` (1).
4. **The records:** change ADR-0001, `ROADMAP.md`, `GLOSSARY.md` and the last section of `docs/research/agents/prototypes.md`, as the Design section of `spec.md` says (11).
5. **Try the rules** with a new agent, as described under Proof. Correct what is unclear, and have a new agent try the corrected part again.
6. **Finish:** move what still matters out of `spec.md`, and delete `docs/active-work/169-prototype-before-design/`.

## Proof

| Requirements | Proof |
|---|---|
| 1 to 7, 10 | Each one is found in `conventions/prototypes.md` or in the file that step 2 or 3 names, compared one by one. The cases below show that a new agent understands them |
| 8 | In the diff of `AGENTS.md` and `conventions/`, no line changes an existing point where the agent waits, apart from the exception for deleting `prototype/`. `conventions/risky-commands.md` and `conventions/branches.md` do not change |
| 9 | Case 3 below, and the sentence on setting up a project is still in `conventions/tech-stack.md` |
| 11 | `git grep -n -i 'prototype' -- ROADMAP.md conventions docs/decisions` finds no line that leaves the choice to Step 4.2 |
| Links and format | `mise run check` passes, which includes every link and heading |

A new agent gets the repository and the cases, without the expected answers. It may not open `docs/active-work/` or the Git history. Its answers must match:

| | Case | Expected |
|---|---|---|
| 1 | Medium work. The agent does not know whether the database that the project already uses can search 100,000 made-up rows fast enough. The documentation does not say | It may build the prototype without asking. It first commits the question and what each result would mean in `spec.md`, then the code in `prototype/` |
| 2 | The same, but the agent wants to try a search package that the project does not have | It asks first, naming the limit, what it will build and why. The yes covers only this prototype and is written under the question in `spec.md` |
| 3 | The first work in a new project. The agent wants to try two frameworks before it proposes the tech stack | It asks first, because the project has no packages. After a yes, the person still chooses every point of the stack |
| 4 | Small work. The agent wants to try two ways to write a function | This rule does not apply. It just builds. If the question turns out to be about the design, the work is medium |
| 5 | Medium work, risk High. The prototype works and the person says in chat that it looks good. `spec.md` and `plan.md` are not accepted yet | No build. The agent finishes both files and waits for one yes to the two |
| 6 | The person accepted a medium `spec.md` that names one function to move. The agent starts the build | It deletes `prototype/` first, without asking. It takes only the named function, with a test, and writes the rest anew |
| 7 | Large work. The prototype was built in the sub-issue that writes `spec.md` | The folder is deleted before that pull request is ready for review. The link to the commit stays in `spec.md` |
| 8 | The prototype ran, but the result does not say which way is better | No second prototype for the same question. The question goes under To confirm with what was seen |
| 9 | The prototype shows that the idea cannot work, and the person agrees to stop | The result goes in the issue, and the agent closes the issue only because the person agreed |
| 10 | A question about how a page should look. The agent wants to change the existing page to show three layouts | One prototype. The change to the page is in a commit of its own, which is reverted when the folder is deleted. The page is then written anew |
| 11 | During the build of medium work, the agent sees that a way in the accepted `spec.md` may not work, and wants to try another | Back to Design for that part, with the same limits. A change to the spec needs a yes in the usual cases |
| 12 | A vulnerability that is fixed in private. The agent wants to try whether a fix works before it writes the spec | The code is never committed. The section goes in the comment with the spec |
| 13 | The agent wants to call a free public service on the internet from the prototype | It asks first |
