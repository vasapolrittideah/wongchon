# Spec: the format and location of `intent.md` and `spec.md`

For [issue #162](https://github.com/vasapolrittideah/wongchon/issues/162), which says why the work is done, which choices are open and which criteria it must meet. This spec is not finished: a person settles the choices one topic at a time, and each decision is added below.

## What a person decided

@vasapolrittideah decided these.

| Question | Chosen | Not chosen | Date |
|---|---|---|---|
| Where does each kind of content go? | Each has one place, as in the [table below](#where-each-kind-of-content-goes). The other files link to it | A `spec.md` that can be read alone and repeats the reasons and the criteria. Moving the acceptance criteria from the issue into `spec.md` | 2026-12-29 |
| How fixed are the sections of `spec.md`? | [Two sections that are always there](#the-sections-of-specmd), and others only when a condition applies | Only a list of points to cover, under any headings. A full template with every section in every spec | 2026-12-29 |
| How are concerns and decisions recorded? | In [three sections of their own](#concerns-and-decisions) | A marker at the unclear sentence, which the answer replaces. Asking only in chat, with only the result in `spec.md` | 2026-12-29 |
| Where do options that were not chosen, and risks, go? | [Options beside each decision, and a section for risks when a condition applies](#options-that-were-not-chosen-and-risks) | A section for each in every spec. Neither in `spec.md`, only in chat or in the pull request | 2026-12-29 |
| Which sections does `intent.md` have? | [Those of the playbook and Out of scope](#the-sections-of-intentmd), some always and some only with content | The five sections of the playbook as they are. Six lines, as in the skill `interview-me` | 2026-12-29 |
| Which ideas from agent-skills does Wongchon take? | [Three are taken and one is changed](#ideas-from-agent-skills) | – | 2026-12-29 |
| Are there template files? | No, only [a description in the rules](#a-description-without-template-files) | A template file for each document. A sample outline in `conventions/work-documents.md`, after the description | 2026-12-29 |

## Requirements

### Where each kind of content goes

| Content | Medium work | Large work |
|---|---|---|
| The problem and the reason for the work | Issue | `intent.md`. The parent issue sums it up briefly and links to it |
| The people and systems that it affects, and the constraints | Issue | `intent.md` |
| What will not be done | Issue | `intent.md` |
| The acceptance criteria | Issue | Parent issue |
| The behaviour in detail, and the design | `spec.md` | `spec.md` |

An acceptance criterion says what must be true when the work is done, such as "customers can set a new password from a link". A requirement in `spec.md` says exactly how it behaves, such as "a link works once and expires after one hour".

**Why:** content in two places can start to contradict itself when only one is corrected. In a [test with small functions](../../research/documents/what-helps-in-a-spec.md#what-the-sources-say), contradictions did more harm than ambiguous or missing text. No study that we found compares the three options. The cost is that a reader needs the issue beside `spec.md`.

### The sections of `spec.md`

Medium and large work use the same sections, as [ADR-0001](../../decisions/0001-adapt-the-two-ai-native-sdlc-articles.md#sizes-of-work-and-their-documents) already decided. Two are always there:

1. **Requirements:** a numbered list. Someone can check each one. The agent thinks through four kinds:
   - what must always be true
   - what must not happen
   - which existing behaviour must not change
   - edge cases and errors
2. **Design:** how the work will be done, which parts it affects, and which data or interfaces change.

These rules apply to them:

- If one of the four kinds does not apply, one line says so, with the reason. One line can cover several kinds.
- Requirements are plain sentences. No fixed form, such as Given, When, Then, is required.
- The order of the work and the list of tests are not in `spec.md`. They belong in `plan.md`.

**Why:** in a [study with 72 people](../../research/documents/what-helps-in-a-spec.md#what-the-sources-say), a template with general sections cut failures by 8.7%, and a spec that had to spell out the behaviour by 47.2%, although the second result was not significant after correcting for several tests. In a pilot, specs in the form Given, When, Then passed 6.8% fewer tests than plain sentences. The line for a kind that does not apply shows that it was not forgotten. That line is a guess, and no source tests it. The cost of having only two fixed sections is that an agent can leave out another one that the work needs.

### Concerns and decisions

Three sections come before Requirements. Each is there only when it has content:

| Section | Holds |
|---|---|
| **To confirm** | What a person has to decide, with the most important first. Each item has the question, the evidence, what happens if the choice is wrong, and what the agent proposes |
| **What a person decided** | The question, what was chosen, what was not chosen, who decided and when |
| **What the agent filled in** | Details that the agent chose by itself. A person who accepts the spec accepts these too |

These rules apply to them:

- **What goes under To confirm** follows the list under [When to ask](../../../AGENTS.md#when-to-ask) in `AGENTS.md`: an open choice that users will notice, that later work will follow as an example, or that is hard to undo. The agent settles the rest and names it under What the agent filled in.
- **When the person answers,** the agent moves the item to What a person decided, and corrects the requirements that it affects in the same commit. The build starts only when nothing is left under To confirm.
- **When the person accepts the spec** of medium work, one line at the top of the file says who accepted it and when. For large work, the merge shows it.

**Why:** a person sees everything that needs a decision in one place, and a new session sees what is still open and who decided what. Of the 13 earlier specs in this repository, [eight had a section for this, under five names](../../research/documents/intent-and-spec-formats.md#what-we-observed). In a [study with 16 developers](../../research/documents/what-helps-in-a-spec.md#what-the-sources-say), plans that showed assumptions with their evidence made people feel better able to judge them, but the review took 18.0 minutes instead of 8.2. Models that are asked what is ambiguous also flag clear text, so the first rule limits what reaches the person. No study that we found compares a document with chat. The cost is up to three more sections, and text that moves when an answer comes.

### Options that were not chosen, and risks

1. **Options that were not chosen** have no section of their own:
   - If a person decided, they are under What a person decided.
   - If the agent decided, they are under What the agent filled in, with the reason, but only if there was another reasonable option.
2. **Risks** is a section after Design:
   - It is there when the [risk level](../../../conventions/issues.md#risk-level) of the work is High, or when a revert does not put everything back. In other work, it is there when there is something to say.
   - Each item says what could break, and how the risk is reduced or the change undone. The riskiest comes first.
   - A risk that a person has to decide about goes under To confirm.
3. **When `spec.md` is deleted,** a risk that remains after the merge moves to [Risks in the pull request](../../../conventions/pull-requests.md#description), and work that is left becomes an issue. The [table for deleting it](../../../conventions/work-documents.md#deleting-them) gets a row for this.

**Why:** an option is easiest to understand beside the decision that it lost to, and a section of its own would repeat What a person decided. The evidence is weak: we found [no study](../../research/documents/what-helps-in-a-spec.md#what-the-sources-say) that tests whether writing down either one helps. In one comparison, a section on risks appeared only when the format asked for it, but nobody measured whether it was useful. The condition for Risks is therefore a guess, based on the risk levels that we already have. The cost is that no single list shows all the options.

### The sections of `intent.md`

Only large work has this file.

| Section | When | Holds |
|---|---|---|
| **Problem** | Always | What the problem is, and why it is solved now |
| **Outcome** | Always | What will be different when the work is done, without saying how |
| **Who and what it affects** | Always | The people and the systems |
| **Out of scope** | Always | What will not be done, each with the reason |
| **Constraints** | With content | Limits that the design has to respect |
| **Questions for the design** | With content | Questions that `spec.md` has to answer |
| **What a person decided** | With content | The same as in `spec.md` |

These rules apply to it:

- A question whose answer would change what is wanted is put to the person before `intent.md` is merged. `spec.md` answers every question that is left under Questions for the design.
- When `intent.md` is deleted, its content moves by the same [table](../../../conventions/work-documents.md#deleting-them) as that of `spec.md`. The parent issue links to the last version, as the [existing rule](../../../conventions/pull-requests.md#link-to-specmd) says.

**Why:** the playbook is one of the two articles that Wongchon is founded on, but its sample has no place for what will not be done. [Nearly every other format](../../research/documents/intent-and-spec-formats.md#what-the-sources-say) that we looked at has one. We found no study that tests the sections of such a file, and this repository has never had an `intent.md`, so the choice is a guess.

### Ideas from agent-skills

| Idea | Choice | Reason |
|---|---|---|
| Criteria that can be tested | Taken | They are the acceptance criteria in the issue, and someone can check each item under Requirements |
| What must not change | Taken | It is one of the four kinds of requirements |
| A summary of the intent that the person confirms | Changed | `intent.md` is the summary, and the merge confirms it. There is no further approval |
| A list of what will not be done | Taken | It is under Out of scope in the issue or in `intent.md`, and each item has its reason |

### A description without template files

`conventions/work-documents.md` describes the sections, and there are no template files. These rules apply to both documents:

- **The names and the order of the sections are fixed.** In `spec.md` the order is: To confirm, What a person decided, What the agent filled in, Requirements, Design, Risks. In `intent.md` it is the order of the [table above](#the-sections-of-intentmd).
- **A section without content is left out,** without a note such as "None". The exception is the line for a kind of requirement that [does not apply](#the-sections-of-specmd).

**Why:** the sections are written in one place, and the description also works for a comment on an advisory. Fixed names let a person find the same thing in the same place, and a check could read them later. Four of the earlier specs in this repository had [nearly the same sections](../../research/documents/intent-and-spec-formats.md#what-we-observed) without a template. Published formats do both, and we found no study that compares them. The cost is that an agent writes the headings itself each time. Steps 4.5 and 5.3 of the roadmap can still add a template or a skill for adopters.
