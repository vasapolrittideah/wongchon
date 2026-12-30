# Quality bar

How the agent-skills plugin writes a project's quality bar in a file called `CONSTRAINTS.md`, and the problems reported with checking it. See the [glossary](../../../GLOSSARY.md) for what "quality bar" means.

## What the sources say

- agent-skills has a skill called `constraint-driven-development`. It writes the bar to `CONSTRAINTS.md` at the root of the user's project, and agent-skills has no such file itself.
- The file holds rules that always apply, numeric limits with the command that checks each one, measured values that must not get worse, and exceptions with an owner and an end date.
- When a check blocks the work, the way out is a recorded exception, not a weaker rule.
- The plugin does not enforce the bar by itself. Each project connects the checks to its hooks and CI.
- Several reports describe sample checks that missed violations or never failed. A written rule is not enough: test that its check really blocks.
- The skill's sample check finds the file by its name in capitals, in any folder, and silently skips any other name.

**Parts of the skill that can be reused**

- **A value that must not get worse:** when there is no number to aim for yet, record today's value and the direction. The check compares with the recorded value. The skill lets the value get worse by 0.5%, so that a small change caused by an unrelated file passes, and does not say where the number comes from.
- **A test of each check:** run it on a known violation and on a clean example, and confirm that an error of the tool fails too.
- **Five signs that an agent weakened the bar:** a threshold moved, a test got easier, a checker was silenced, work was left unfinished, or an exception appeared that nobody discussed.
- **Exceptions with an end:** each has a reason, an owner and a date on which it expires. The sample check has no test for a date that has passed. The default is 90 days, which the skill calls long enough to plan the fix and short enough to remember.
- **How easily a check can be fooled:** checks from outside, such as a database of vulnerabilities, are harder to satisfy with code that does not work than the project's own tests. The skill wants at least one check from outside.

## Limits of the evidence

- We found no measurement showing that a separate constraints file helps agents.
- The problem reports are the reporters' own results. We did not repeat them.

## Sources

Read on 2026-12-24 by a research subagent. On 2026-12-28 we read the skill and the sample check again, at commit `702dac3`, and on 2026-12-30 the two default numbers at the same commit.

- [agent-skills: constraint-driven development](https://github.com/addyosmani/agent-skills/blob/main/skills/constraint-driven-development/SKILL.md)
- [agent-skills: floor guard sample](https://github.com/addyosmani/agent-skills/blob/main/skills/constraint-driven-development/references/floor-guard.md)
- agent-skills [issue 599](https://github.com/addyosmani/agent-skills/issues/599) and pull requests [650](https://github.com/addyosmani/agent-skills/pull/650) and [918](https://github.com/addyosmani/agent-skills/pull/918)

## Used by

- [ADR-0003](../../decisions/0003-adapt-parts-of-agent-skills.md)
- The rules for the [quality bar](../../../conventions/quality-bar.md)
- The notes for steps 4.5 and 5.3 in [ROADMAP.md](../../../ROADMAP.md)
