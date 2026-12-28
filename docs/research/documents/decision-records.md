# Decision records

A decision record is a short document that says what was chosen and why. It is also called an ADR, for architecture decision record.

## What the sources say

**Format**

| Source | Parts of a record | Length |
|---|---|---|
| Michael Nygard, 2011 | Title, context, decision, status, consequences | One or two pages |
| Martin Fowler, 2026 | The decision and its reason first, then the serious alternatives with their advantages and disadvantages, and a status | Usually one page |
| MADR 4.0.0, short template | Context and problem, options considered, decision, and consequences if needed | Not stated |
| Matt Pocock's skill | Whatever explains the decision | Can be one to three sentences |

- MADR names files `NNNN-title-with-dashes.md` in `docs/decisions/`. Its status field is optional, and the short template leaves it out.

**When to write one**

- Pocock's skill asks for one only when the decision is hard to reverse, would surprise someone who does not know the background, and involved a real trade-off. All three must be true.

**When a decision changes**

- Nygard and Fowler keep the old record, mark it as superseded and link it to the new one. Fowler says never to change an accepted record.
- Pocock's skill writes a new record and deletes the old one, because Git keeps it.

## Limits of the evidence

- All of this is advice from experience. We found no comparison of formats.

## Sources

Read on 2026-12-26 by a research subagent.

- [Documenting architecture decisions](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions), by Michael Nygard
- [Architecture Decision Record](https://martinfowler.com/bliki/ArchitectureDecisionRecord.html), by Martin Fowler
- [MADR](https://adr.github.io/madr/) and [its templates](https://github.com/adr/madr/tree/4.0.0/template)
- Matt Pocock's skills: [domain modeling](https://github.com/mattpocock/skills/blob/main/skills/engineering/domain-modeling/SKILL.md), read in part, and [the format of a record](https://github.com/mattpocock/skills/blob/main/skills/engineering/domain-modeling/ADR-FORMAT.md)

## Used by

- The test for when to write a record, the format of the records in [docs/decisions/](../../decisions/), and the rule for a record that is replaced, all set in [AGENTS.md](../../../AGENTS.md#documents)
