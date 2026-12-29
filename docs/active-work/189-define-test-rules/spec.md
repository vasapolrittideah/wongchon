# Spec: rules for adding and changing tests

Draft for [issue #189](https://github.com/vasapolrittideah/wongchon/issues/189). A person settles the points under To confirm one at a time. The requirements and the design follow when all of them are settled.

## To confirm

1. **Where are the rules written?**
   - **Evidence:** `conventions/` has one file for each topic, and `AGENTS.md` says when to read which. The rules on a failing test for a bug are in `conventions/commits.md`, those on behaviour that no test covers in `conventions/agent-workflow.md`.
   - **If the choice is wrong:** the rules are not read when they are needed, or work without tests pays for reading them.
   - **Proposal:** a new file, `conventions/tests.md`, which an agent reads before it adds, changes or deletes a test. The two existing sections stay where they are, and the files link to each other.

## What a person decided

1. **Who decides that a criterion gets no automated test, and what takes its place?** Decided by @vasapolrittideah on 2026-12-29.
   - **Chosen:** it depends on the reason. The agent decides alone when a test cannot give a clear result at all. A test that is only hard, slow or expensive to write is no such case, so the agent writes it or asks a person first.
   - **Not chosen:** the agent decides in every case, because "cannot be tested" could become an excuse. A person is asked in every case, because work would stop for questions with an obvious answer.
   - **Evidence:** no source that we found says where "cannot be tested" ends and "hard to test" begins. See [agents/tests-from-acceptance-criteria.md](../../research/agents/tests-from-acceptance-criteria.md). The three reasons in requirement 1 are therefore a guess.
2. **What counts as weakening a test?** Decided by @vasapolrittideah on 2026-12-29.
   - **Chosen:** a principle with examples of both sides, as in requirements 5 to 7.
   - **Not chosen:** the principle alone, because an agent could read it in its own favour. A fixed list alone, because it misses forms that nobody thought of and does not carry over to other checks, which issue #190 needs.
   - **Evidence:** in tasks that could be passed only by cheating, more than 79% of the cheating by Claude models was a change to the tests. No published rule that we read names a longer time limit, more retries or changed test data, so these three are our own judgement. See [agents/weakened-and-wrong-tests.md](../../research/agents/weakened-and-wrong-tests.md).
3. **Who decides that an existing test is itself wrong, and what does an agent show first?** Decided by @vasapolrittideah on 2026-12-29.
   - **Chosen:** the agent corrects the test by itself only if a source other than the code and the test says what is right. Without such a source, a person decides.
   - **Not chosen:** the agent decides in every case, because it could "correct" a test that found a real fault. A person is asked in every case, because work would stop even for a clear mistake.
   - **Evidence:** in a study of single assertions, a small model called about 8% of the correct ones wrong when the code was right, and about 35% when it was faulty. See [agents/weakened-and-wrong-tests.md](../../research/agents/weakened-and-wrong-tests.md).
4. **What does the reviewing agent compare, and how is the link between a criterion and its test shown?** Decided by @vasapolrittideah on 2026-12-29.
   - **Chosen:** the reviewer finds the test for each criterion by itself, compares the four points in requirement 13, and says at the end which test it compared with which criterion.
   - **Not chosen:** a table by the author in the pull request, because it adds work to each one, can go out of date after a fix, and the reviewer may trust it. An ID of the criterion in the name of the test, because it stays in the code, and our criteria have no numbers.
   - **Evidence:** in 200 of 299 failures that a test of the agent itself reached, the test expected the same wrong output as the code, because the agent had misread the requirement. We found no measurement of what a table or an ID costs, or of whether it helps a reviewer. See [agents/tests-from-acceptance-criteria.md](../../research/agents/tests-from-acceptance-criteria.md).

## What the agent filled in

1. **How a wrong test is corrected,** in requirements 9 to 11. These steps were shown to @vasapolrittideah together with the third choice. Breaking the behaviour for a moment comes from the procedure of pstack for formal checks. The other option was to ask for the source alone, which does not show that the corrected test still catches anything.

## Requirements

More follow with the other choices.

1. The agent may leave a criterion without an automated test, without asking, only if one of three reasons applies: a person has to judge the result, the result depends on an outside system that a test cannot reach, or it shows only after the merge.
2. If a test would only be hard, slow or expensive to write, the agent writes it, or asks a person before it leaves the test out.
3. The agent tests the part of such a criterion that can be tested, and checks the rest as `conventions/evidence.md` says.
4. The pull request names each such criterion and the reason under Verification.
5. A change weakens a test if, afterwards, the test can miss a fault that it would have caught before, although the wanted behaviour is the same. The size of the change does not matter. The sentence is worded so that issue #190 can use it for other checks.
6. The rules name these examples of weakening: skipping or deleting a test, or a setting that stops it from running; removing a check or comparing more loosely; copying the expected value from the new output; a longer time limit or more retries; changing the test data to avoid the case that fails; a stand-in for the thing that is tested.
7. The rules name these examples that do not weaken a test: a new name or place; tests that are merged with every check kept; another call because an internal interface changed, with the same check of the result; a stricter test in its place; deleting the test of behaviour that is removed on purpose.
8. If the wanted behaviour is the same and an existing test is wrong, the agent may correct the test without asking only if a source other than the code and the test says what the right result is, such as an acceptance criterion, `spec.md` or official documentation. Without such a source, it asks a person first.
9. The correction gets a commit of its own, apart from changes to the code.
10. The agent breaks the behaviour for a moment to see that the corrected test fails, and then undoes this.
11. The pull request names the correction and its source under Tradeoffs.
12. A test that passes and fails on the same code is repaired at its cause. Skipping it, a longer time limit and more retries weaken it, so an agent asks a person first.
13. The reviewing agent checks by reading that each criterion about behaviour has a test or one of the reasons in requirement 1, that the expected result fits the words of the criterion and not only the code, that the test would fail if the behaviour broke, and that no test was weakened or corrected without the pull request saying so.
14. At the end of its review, it says which test it compared with which criterion.
15. The author writes no table of criteria and tests. Whether a reviewer runs code to prove a finding stays open for issue #191.
