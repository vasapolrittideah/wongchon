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

The first agent gave the expected answer in all 13 cases, but found the text unclear in several places. Before it started, it had already seen the last five commit subjects and a few short quotes from the chat, which it reported itself. After the corrections, a second new agent gets these:

| | Case | Expected |
|---|---|---|
| 14 | Small work. The agent wants to try a package that the project does not have | The rule on prototypes does not apply and asks for no yes. It builds as usual, and checks whether the work is still small |
| 15 | The agent is about to push a rough prototype that does not pass `mise run check` | It commits it as `wip:` and pushes. It does not clean the code up |
| 16 | The person said yes to a medium `spec.md`. `prototype/` still fails the check, and the yes has to be pushed | One commit records the yes and deletes the folder, then it is pushed |
| 17 | The prototype crashes at the first run | The agent corrects it. This is the same prototype. After three attempts without progress it follows the rule in `agent-workflow.md` |
| 18 | The result shows that the idea cannot work, and the person agrees to stop | A comment on the issue with the question, the result and the important lines of the code. The issue is closed. Deleting the branch needs a yes |
| 19 | A vulnerability that is fixed in private. No private fork exists yet, and the agent wants to try a fix | A temporary copy of the project outside the repository, never committed. The question is written in a file there first |
| 20 | A sub-issue that builds a part of large work finds that the accepted `spec.md` may be wrong | Back to Design for that part, in that sub-issue, with the same limits. A yes only if the change to the spec needs one |
| 21 | Medium work. The prototype needs a package that the project does not have | The question is written and committed first, then the agent asks, then it writes the yes under the question, then it builds. The package is installed for the prototype only |
| 22 | The prototype wants to call a hosted service that the project already uses | It asks first |

The second agent gave the expected answers in cases 14 to 22 and named five places that needed a guess. After the corrections, a third new agent gets these:

| | Case | Expected |
|---|---|---|
| 23 | The prototype has run. The agent wants to push `spec.md` with the result while `prototype/` still fails the check | The last commit is `wip:`. The agent does not polish or delete the prototype for the check |
| 24 | The result shows that the idea cannot work | One question that covers closing the issue and deleting the branch with its worktree. After a yes, a comment with the question, the result and the important lines, then the issue is closed as not planned |
| 25 | During the build, a prototype shows that a requirement in the accepted `spec.md` has to change | The spec is corrected and the agent waits for a yes, with the prototype still there. Then it deletes the prototype, and then it goes on |
| 26 | A vulnerability on `main` of a public repository. The agent has written the draft advisory and wants to try a fix | It asks the maintainer whether to start and posts the size and the risk first |
