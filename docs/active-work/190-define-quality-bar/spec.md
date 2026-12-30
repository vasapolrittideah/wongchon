# Spec: the quality bar and exceptions to it

For [issue #190](https://github.com/vasapolrittideah/wongchon/issues/190). The work size is medium and the risk level is High.

This file is not finished. The requirements and the design follow when the choices under "To confirm" are settled.

## What a person decided

1. **What does the quality bar contain, and does Wongchon set a number itself?** Decided by @vasapolrittideah on 2026-12-30.
   - **Chosen:** Wongchon says which kinds of parts belong in the bar and sets no number. Each number comes from the project, with its source, such as an accepted `spec.md`, a published standard or a value measured today. Each part has a command that checks it. What a person has to judge, or what no command checks, is not part of the bar.
   - **Not chosen:** starting numbers from Wongchon, such as 80% coverage of changed lines, because agents would write code for a number that nobody measured. One fixed limit for every project, no known vulnerability of the level high or above in a dependency, because a newly published vulnerability would stop all work in a project although nobody changed the code.
   - **Evidence:** published numbers are mostly opinion, and Google says that no coverage number fits every product. In 31,000 generated test suites, coverage had only a low to moderate correlation with the faults found. In 86,156 changes to test files by agents, 80.2% had weak checks or no explicit ones. See [tooling/quality-limits-and-baselines.md](../../research/tooling/quality-limits-and-baselines.md).
   - **Risk that stays:** a project can have a bar with hardly any numbers.

## To confirm

1. **Values that must not get worse: when does the recorded value change?** With every option, the project records the value it has today, and a worse value needs a yes from a person.
   - **Evidence:** in an open issue, Betterer drops the value once the goal is reached, and it can then get worse again. RuboCop warns that making the whole record again makes every new violation legitimate. Betterer and ESLint fail in CI until an improvement is recorded, and Notion's own rules lower the count by themselves. Notion got merge conflicts in its file. See [tooling/quality-limits-and-baselines.md](../../research/tooling/quality-limits-and-baselines.md).
   - **Options:** (A) A pull request that improves the value also records the better one, without a question, and the check fails until it does. (B) The check only reports an improvement, and the agent records it when improving the value was the purpose of the work. (C) Only a person changes the value, in both directions.
   - **If the choice is wrong:** with A, work that improves the value by accident needs one more step, and branches that are open at once can get conflicts in the record. With B, an improvement can be lost again without anyone noticing. With C, a person is asked for changes that nobody would refuse.
   - **Proposal:** A.
2. **Exceptions:** who allows one, what is recorded, and does it end on a date?
3. **Weakening a check:** what counts, and what does an agent do when it believes that the check is wrong?
4. **Testing the check:** when must a check have failed on a known violation?
