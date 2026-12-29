# Spec: the format and location of `intent.md` and `spec.md`

For [issue #162](https://github.com/vasapolrittideah/wongchon/issues/162), which says why the work is done, which choices are open and which criteria it must meet. This spec is not finished: a person settles the choices one topic at a time, and each decision is added below.

## What a person decided

@vasapolrittideah decided these.

| Question | Chosen | Not chosen | Date |
|---|---|---|---|
| Where does each kind of content go? | Each has one place, as in the [table below](#where-each-kind-of-content-goes). The other files link to it | A `spec.md` that can be read alone and repeats the reasons and the criteria. Moving the acceptance criteria from the issue into `spec.md` | 2026-12-29 |
| How fixed are the sections of `spec.md`? | [Two sections that are always there](#the-sections-of-specmd), and others only when a condition applies | Only a list of points to cover, under any headings. A full template with every section in every spec | 2026-12-29 |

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
