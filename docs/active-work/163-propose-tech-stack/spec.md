# Spec: how a new project proposes its tech stack and code structure

@vasapolrittideah accepted this file and `plan.md` on 2026-12-29, with the rules split into two files.

For [issue #163](https://github.com/vasapolrittideah/wongchon/issues/163), which holds the problem, the acceptance criteria and what is out of scope. The evidence is in [documents/tech-stack-and-structure-proposals.md](../../research/documents/tech-stack-and-structure-proposals.md) and [agents/technology-choices-and-later-changes.md](../../research/agents/technology-choices-and-later-changes.md).

## What a person decided

@vasapolrittideah decided all of these on 2026-12-29.

| Question | Chosen | Not chosen |
|---|---|---|
| Where is the proposal, and when is it made? | In the `spec.md` of the first work that writes code. If that work is large, the first sub-issue that writes code sets up the project | An issue of its own before the first feature, because the stack could then be chosen before the need is known, and every project would get one more issue, pull request and review. A new document only for the stack, because it adds a kind of document and overlaps with Step 4.5 of the roadmap |
| What happens if the first work is small? | The first work that writes code is at least medium, so it always has a `spec.md`, which can be short | The proposal in the issue with a yes in chat, because the proposal would then have two places and small work a new point to wait at. Building at once and naming the choices afterwards, because the person would not see them before there is code |
| What must the proposal cover? | A short list and one test for everything else (requirements 6 to 9) | A long fixed list with every library, test tool and folder, because it settles details before there is enough information. Leaving it to the agent, because a large choice could then be made without the person noticing |
| What must the agent know before it proposes a stack? | Four points about the project (requirements 4 and 5). The person raised this | Only the issue of the first work, because it does not describe the project as a whole |
| How is the proposal approved? | The person first chooses each point, then says yes to the whole `spec.md` once (requirements 10 to 13) | Only one yes, with the stack chosen by the agent, because a large choice could pass without being noticed. A separate yes to the stack before `spec.md` is written, because it adds a point to wait at and comes before the requirements are written down |
| What applies to a project that already has code, and to a later change? | Follow the code, and propose only the points that the work adds or changes (requirements 14 to 17) | Only the existing rule for work size, because it does not name a new language, where the program runs or the main folders. A full proposal for every project that starts to use Wongchon, because it repeats what the code already shows |
| Who chooses if the options for a point are equally good, or only one is sensible? | The person, always. The agent only recommends what fits the project (requirements 9 to 11) | The agent chooses and the yes to `spec.md` covers it, because the agent must never choose the stack |
| How long does other work wait if the first work is large? | Until the sub-issue that sets up the project is merged (requirement 3) | Until the whole first work is done, because the project could then do nothing else for that long |
| Which files hold the rules? | Two in `conventions/`: `tech-stack.md`, and `code-structure.md` with only the one point about folders and a link to the first | One file for both, which the agent had proposed because the two share nearly all their rules |

## What the agent filled in

- **The rules are outside `conventions/work-documents.md`,** with short links from the files that lead to them. The other option is a section in `conventions/work-documents.md`, which agents read for all medium and large work, while these rules matter once in a project and at a few later changes. The cost is one more line in `AGENTS.md`, which every session reads.
- **If two pieces of work could both be the first,** only one holds the proposal and the other waits for it (requirement 3). Otherwise two sessions could propose different stacks.
- **`GLOSSARY.md` gets two terms:** tech stack and code structure. Here, the first includes where the program runs and outside services, and the second means only the main folders.
- **No decision record.** The rules are text that a later pull request can change, so they are not hard to reverse, which the test for a record asks for. The reasons go in the Why paragraph of `tech-stack.md`.
- **`ROADMAP.md` gets a note for Step 6.2,** to test the two lists and to count how often an agent misses that its work changes the stack.

## Requirements

**When and where**

1. The first work that writes code in a project proposes the tech stack and the code structure in its `spec.md`. Code means the code of the product. Documents, settings and tools that check the repository do not count.
2. That work is medium or large, never small. If it is large, the first sub-issue that writes code sets up the project.
3. Any other work that writes code in the project is blocked until the first work is merged. If the first work is large, it is blocked only until the sub-issue that sets up the project is merged.

**Before the proposal**

4. The agent knows four things before it proposes a stack:
   - what the project is, which problem it solves and who uses it
   - where and how it is used, such as on a phone, without a connection or by many people at once
   - what will probably follow the first work, as far as it matters for the stack
   - the person's constraints, such as the budget, the languages they know, technologies that they want or do not want, and data that needs special care
5. It asks only for what the issue, the chat or the repository does not answer yet. The answers go in the issue of medium work or in the `intent.md` of large work, and `spec.md` does not repeat them.

**What the proposal covers**

6. It answers six points each time, and says so if the project does not need one:
   1. the language
   2. the main framework
   3. where data is stored
   4. where the program runs, such as in a browser, on a phone or at a hosting service
   5. outside services that are hard to leave, such as for sign-in or payments
   6. the main folders, and what each one is for, which `code-structure.md` says
7. Anything else belongs in it if it is hard to change later, or if later work will follow it.
8. The rest is left to the build, such as small libraries, single files, names of functions, and tools for tests or formatting for which the stack has a usual choice.
9. Each point has the agent's recommendation, the reason why it fits the project, and the other options. If the agent sees no other sensible option, it says why. The agent checks versions at an official source and does not take them from its memory. The rules name no stack or structure as better than another.

**Approval**

10. The person chooses every point. The agent never settles one by itself, even if it sees only one sensible answer or the options are equally good.
11. A point that the person has already named goes under What a person decided, and the agent does not ask about it again. Every other point goes under To confirm.
12. Nothing is built before the yes to `spec.md`. Setting up the project and installing the packages of the stack count as building.
13. The rules do not say whether an agent may build a prototype first. They link to the step of the roadmap that decides it.

**A project that already has code**

14. Work that changes none of the six points needs no proposal. The agent follows what the code does. If the code does the same thing in ways that contradict each other, and the work depends on it, the agent asks.
15. Work that adds or changes one of the six points is at least medium. Its `spec.md` proposes only those points, in the same way and with the same approval.
16. If it replaces something, `spec.md` also says how the move happens and how it can be undone.
17. An update to a newer version of something that the project already uses is not such a change. The ordinary rules for the work size apply to it.

**What must stay the same**

18. The two questions that decide the work size, the handoffs, the list under When to ask and the sections of `spec.md` keep their meaning. The new rules link to them and do not repeat them.

## Design

| File | Change |
|---|---|
| `conventions/tech-stack.md` | New. Requirements 1 to 17 in four sections, and a Why paragraph that says which parts are guesses |
| `conventions/code-structure.md` | New. The sixth point of requirement 6, and a link to `tech-stack.md` for everything else |
| `conventions/issues.md`, Work size | One bullet: the first work that writes code, and work that adds or changes a point of the stack, is at least medium. It links to `tech-stack.md` |
| `conventions/work-documents.md`, `spec.md` | One bullet that links to `tech-stack.md` |
| `conventions/agent-workflow.md`, The steps | A row in Start for what the agent has to know, and one in Design for the proposal. One bullet under Reading before a change: follow the code, and ask if it contradicts itself (requirement 14), also for a new feature in a project that has code, because ordinary work does not open `tech-stack.md` |
| `AGENTS.md` and `CONTRIBUTING.md` | The new files in the lists of files to read |
| `docs/principles.md`, Scope | A link from the row on the tech stack and the structure of the code, which now says that the agent recommends and a person chooses |
| `GLOSSARY.md` | Tech stack, and code structure |
| `ROADMAP.md` | Step 4.1 is Done, the current step is 4.2, the note for Step 6.2, and one for Step 5.4 on the first commit of an empty repository |
| `docs/research/` | The two new files, with Used by pointing to the new rules |

`conventions/handoffs.md` and the list under When to ask need no change. The handoff from Design to Build already asks for a `spec.md` in which the person has settled everything under To confirm, and the list already makes the agent wait after `spec.md`.

## Risks

A revert puts all the text back. A project that has chosen a stack in the meantime keeps it.

1. **An agent does not notice that its work changes one of the six points,** and builds without a proposal. No tool checks this before Phase 5. The rule is linked from the place where the work size is chosen, so that a person sees the size and the reason in the issue. The reviewing agent can still find it, but only after the build.
2. **The person gets many questions at the start** and answers without reading. The list is short, each question comes with a recommendation, and the agent never asks about something that the person has already answered.
3. **The two lists are guesses.** No study that we found says which choices are the hardest to change. The note for Step 6.2 has them tested.
