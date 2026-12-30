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

## To confirm

1. **Exceptions: how does one end?** An exception lets a real finding stay for a time. With every option, only a person allows one. The entry names the check and the rule, the narrowest place that it covers, the reason, who allowed it and when, and the issue that will remove it. A finding that is not real belongs to the next choice. Something that should stay for good is a change of the bar, not an exception.
   - **Evidence:** in OSV-Scanner and Trivy, the finding returns after the date. `eslint-plugin-unicorn` turned its checks of dates off by default in June 2026, after the objection that a date stops work that did not cause the problem. 50.8% of the comments that silence a checker hid no warning any more. More than 80% of 279 people said that they ignore a failing coverage check at least sometimes. We found no guidance for one person who works alone. See [tooling/exceptions-to-checks.md](../../research/tooling/exceptions-to-checks.md).
   - **Options:** (A) Each exception has a date, and the check fails again after it. A person can move the date with a new yes. (B) Each exception has a date, but after it the check only reports the exception. (C) No date. The exception ends when its issue is done.
   - **If the choice is wrong:** with A, a date can stop other work, even an urgent fix, until a person answers. With B, the report can be ignored, and the exception stays. With C, nothing reminds anyone, so it can stay for ever.
   - **Proposal:** A, with a date that the agent proposes for each exception from the work that removes it, and no default number of days from Wongchon.
2. **Weakening a check:** what counts, and what does an agent do when it believes that the check is wrong?
3. **Testing the check:** when must a check have failed on a known violation?
