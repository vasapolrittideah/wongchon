# Spec: the format and location of `intent.md` and `spec.md`

For [issue #162](https://github.com/vasapolrittideah/wongchon/issues/162), which says why the work is done, what is out of scope and which criteria it must meet. This spec uses the format that it describes.

@vasapolrittideah accepted this spec and [plan.md](plan.md) on 2026-12-29.

## What a person decided

@vasapolrittideah decided all of these on 2026-12-29.

| Question | Chosen | Not chosen |
|---|---|---|
| Where does each kind of content go? | Each has [one place](#where-each-kind-of-content-goes), and the other files link to it | A `spec.md` that can be read alone and repeats the reasons and the criteria. Moving the acceptance criteria from the issue into `spec.md` |
| How fixed are the sections of `spec.md`? | [Two sections that are always there](#the-sections-of-specmd), and others only when a condition applies | Only a list of points to cover, under any headings. A full template with every section in every spec |
| How are concerns and decisions recorded? | In [three sections of their own](#concerns-and-decisions) | A marker at the unclear sentence, which the answer replaces. Asking only in chat, with only the result in `spec.md` |
| Where do options that were not chosen, and risks, go? | [Options beside each decision, and a section for risks when a condition applies](#options-that-were-not-chosen-and-risks) | A section for each in every spec. Neither in `spec.md`, only in chat or in the pull request |
| Which sections does `intent.md` have? | [Those of the playbook and Out of scope](#the-sections-of-intentmd), some always and some only with content | The five sections of the playbook as they are. Six lines, as in the skill `interview-me` |
| Which ideas from agent-skills does Wongchon take? | [Three are taken and one is changed](#ideas-from-agent-skills) | – |
| Are there template files? | No, only [a description in the rules](#a-description-without-template-files) | A template file for each document. A sample outline in `conventions/work-documents.md`, after the description |
| Where do the files live? | In [`docs/active-work/`](#location), with one folder for each piece of work | Keeping the name `docs/changes/`. `docs/.active-work/`, `docs/work/`, `docs/in-progress/`, `docs/specs/`, `docs/wip/` or `docs/tasks/`. A folder at the root, such as `intent/` in the playbook. No files, only issues or comments |
| How are other temporary documents named? | [With `active` too](#location), like `docs/active-work/` | – |

## What the agent filled in

- **Comments on an advisory** keep their rule that an old comment is not edited. An answer, a corrected requirement and a yes to the spec therefore go in a new comment.
- **The table for deleting the documents** gets rows for what the new sections hold, as in requirement 21.
- **The issue templates** ask in a comment for the affected people and systems, for constraints, and for the reason of each item out of scope. They get no new section.
- **ADR-0001 and ADR-0003** stay. Only the rows that left this open, or that name the old folder, change.
- **There is no new decision record.** The choices involved real trade-offs, but each is easy to reverse by changing text, so they do not meet the [test](../../../AGENTS.md#documents). The reasons go in `conventions/work-documents.md`.
- **`ROADMAP.md` gets a note for Step 5.3:** a plugin at the root of this repository would probably bring `docs/` with it to everyone who installs it, and one in a subfolder would not. According to [Claude Code's documentation](https://code.claude.com/docs/en/plugins/loading), files outside the folder of a plugin are not copied.
- **The documents of this issue stay in `docs/changes/`.** The rule for the new folder is not on `main` yet, and they are deleted in the same pull request.

## Requirements

### Where each kind of content goes

1. Each kind of content has one place. The other files link to it and do not repeat it:

   | Content | Medium work | Large work |
   |---|---|---|
   | The problem and the reason for the work | Issue | `intent.md`. The parent issue sums it up briefly and links to it |
   | The people and systems that it affects, and the constraints | Issue | `intent.md` |
   | What will not be done | Issue | `intent.md` |
   | The acceptance criteria | Issue | Parent issue |
   | The behaviour in detail, and the design | `spec.md` | `spec.md` |

2. The rules tell a criterion from a requirement. A criterion says what must be true when the work is done, such as "customers can set a new password from a link". A requirement says exactly how it behaves, such as "a link works once and expires after one hour".

### The sections of `spec.md`

3. Medium and large work use the same sections, as [ADR-0001](../../decisions/0001-adapt-the-two-ai-native-sdlc-articles.md#sizes-of-work-and-their-documents) already decided. Requirements and Design are always there.
4. **Requirements** is a numbered list, and someone can check each item. The agent thinks through four kinds: what must always be true, what must not happen, which existing behaviour must not change, and edge cases and errors.
5. If one of the four kinds does not apply, one line says so, with the reason. One line can cover several kinds.
6. Requirements are plain sentences. No fixed form, such as Given, When, Then, is required.
7. **Design** says how the work will be done, which parts it affects, and which data or interfaces change.
8. The order of the work and the list of tests are not in `spec.md`. They belong in `plan.md`.

### Concerns and decisions

9. Three sections come before Requirements, each only when it has content:

   | Section | Holds |
   |---|---|
   | **To confirm** | What a person has to decide, with the most important first. Each item has the question, the evidence, what happens if the choice is wrong, and what the agent proposes |
   | **What a person decided** | The question, what was chosen, what was not chosen, who decided and when |
   | **What the agent filled in** | Details that the agent chose by itself. A person who accepts the spec accepts these too |

10. What goes under To confirm follows the list under [When to ask](../../../AGENTS.md#when-to-ask) in `AGENTS.md`: an open choice that users will notice, that later work will follow as an example, or that is hard to undo. The agent settles the rest.
11. When the person answers, the agent moves the item to What a person decided and corrects the requirements that it affects, in the same commit. The build starts only when nothing is left under To confirm.
12. When the person accepts the spec of medium work, one line at the top of the file says who accepted it and when. For large work, the merge shows it.

### Options that were not chosen, and risks

13. Options that were not chosen have no section of their own. If a person decided, they are under What a person decided. If the agent decided, they are under What the agent filled in, with the reason, but only if there was another reasonable option.
14. **Risks** is a section after Design. It is there when the [risk level](../../../conventions/issues.md#risk-level) of the work is High, or when a revert does not put everything back. In other work, it is there when there is something to say.
15. Each risk says what could break, and how the risk is reduced or the change undone. The riskiest comes first. A risk that a person has to decide about goes under To confirm.

### The sections of `intent.md`

16. Only large work has this file. Its sections are:

    | Section | When | Holds |
    |---|---|---|
    | **Problem** | Always | What the problem is, and why it is solved now |
    | **Outcome** | Always | What will be different when the work is done, without saying how |
    | **Who and what it affects** | Always | The people and the systems |
    | **Out of scope** | Always | What will not be done, each with the reason |
    | **Constraints** | With content | Limits that the design has to respect |
    | **Questions for the design** | With content | Questions that `spec.md` has to answer |
    | **What a person decided** | With content | The same as in `spec.md` |

17. A question whose answer would change what is wanted is put to the person before `intent.md` is merged. `spec.md` answers every question that is left under Questions for the design.

### A description without template files

18. `conventions/work-documents.md` describes the sections, and there are no template files.
19. The names and the order of the sections are fixed. In `spec.md` the order is: To confirm, What a person decided, What the agent filled in, Requirements, Design, Risks. In `intent.md` it is the order of the table in requirement 16.
20. A section without content is left out, without a note such as "None". The line in requirement 5 is the exception.

### Deleting the documents

21. `intent.md` and `spec.md` use the same table. Everything that they can hold has a place in it:
    - A risk that remains after the merge goes to [Risks in the pull request](../../../conventions/pull-requests.md#description), and work that is left becomes an issue.
    - A choice that the agent filled in, and that a person may want to change, goes to Tradeoffs in the pull request.
    - The problem, the outcome and the affected people and systems stay in the short summary in the parent issue, which links to the last version of `intent.md`.
    - A constraint that still applies goes where a number for quality or the reason for an important choice goes.

### Location

22. The documents of one piece of work are in one folder, `docs/active-work/<issue-number>-<short-description>/`. For large work, the number is that of the parent issue.
23. No rule names `docs/changes/` any more. A link to an old file by its commit ID keeps the old path, because it would break otherwise.
24. If another kind of temporary document is added to `docs/` later, the name of its folder starts with `active-`, or the name of the file if it has no folder. Temporary means that it is deleted when the work that it belongs to is done. Files inside such a folder, such as `spec.md`, keep their names.

### Ideas from agent-skills

25. The four ideas are handled like this:

    | Idea | Choice | Reason |
    |---|---|---|
    | Criteria that can be tested | Taken | They are the acceptance criteria in the issue, and someone can check each item under Requirements |
    | What must not change | Taken | It is one of the four kinds of requirements |
    | A summary of the intent that the person confirms | Changed | `intent.md` is the summary, and the merge confirms it. There is no further approval |
    | A list of what will not be done | Taken | It is under Out of scope in the issue or in `intent.md`, and each item has its reason |

### What must not change

26. These rules keep their meaning: which size of work gets which document, who accepts each document and when, which document is merged into `main`, when it is deleted, and when a departure from it needs a new yes.
27. `plan.md` still has no fixed format until Step 4.2 of the roadmap.
28. Nothing about how a new project proposes its tech stack changes. That is [issue #163](https://github.com/vasapolrittideah/wongchon/issues/163).

## Design

`conventions/work-documents.md` gets a new section, What they contain, between Where they live and Writing them. It holds requirements 1 to 20. The other files link to it:

| File | Change |
|---|---|
| `conventions/work-documents.md` | The new section, the new folder, the rows for deleting, and the reasons. The paragraph on what to do until Step 4.1 covers only `plan.md` |
| `conventions/vulnerability-reports.md` | The new folder, and how answers and a yes are recorded in comments |
| `conventions/pull-requests.md` | The new folder in the two examples |
| `conventions/handoffs.md` | The proof for Design → Build names To confirm |
| `conventions/issues.md` | What an issue holds when the work has a `spec.md` or an `intent.md`, by a link, and the reason for each item out of scope |
| `.github/ISSUE_TEMPLATE/` | The comments under Context and Out of scope in both templates |
| `AGENTS.md` | The new folder, and the rule for naming temporary documents, under Documents |
| `GLOSSARY.md` | The entries for Intent and Spec link to the sections |
| `docs/decisions/` | In ADR-0001, the rows that leave the format, and the place for risks and options, to later steps. In ADR-0003, the folder |
| `docs/research/documents/` | The two new files, with Used by pointing to the rules |
| `ROADMAP.md` | The three notes for Step 4.1 that this settles go away. The note for Step 4.2 keeps only the format of `plan.md`, when a plan is ready, and auto mode. The note for Step 5.2 names the new folder, and Step 5.3 gets the note on where the plugin is. Step 4.1 is In progress, because issue #163 is open |

### Why

- **One place for each kind of content:** content in two places can start to contradict itself. In a [test with small functions](../../research/documents/what-helps-in-a-spec.md#what-the-sources-say), contradictions did more harm than ambiguous or missing text.
- **Behaviour spelled out:** in a study with 72 people, a template with general sections cut failures by 8.7%, and a spec that had to spell out the behaviour by 47.2%, although the second result was not significant after correcting for several tests. In a pilot, specs in the form Given, When, Then passed 6.8% fewer tests than plain sentences.
- **Concerns in one place:** eight of the 13 earlier specs in this repository [had a section for this, under five names](../../research/documents/intent-and-spec-formats.md#what-we-observed). In a study with 16 developers, plans that showed assumptions with their evidence made people feel better able to judge them. Models that are asked what is ambiguous also flag clear text, so requirement 10 limits what reaches the person.
- **Out of scope in `intent.md`:** the sample of the playbook has no place for it, but nearly every other format has one.
- **`docs/active-work/`:** `changes` can be read as a record of what has already changed. `active work` says that the work is not finished, and fits the name `work-documents.md` and the term work size. It also comes first in `docs/` when the names are sorted. With a dot in front, `ls`, patterns such as `docs/*` and ripgrep left the folder out when we tried them on 2026-12-29, so an agent could overlook it. Using the same word for every temporary document shows from the name alone that it has to be deleted.
- **Guesses:** no study that we found tests the line for a kind that does not apply, the condition for Risks, the sections of `intent.md`, a description against a template, or the name of the folder.

## Risks

- **Agents may fill sections to complete the format.** Sections without content are left out, and only two are always there. The trial can show whether specs get longer. The earlier ones had a median of 1,436 words.
- **A person may need longer to read a spec.** In the study with 16 developers, the review took 18.0 minutes instead of 8.2. Items that need a decision come first, so the person can start there.
- **An agent may put too little under To confirm** and settle a choice that belonged to the person. What the agent filled in lists every such choice, and the person reads it before accepting the spec.
- **An old mention of `docs/changes/` may stay** and send an agent to the wrong folder. A search of the whole repository at the end finds it.
- **A revert puts everything back,** because the pull request changes only text.
