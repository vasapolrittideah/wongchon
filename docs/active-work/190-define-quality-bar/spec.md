# Spec: the quality bar and exceptions to it

For [issue #190](https://github.com/vasapolrittideah/wongchon/issues/190). The work size is medium and the risk level is High.

This file is not finished. The requirements and the design follow when the choices below are settled.

## To confirm

1. **What does the quality bar contain, and does Wongchon set a number itself?**
   - **Evidence:** published numbers are mostly opinion, and Google says that no coverage number fits every product. In 31,000 generated test suites, coverage had only a low to moderate correlation with the faults found. In 86,156 changes to test files by agents, 80.2% had weak checks or no explicit ones, so an agent can reach a coverage number without testing much. See [tooling/quality-limits-and-baselines.md](../../research/tooling/quality-limits-and-baselines.md).
   - **Options:** (A) Wongchon says which kinds of parts belong in the bar and sets no number. Each number comes from the project, with its source. (B) Wongchon sets starting numbers, such as 80% coverage of changed lines. (C) As A, but with one fixed limit for every project: no known vulnerability of the level high or above in a dependency.
   - **If the choice is wrong:** with A, a project can have a bar with hardly any numbers. With B, agents write code for a number that nobody measured. With C, a newly published vulnerability stops all work in a project, although nobody changed the code.
   - **Proposal:** A.
2. **Values that must not get worse:** when is today's value recorded, and when does it change?
3. **Exceptions:** who allows one, what is recorded, and does it end on a date?
4. **Weakening a check:** what counts, and what does an agent do when it believes that the check is wrong?
5. **Testing the check:** when must a check have failed on a known violation?
