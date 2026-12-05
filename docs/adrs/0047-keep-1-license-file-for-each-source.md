# ADR-0047: Keep 1 license file for each source

Status: `Accepted`

Spec: [`docs/specs/plugin-skeleton-and-setup.md`](../specs/plugin-skeleton-and-setup.md)

## Context

[ADR-0006](0006-copy-agent-skills-and-depend-on-ponytail.md) keeps a `LICENSE` file next to each copied skill, and the code reviewer keeps its own copy. Of the 15 copies, 13 have the same text of agent-skills.

## Decision

`plugin/licenses/` holds 1 license file for each source, named after the repository of the source, such as `agent-skills.LICENSE`. Each row of a `THIRD_PARTY.md` file links its license file, and no skill or review role keeps its own copy.

## Rejected options

| Option | Reason |
| --- | --- |
| A license file next to each skill and role | The same text repeats 13 times. |

## Consequences

- A new skill from a known source needs no new license file.
- A new source needs a new license file in `plugin/licenses/`.

## Confirmation

The plugin check fails when a row has no license file, when a license file has no row, or when a `LICENSE` file is under `skills/` or `reviewers/`, as [ADR-0048](0048-check-the-records-licenses-and-skill-names-together.md) states.
