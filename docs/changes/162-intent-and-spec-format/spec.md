# Spec: the format and location of `intent.md` and `spec.md`

For [issue #162](https://github.com/vasapolrittideah/wongchon/issues/162), which says why the work is done, which choices are open and which criteria it must meet. This spec is not finished: a person settles the choices one topic at a time, and each decision is added below.

## What a person decided

@vasapolrittideah decided these.

| Question | Chosen | Not chosen | Date |
|---|---|---|---|
| Where does each kind of content go? | Each has one place, as in the [table below](#where-each-kind-of-content-goes). The other files link to it | A `spec.md` that can be read alone and repeats the reasons and the criteria. Moving the acceptance criteria from the issue into `spec.md` | 2026-12-29 |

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
