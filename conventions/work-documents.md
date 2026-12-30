# Documents for medium and large work

`intent.md`, `spec.md` and `plan.md` exist only while the work is being done. The [work size](issues.md#work-size) says which work gets which of them.

## Where they live

Keep all documents of one piece of work in one folder, `docs/active-work/<issue-number>-<short-description>/`, such as `docs/active-work/42-reset-password-link/`. For large work, use the number of the parent issue. The exception is a vulnerability that is fixed in private: it gets no files, and its spec and plan are [comments on the advisory](vulnerability-reports.md#work-size-risk-and-documents).

| Document | Holds | Place | Deleted |
|---|---|---|---|
| `intent.md` | What is wanted and why | Merged into `main` | In the last sub-issue, also if the work is [cancelled](cancelled-work.md#deleting-the-documents) |
| `spec.md` of large work | Requirements and design | Merged into `main`, because every sub-issue needs it | The same as `intent.md` |
| `spec.md` of medium work | Requirements and design | Only on the work branch | Before the pull request is ready for review |
| `plan.md` | Only what will be done, in which order, and what proves it | Only on the work branch | Before the pull request is ready for review |

`plan.md` never holds a requirement, a design choice or a reason that is not also in `spec.md`, `intent.md` or the issue. It links to them instead, so nothing is lost when it is deleted.

The folder can also hold [`prototype/`](prototypes.md), with code that was built quickly to answer one question about the design. It never reaches `main`, and it is [deleted earlier](prototypes.md#the-steps) than the documents.

## What they contain

**Each kind of content has one place.** The other files link to it and do not repeat it:

| Content | Medium work | Large work |
|---|---|---|
| The problem and the reason for the work | Issue | `intent.md`. The parent issue sums it up briefly and links to it |
| The people and systems that it affects, and the constraints | Issue | `intent.md` |
| What will not be done | Issue | `intent.md` |
| The acceptance criteria | Issue | Parent issue |
| The [target, what must not get worse, the way of measuring and the limit](measured-goals.md#before-the-first-change) of work with a number as its goal | Issue | The sub-issue that does this work |
| The behaviour in detail, and the design | `spec.md` | `spec.md` |

An acceptance criterion says what must be true when the work is done, such as "customers can set a new password from a link". A requirement in `spec.md` says exactly how it behaves, such as "a link works once and expires after one hour".

There are no template files. The sections below have fixed names and a fixed order. In `intent.md` and `spec.md`, leave out a section without content, without a note such as "None". `plan.md` always has both of its sections.

### `intent.md`

| Section | When | Holds |
|---|---|---|
| Problem | Always | What the problem is, and why it is solved now |
| Outcome | Always | What will be different when the work is done, without saying how |
| Who and what it affects | Always | The people and the systems |
| Out of scope | Always | What will not be done, each with the reason |
| Constraints | With content | Limits that the design has to respect |
| Questions for the design | With content | Questions that `spec.md` has to answer |
| What a person decided | With content | The same as in `spec.md` |

Ask the person every question whose answer would change what is wanted before `intent.md` is merged. `spec.md` answers all the questions that are left under Questions for the design.

### `spec.md`

Medium and large work use the same sections:

| Section | When | Holds |
|---|---|---|
| To confirm | With content | What a person has to decide, with the most important first. Each item has the question, the evidence, what happens if the choice is wrong, and what you propose |
| What a person decided | With content | The question, what was chosen, what was not chosen, who decided and when |
| What the agent filled in | With content | Details that you chose by yourself. If there was another reasonable option, name it and the reason. A person who accepts the spec accepts these too |
| What a prototype showed | If the work had a [prototype](prototypes.md) | The [four points](prototypes.md#what-a-prototype-showed): the question, what was tried and what came out, what the result does not prove, and the small parts that will move into the real build |
| Requirements | Always | A numbered list of plain sentences. Someone can check each one |
| Design | Always | How the work will be done, which parts it affects, and which data or interfaces change |
| Risks | If the [risk level](issues.md#risk-level) is High, or a revert does not put everything back. Otherwise with content | What could break, and how the risk is reduced or the change undone, with the riskiest first. Some work also needs a [plan for its rollback](rollbacks.md#a-plan-for-a-rollback) here |

- **For the requirements, think through four kinds:** what must always be true, what must not happen, which existing behaviour must not change, and edge cases and errors. If a kind does not apply, one line says so, with the reason. One line can cover several kinds.
- **The first `spec.md` for code in a project** also proposes the [tech stack and the code structure](tech-stack.md). A later one proposes only the points that its work adds or changes.
- **An open choice goes under To confirm** if [When to ask](../AGENTS.md#when-to-ask) leaves it to a person, which includes a choice about a risk, or if a [prototype](prototypes.md#special-cases) did not settle it. Settle the others yourself.
- **When the person answers,** move the item to What a person decided and correct the requirements that it affects, in the same commit. The build starts only when nothing is left under To confirm.
- **The order of the work and what proves it** belong in `plan.md`.

### `plan.md`

Medium work and a sub-issue of large work use the same format. Above the sections, link to `spec.md` and to the issue.

| Section | Holds |
|---|---|
| Order | A numbered list of steps. Each one says what is done, to which files or parts, and which requirements of `spec.md` it meets, or which of our rules asks for it |
| Proof | What will prove each requirement that the pull request covers |

- **There are no other sections.** Risks and the way to undo the work belong in `spec.md`. So does an interface that has to be fixed before the build, because the plan holds no code.
- **Steps that all work has,** such as the review, need not be listed. They are in [agent-workflow.md](agent-workflow.md#the-steps).

**A proof** is something that someone else can repeat and that gives a clear result. Behaviour of code is proven by a test. Without a test, these count:

- a command with its expected result
- a search for text that must be gone
- a comparison with a named source
- something that must be seen when it is opened

A proof that you have carried out on the finished change is [evidence](evidence.md).

"Read it again" does not count unless the plan says what is compared with what. If something cannot be proven, say so in the plan, with the reason. In two cases, the proof is fixed:

- **A settings file of a tool:** run the real tool on a case that must pass and on one that must be refused, such as a right and a wrong commit subject for a check on commit messages. If the tool can stop a change, [testing a check](quality-bar.md#testing-a-check) asks for more. A setting of the product always needs a test instead, [as code does](evidence.md#what-counts).
- **A rule or instruction that agents follow, when its meaning changes:** besides the other proof, a new agent tries the new text on made-up cases. A plan that is ready already holds the cases and the expected answers. Do not show them to that agent, and tell it not to open the folder of the work or the Git history. If an answer differs or something is unclear, correct the text, and have a new agent try that part again. If the expected answer was wrong, correct it in the plan instead. The result goes under [Verification](pull-requests.md#verification). You do not have to keep the cases after the work.

**A plan is ready** when someone who never saw the conversation could build from the repository, the issue, `spec.md` and `plan.md`. Check every plan yourself against these five points, before the build and before you ask for a yes. Correct what you find. The result is not written down, and no other agent has to read the plan.

1. Every requirement that the pull request covers has a step, and a proof or the reason why it cannot be proven. A requirement that something stays the same needs no step.
2. Every step leads back to a requirement, or is one that our rules ask for.
3. No requirement, design choice or reason is written only in the plan.
4. The files and commands that it names exist, or the plan says that it creates them.
5. No question is open, except under To confirm in a `spec.md` that goes to the person with the plan, and nothing needs the conversation to be understood.

## Writing them

The points where the agent waits for a person are in [AGENTS.md](../AGENTS.md#when-to-ask).

1. **`intent.md`** gets a sub-issue and a pull request of its own. It is accepted when a person decides to merge it.
2. **`spec.md`** comes before the build. Only a [prototype](prototypes.md) can come before the finished file, because it is not a part of the build:
   - **Large work:** it gets a sub-issue and a pull request of its own, after `intent.md` is merged. It is accepted in the same way.
   - **Medium work:** commit it on the work branch, push it, give the person the link in chat and wait for a yes.
3. **`plan.md`** is committed on the work branch before the build, once for medium work and once for each sub-issue that builds a part of large work. Push it, whatever the risk, because until then it is only on one computer. If the [risk level](issues.md#risk-level) is High, wait for a yes. Otherwise, tell the person the plan in chat and go on.

If the work size is medium and the risk level is High, write `plan.md` straight after `spec.md`, push both and ask for one yes to the two together.

Put something new where it belongs at once, such as a requirement in `spec.md`, and not only in `plan.md`.

### Recording a yes

A new session [counts a yes](agent-workflow.md#continuing-unfinished-work) only if it finds it written down. Write one line that says who gave it and when, before the build starts. In a file, commit and push it.

| What the person said yes to | Where the line goes |
|---|---|
| `intent.md`, and the `spec.md` of large work | Nowhere. The merge shows it |
| The `spec.md` of medium work | The top of `spec.md`. If the risk level is High, the same line names `plan.md` too |
| The `plan.md` of a sub-issue of large work | The top of `plan.md` |
| A prototype beyond the [limits](prototypes.md#the-limits) | `spec.md`, under the question of that prototype, before its code is written |
| The approach for small work | The issue, on the line after the [risk](issues.md#risk-level). The line also sums up the approach: `Plan: add the new role to the check in one place and test every role. Approved by @account-name on 2026-12-29.` |
| A [target](measured-goals.md#before-the-first-change) that the agent proposed for work with a number as its goal, or [a result that is less than finished work](measured-goals.md#when-to-stop) | The issue, on the line after the risk |
| An [acceptance criterion](issues.md#ticking-the-acceptance-criteria) that is changed or dropped, or that stays open because nobody can check it or because the person said to go on without the check | The issue that holds the criterion, on the line after the risk, with the reason: `The criterion on the bank's test system stays unproven, because the system was shut down. Approved by @account-name on 2026-12-29.` |
| The rest of the work, because the risk became High during the build | The top of `plan.md`, or the issue if there is no file. This covers the Risks added to `spec.md` too |
| [Weakening a test](tests.md#weakening-a-test), correcting one without a source, or leaving out one that is only hard to write | `spec.md`, or the line after the [risk](issues.md#risk-level) in the issue if there is no such file, before you change or leave out the test. The pull request then [names it too](tests.md#what-the-pull-request-says) |
| [Weakening a check](quality-bar.md#weakening-a-check), silencing a finding without a source, or a new part or number of the quality bar | The same place as for a test, before the change. In a pull request by a bot, a comment on it. The pull request then [names it too](quality-bar.md#what-the-pull-request-says) |
| An [exception](quality-bar.md#exceptions) to a check, or a new date for one | The entry of the exception. If someone writes it later, such as in another session, the issue for that work first |
| [Cancelling work](cancelled-work.md#after-the-yes) | A comment on the parent issue, or on the issue if it has no parent. For [one dropped part](cancelled-work.md#one-dropped-part), on its sub-issue |
| A [difference](#departing-from-them) from a merged `spec.md`, found in a sub-issue | The top of the `plan.md` of that sub-issue |

After a new yes to the same thing, replace the line. When a pull request deletes `plan.md`, move each line with a yes that only that file holds to the description of the pull request, [under the link to `spec.md`](pull-requests.md#link-to-specmd). A later yes to the plan goes there too. For a vulnerability that is fixed in private, the line goes in a [comment on the advisory](vulnerability-reports.md#work-size-risk-and-documents), and a new yes gets a new comment.

### Departing from them

When the work departs from `spec.md` or `plan.md`, correct the file in the same commit. Wait for a new yes first only if a person accepted the file and the difference changes at least one of these:

- a requirement
- something that users notice
- a choice that a person settled, as opposed to a detail that the agent filled in
- how a risk is controlled, such as the order of a migration or the way to undo it

Otherwise go on, and name the difference under [Tradeoffs](pull-requests.md#description) in the pull request.

## Deleting them

When the work is finished, delete the whole folder, in the pull request that finishes it. A sub-issue of large work that is not the last one deletes only its `plan.md`. If large work is cancelled halfway, a [sub-issue only for that](cancelled-work.md#deleting-the-documents) deletes the folder.

Before you delete `spec.md` or `intent.md`, go through it point by point and move what still matters:

| What the file holds | Where it goes |
|---|---|
| Behaviour that must stay true | A test |
| A number for quality that must be kept | The [quality bar](quality-bar.md#what-it-contains), with a command that checks it. That section says when the number still needs a yes |
| The reason for an important choice | A decision record, if it meets the [test](../AGENTS.md#documents) |
| The reason for a small choice, or something left out on purpose | A comment in the code, and a test if possible |
| What a prototype showed | The place for the reason for a choice, important or small. What it does not prove goes to [Risks](pull-requests.md#description) in the pull request, if it still matters |
| The structure of the system | `ARCHITECTURE.md`. Create it if it does not exist yet |
| A word with a special meaning | [GLOSSARY.md](../GLOSSARY.md) |
| A constraint that still applies | The place for a number for quality, if it can be measured. Otherwise the place for the reason for a choice |
| A choice that the agent filled in and that a person may want to change | [Tradeoffs](pull-requests.md#description) in the pull request |
| A risk that remains after the merge | [Risks](pull-requests.md#description) in the pull request |
| The problem, the outcome, and the people and systems that it affects | The short summary in the parent issue, which [links to the last version](pull-requests.md#link-to-specmd) of `intent.md` |
| Work that is not done | A new issue. None for work that a person [cancelled](cancelled-work.md) |

In large work, most of this moves in the pull request that builds each part. The last one checks that nothing is left.

Then say in one bullet under [Verification](pull-requests.md#verification) where each point went, and [link to the last version](pull-requests.md#link-to-specmd) of the deleted `spec.md`.

**Why:** after the work, tests say what a feature must do. A spec that stays on `main` goes out of date, and agents tend to follow it anyway. One folder for each piece of work keeps two large ones apart and can be deleted in one go. A folder that is still there after its work has ended shows that someone forgot to delete it. Its name starts with `active` to say that the work is not finished, and has no dot in front, because `ls`, patterns such as `docs/*` and ripgrep would then skip it. The cost is that no single document describes a whole feature.

Each kind of content has one place because two copies can start to contradict each other, and contradictions did the most harm in a test with small functions. Three of the four kinds of requirements come from a study in which a spec that spelled out the behaviour cut failures by 47.2%, and a template with general sections by 8.7%. The first result was not significant after correcting for several tests. The fourth, existing behaviour that must not change, is an [idea from agent-skills](../docs/decisions/0003-adapt-parts-of-agent-skills.md#ideas-for-the-intent-and-the-spec). What a person has to decide has a section of its own, apart from what the agent filled in, so that the person finds it at once. Eight of 13 earlier specs in this repository had one section for such points, under five different names, and most of these held choices that the agent had already made. The rules describe the sections and there is no template, because the sections are then written in one place, and the description also works for a comment on an advisory. The cost is that an agent writes the headings itself each time. These are guesses that no study we found tests: the sections of `intent.md`, the fourth kind of requirement, the line for a kind that does not apply, the condition for Risks, and a description instead of a template. A person also has to read the issue beside the spec, and a spec can take longer to read. See [documents/intent-and-spec-formats.md](../docs/research/documents/intent-and-spec-formats.md) and [documents/what-helps-in-a-spec.md](../docs/research/documents/what-helps-in-a-spec.md).

`plan.md` has two sections because the 15 earlier plans in this repository nearly all had these two parts, under several names. Risks stay in `spec.md`, so that they are in one place. The plan is ready when someone without the conversation could build from it, as Anthropic's playbook asks, but together with the issue and `spec.md`, because the plan does not repeat them. The author checks it, and not a new agent, because the evidence that a new agent finds more is weak, and a new agent reviews the finished change anyway. The cost is that a gap which the author does not see is found only in the build or the review. A new agent tries a changed rule because the context of the author hides gaps in the text. [Our first tries](../docs/research/documents/what-helps-in-a-plan.md#what-we-observed) found gaps in these rules and took about 71,000 to 105,000 tokens each. One try does not show whether a rule makes other work worse. That would take a kept set of evals, which [ADR-0001](../docs/decisions/0001-adapt-the-two-ai-native-sdlc-articles.md#verify-and-evals) leaves to Phase 8 of the roadmap. The yes is written at the top of the file because Git then shows which version it belongs to. These are guesses that no study we found tests: the two sections, the five points, and who checks. See [documents/plan-formats.md](../docs/research/documents/plan-formats.md) and [documents/what-helps-in-a-plan.md](../docs/research/documents/what-helps-in-a-plan.md).

Where the documents live and when they are deleted is explained in [ADR-0001](../docs/decisions/0001-adapt-the-two-ai-native-sdlc-articles.md#where-each-document-lives).
