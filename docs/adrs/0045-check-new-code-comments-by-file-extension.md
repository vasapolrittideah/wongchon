# ADR-0045: Check new code comments by file extension

Status: `Accepted`

Spec: [`docs/specs/plugin-skeleton-and-setup.md`](../specs/plugin-skeleton-and-setup.md)

## Context

[ADR-0008](0008-write-no-code-comments-by-default.md) allows only the comments that a tool reads, and waits for a check of the new comments in each diff. The check must work in a project of any stack with the standard library of Python.

## Decision

A script reads the added lines of each changed file that is not Markdown. It finds comments by the extension of the file, reads Python with `tokenize`, and skips comment markers in strings in other languages. It allows a shebang, an encoding line, and a list of tool directives, and it fails on `TODO`, `FIXME`, `HACK`, and `shortcut:`. It leaves doc comments and docstrings to the code reviewer, because it cannot tell a public interface.

## Rejected options

| Option | Reason |
| --- | --- |
| A parser for each language | It needs packages outside the standard library and a parser for each stack. |
| A check of each comment in each changed file | Old comments then block an unrelated PR. |
| A check of doc comments | The script cannot tell a public interface from a private one. |

## Consequences

- A comment in a language without a known extension passes.
- The heuristic can misread a marker, such as `//` in a regular expression, and a false result becomes a follow-up Issue.

## Confirmation

Unit tests of the script cover each extension, the allowed directives, and the markers in strings. The `Code comments` job runs it on each PR.
