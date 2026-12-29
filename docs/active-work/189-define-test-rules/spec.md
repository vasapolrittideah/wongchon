# Spec: rules for adding and changing tests

Draft for [issue #189](https://github.com/vasapolrittideah/wongchon/issues/189). A person settles the points under To confirm one at a time. The requirements and the design follow when all of them are settled.

## To confirm

1. **What does an agent show before it changes a test that is itself wrong, and who decides?**
   - **Evidence:** in a study of single assertions, a model called about a third of the correct ones wrong when the code was faulty, and fewer than a tenth when it was right. The most detailed published procedure asks for evidence from outside the code, and for a sign that the corrected check can still fail. It covers formal checks, not tests. See the same research file.
   - **If the choice is wrong:** an agent "corrects" a test that had found a real fault. Or work stops for a question about a clear mistake.
   - **Proposal:** the agent corrects the test by itself only if a source other than the code and the test says what is right, such as the criterion or the official documentation. The correction gets a commit of its own and is named in the pull request. Without such a source, a person decides.
2. **What the reviewing agent compares, and how the link between a criterion and its test is shown.**
3. **Where the rules are written.**

## What a person decided

1. **Who decides that a criterion gets no automated test, and what takes its place?** Decided by @vasapolrittideah on 2026-12-29.
   - **Chosen:** it depends on the reason. The agent decides alone when a test cannot give a clear result at all. A test that is only hard, slow or expensive to write is no such case, so the agent writes it or asks a person first.
   - **Not chosen:** the agent decides in every case, because "cannot be tested" could become an excuse. A person is asked in every case, because work would stop for questions with an obvious answer.
   - **Evidence:** no source that we found says where "cannot be tested" ends and "hard to test" begins. See [agents/tests-from-acceptance-criteria.md](../../research/agents/tests-from-acceptance-criteria.md). The three reasons in requirement 1 are therefore a guess.
2. **What counts as weakening a test?** Decided by @vasapolrittideah on 2026-12-29.
   - **Chosen:** a principle with examples of both sides, as in requirements 5 to 7.
   - **Not chosen:** the principle alone, because an agent could read it in its own favour. A fixed list alone, because it misses forms that nobody thought of and does not carry over to other checks, which issue #190 needs.
   - **Evidence:** in tasks that could be passed only by cheating, more than 79% of the cheating by Claude models was a change to the tests. No published rule that we read names a longer time limit, more retries or changed test data, so these three are our own judgement. See [agents/weakened-and-wrong-tests.md](../../research/agents/weakened-and-wrong-tests.md).

## Requirements

More follow with the other choices.

1. The agent may leave a criterion without an automated test, without asking, only if one of three reasons applies: a person has to judge the result, the result depends on an outside system that a test cannot reach, or it shows only after the merge.
2. If a test would only be hard, slow or expensive to write, the agent writes it, or asks a person before it leaves the test out.
3. The agent tests the part of such a criterion that can be tested, and checks the rest as `conventions/evidence.md` says.
4. The pull request names each such criterion and the reason under Verification.
5. A change weakens a test if, afterwards, the test can miss a fault that it would have caught before, although the wanted behaviour is the same. The size of the change does not matter. The sentence is worded so that issue #190 can use it for other checks.
6. The rules name these examples of weakening: skipping or deleting a test, or a setting that stops it from running; removing a check or comparing more loosely; copying the expected value from the new output; a longer time limit or more retries; changing the test data to avoid the case that fails; a stand-in for the thing that is tested.
7. The rules name these examples that do not weaken a test: a new name or place; tests that are merged with every check kept; another call because an internal interface changed, with the same check of the result; a stricter test in its place; deleting the test of behaviour that is removed on purpose.
