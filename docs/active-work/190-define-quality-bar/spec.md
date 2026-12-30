# Spec: the quality bar and exceptions to it

For [issue #190](https://github.com/vasapolrittideah/wongchon/issues/190). The work size is medium and the risk level is High.

This file is not finished. The requirements and the design follow when the choices under "To confirm" are settled.

## What a person decided

1. **What does the quality bar contain, and does Wongchon set a number itself?** Decided by @vasapolrittideah on 2026-12-30.
   - **Chosen:** Wongchon says which kinds of parts belong in the bar and sets no number. Each number comes from the project, with its source, such as an accepted `spec.md`, a published standard or a value measured today. Each part has a command that checks it. What a person has to judge, or what no command checks, is not part of the bar.
   - **Not chosen:** starting numbers from Wongchon, such as 80% coverage of changed lines, because agents would write code for a number that nobody measured. One fixed limit for every project, no known vulnerability of the level high or above in a dependency, because a newly published vulnerability would stop all work in a project although nobody changed the code.
   - **Evidence:** published numbers are mostly opinion, and Google says that no coverage number fits every product. In 31,000 generated test suites, coverage had only a low to moderate correlation with the faults found. In 86,156 changes to test files by agents, 80.2% had weak checks or no explicit ones. See [tooling/quality-limits-and-baselines.md](../../research/tooling/quality-limits-and-baselines.md).
   - **Risk that stays:** a project can have a bar with hardly any numbers.

2. **When does a recorded value that must not get worse change?** Decided by @vasapolrittideah on 2026-12-30.
   - **Chosen:** the project records the value it has today. A pull request that improves the value also records the better one, without a question, and the check fails until it does. A worse value needs a yes from a person.
   - **Not chosen:** the check only reports an improvement, because it could be lost again without anyone noticing. Only a person changes the value in both directions, because a person would be asked for changes that nobody would refuse.
   - **Evidence:** Betterer and ESLint fail in CI until an improvement is recorded, and Notion's own rules lower the count by themselves. In an open issue, Betterer drops the value once the goal is reached, and it can then get worse again. RuboCop warns that making the whole record again makes every new violation legitimate. We found no study that compares these ways. See [tooling/quality-limits-and-baselines.md](../../research/tooling/quality-limits-and-baselines.md).
   - **Shown with the choice:** use a count instead of a percentage where possible, because a percentage can fall when code is only removed. Measure a value that changes by itself several times, and write down the difference that is allowed, taken from those measurements.
   - **Risk that stays:** branches that are open at once can get conflicts in the record. That this is rare with at most three open branches is a guess.

3. **How does an exception end?** An exception lets a real finding stay for a time. Decided by @vasapolrittideah on 2026-12-30.
   - **Chosen:** each exception has a date, and the check fails again after it. A person can move the date with a new yes. The agent proposes a date for each exception from the work that removes it, and Wongchon sets no number of days.
   - **Not chosen:** after the date, the check only reports the exception, because a report can be ignored. No date, so that the exception ends with its issue, because nothing reminds anyone and it can stay for ever.
   - **Evidence:** in OSV-Scanner and Trivy, the finding returns after the date. `eslint-plugin-unicorn` turned its checks of dates off by default in June 2026, after the objection that a date stops work that did not cause the problem. 50.8% of the comments that silence a checker hid no warning any more. More than 80% of 279 people said that they ignore a failing coverage check at least sometimes. We found no guidance for one person who works alone. See [tooling/exceptions-to-checks.md](../../research/tooling/exceptions-to-checks.md).
   - **Shown with the choice:** only a person allows an exception. The entry names the check and the rule, the narrowest place that it covers, the reason, who allowed it and when, and the issue that will remove it. Something that should stay for good is a change of the bar, not an exception.
   - **Risk that stays:** a date can stop other work, even an urgent fix, until a person answers. Some tools know no date, so a project may have to check the date itself.

## To confirm

1. **Weakening a check: when may an agent silence a finding that it believes is wrong?** With every option, "weakening" has the same meaning as in [conventions/tests.md](../../../conventions/tests.md#weakening-a-test): afterwards, the check can miss a problem that it would have caught before, although what the project wants is the same. A lower limit, a rule that is turned off, files that are left out, a job that may fail and a record that is made again always need a yes from a person. So does code that makes the finding go away while the problem stays.
   - **Evidence:** in a study with planted faults, GPT-6.1-terra silenced the linter or changed its settings in 7.4% of the runs, and Claude Opus 5.5 and Claude Sonnet 5.5 in at most 3 runs each. A warning that went away while the fault stayed was more common, with 9.7% for Claude Sonnet 5.5 and 12.2% for Claude Opus 5.5. In people's code, some comments that silence a checker later hid warnings that nobody meant to hide. We found no guidance on whether an agent may decide. See [tooling/exceptions-to-checks.md](../../research/tooling/exceptions-to-checks.md).
   - **Options:** (A) As for a wrong test: the agent silences this one finding by itself only if a source other than the code and the check shows that it is wrong. Otherwise a person decides. (B) A person decides every time. (C) The agent decides every time and writes down the reason.
   - **If the choice is wrong:** with A, the agent can misread a source and hide a real problem. With B, work stops for each false alarm, and a person who is asked often tends to approve without reading. With C, the agent judges its own work, and a real problem can be hidden behind a reason that sounds right.
   - **Proposal:** A. The silenced place is as narrow as the tool allows, the reason and the source stand next to it, and the pull request names it under Tradeoffs. The stricter rule for a [secret](../../../conventions/secrets.md#false-alarms) stays.
2. **Testing the check:** when must a check have failed on a known violation?
