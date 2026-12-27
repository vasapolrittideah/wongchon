# Quality bar

How the agent-skills plugin writes a project's quality bar in a file called `CONSTRAINTS.md`, and the problems reported with checking it. See the [glossary](../../../GLOSSARY.md) for what "quality bar" means.

## What the sources say

- agent-skills has a skill called `constraint-driven-development`. It writes the bar to `CONSTRAINTS.md` at the root of the user's project, and agent-skills has no such file itself.
- The file holds rules that always apply, numeric limits with the command that checks each one, measured values that must not get worse, and exceptions with an owner and an end date.
- When a check blocks the work, the way out is a recorded exception, not a weaker rule.
- The plugin does not enforce the bar by itself. Each project connects the checks to its hooks and CI.
- Several reports describe sample checks that missed violations or never failed. A written rule is not enough: test that its check really blocks.
- The skill's sample check finds the file by its exact name in capitals and silently skips any other name.

## Limits of the evidence

- We found no measurement showing that a separate constraints file helps agents.
- The problem reports are the reporters' own results. We did not repeat them.

## Sources

Read on 2026-12-24 by a research subagent.

- [agent-skills: constraint-driven development](https://github.com/addyosmani/agent-skills/blob/main/skills/constraint-driven-development/SKILL.md)
- [agent-skills: floor guard sample](https://github.com/addyosmani/agent-skills/blob/main/skills/constraint-driven-development/references/floor-guard.md)
- agent-skills [issue 599](https://github.com/addyosmani/agent-skills/issues/599) and pull requests [650](https://github.com/addyosmani/agent-skills/pull/650) and [918](https://github.com/addyosmani/agent-skills/pull/918)

## Used by

- The notes for steps 2.3, 4.3, 4.5 and 5.3 in [ROADMAP.md](../../../ROADMAP.md)
