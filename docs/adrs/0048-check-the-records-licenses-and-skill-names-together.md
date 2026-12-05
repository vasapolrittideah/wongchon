# ADR-0048: Check the records, licenses, and skill names together

Status: `Accepted`

Spec: [`docs/specs/plugin-skeleton-and-setup.md`](../specs/plugin-skeleton-and-setup.md)

## Context

[ADR-0040](0040-list-ponytail-in-the-marketplace-of-wongchon.md) records each copied skill in a `THIRD_PARTY.md` file, and [ADR-0047](0047-keep-1-license-file-for-each-source.md) keeps 1 license file for each source. [ADR-0018](0018-name-each-skill-after-its-stage.md) names each stage skill after its stage, and no check keeps these rules true. Each skill of this project that is not third-party is named after a stage, `plan`, or `setup`.

## Decision

A rule of the plugin check covers the records, the license files, and the skill names. The check fails in these cases:

- A skill folder has no row in `THIRD_PARTY.md`, and its name is not the name of a stage, `plan`, or `setup`.
- A row has no license file in `plugin/licenses/`.
- A license file has no row.
- A `LICENSE` file is under `skills/` or `reviewers/`.

## Rejected options

| Option | Reason |
| --- | --- |
| A check for the records and another check for the names of stage skills | Each skill that is not third-party must be named after a stage, `plan`, or `setup`, so 1 rule covers both. |

## Consequences

- A new skill of this project that is not named after a stage, `plan`, or `setup` needs a change of this decision.

## Confirmation

Unit tests of the plugin check cover each case, and the `Plugin` job runs the check on each PR.
