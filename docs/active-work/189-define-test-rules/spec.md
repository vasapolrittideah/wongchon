# Spec: rules for adding and changing tests

For [issue #189](https://github.com/vasapolrittideah/wongchon/issues/189). The work size is medium and the risk level is High.

This file and [plan.md](plan.md) were approved together by @vasapolrittideah on 2026-12-29.

## What a person decided

1. **Who decides that a criterion gets no automated test, and what takes its place?** Decided by @vasapolrittideah on 2026-12-29.
   - **Chosen:** it depends on the reason. The agent decides alone when a test cannot give a clear result at all. A test that is only hard, slow or expensive to write is no such case, so the agent writes it or asks a person first.
   - **Not chosen:** the agent decides in every case, because "cannot be tested" could become an excuse. A person is asked in every case, because work would stop for questions with an obvious answer.
   - **Evidence:** no source that we found says where "cannot be tested" ends and "hard to test" begins. See [agents/tests-from-acceptance-criteria.md](../../research/agents/tests-from-acceptance-criteria.md). The three reasons in requirement 5 are therefore a guess.
2. **What counts as weakening a test?** Decided by @vasapolrittideah on 2026-12-29.
   - **Chosen:** a principle with examples of both sides, as in requirements 10 to 12.
   - **Not chosen:** the principle alone, because an agent could read it in its own favour. A fixed list alone, because it misses forms that nobody thought of and does not carry over to other checks, which issue #190 needs.
   - **Evidence:** in tasks that could be passed only by cheating, more than 79% of the cheating by Claude models was a change to the tests. No published rule that we read names a longer time limit, more retries or changed test data, so these three are our own judgement. See [agents/weakened-and-wrong-tests.md](../../research/agents/weakened-and-wrong-tests.md).
3. **Who decides that an existing test is itself wrong, and what does an agent show first?** Decided by @vasapolrittideah on 2026-12-29.
   - **Chosen:** the agent corrects the test by itself only if a source other than the code and the test says what is right. Without such a source, a person decides.
   - **Not chosen:** the agent decides in every case, because it could "correct" a test that found a real fault. A person is asked in every case, because work would stop even for a clear mistake.
   - **Evidence:** in a study of single assertions, a small model called about 8% of the correct ones wrong when the code was right, and about 35% when it was faulty. See [agents/weakened-and-wrong-tests.md](../../research/agents/weakened-and-wrong-tests.md).
4. **What does the reviewing agent compare, and how is the link between a criterion and its test shown?** Decided by @vasapolrittideah on 2026-12-29.
   - **Chosen:** the reviewer finds the test for each criterion by itself, compares the four points in requirement 20, and says at the end which test it compared with which criterion.
   - **Not chosen:** a table by the author in the pull request, because it adds work to each one, can go out of date after a fix, and the reviewer may trust it. An ID of the criterion in the name of the test, because it stays in the code, and our criteria have no numbers.
   - **Evidence:** in 200 of 299 failures that a test of the agent itself reached, the test expected the same wrong output as the code, because the agent had misread the requirement. We found no measurement of what a table or an ID costs, or of whether it helps a reviewer. See [agents/tests-from-acceptance-criteria.md](../../research/agents/tests-from-acceptance-criteria.md).
5. **Where are the rules written?** Decided by @vasapolrittideah on 2026-12-29.
   - **Chosen:** a new file, `conventions/tests.md`, which an agent reads before it adds, changes or deletes a test. The rules on a [failing test for a bug](../../../conventions/commits.md#a-failing-test-for-a-bug) and on [behaviour that no test covers](../../../conventions/agent-workflow.md#behaviour-that-no-test-covers) stay where they are.
   - **Not chosen:** a part of `conventions/evidence.md`, because all work reads that file, also work without tests, and only when the change is finished. One file with all the rules on tests, because many links would change, and the order of commits for a bug would leave the other rules on commits.
6. **Does a criterion that an agent cannot check before the merge stop the merge?** Decided by @vasapolrittideah on 2026-12-29, after the yes above. The trial of the rules had shown that `conventions/issues.md` and `conventions/merging.md` left no way to merge such work.
   - **Chosen:** the box stays open, and the line under Verification says why. The person accepts it by deciding to merge.
   - **Not chosen:** the agent asks about each such criterion before it says that the work is ready, because that adds a question. Leaving it to issue #194, because the rules would contradict each other until then.

## What the agent filled in

1. **How a wrong test is corrected,** in requirements 15 to 17. These steps were shown to @vasapolrittideah together with the third choice. Breaking the behaviour for a moment comes from the procedure of pstack for formal checks. The other option was to ask for the source alone, which does not show that the corrected test still catches anything.
2. **Code that only fits the test** counts like a weakened test, in requirement 13. It has the same effect without a change to the test, and models of OpenAI used it to cheat in ImpossibleBench. The other option was to leave it out, because the code changes and not the test.
3. **What a criterion about behaviour is,** in requirement 2. Without this, an agent could ask for tests of documents. The other option was to leave the word to the agent.
4. **Tradeoffs is the place in the pull request for a changed test,** in requirement 18. The [decision brief](../../../conventions/pull-requests.md#the-decision-brief) takes its choices from there, so the person sees it before the merge. The other option was Verification, which shows results and not choices. A change that only renames or moves a test, or makes it stricter, needs no line.
5. **One line in the list of what an agent asks first** in `AGENTS.md`, in requirement 19. Every session loads it, at a cost of about 30 tokens, which is a guess. The other option was to say it only in `conventions/tests.md`, which an agent may not open before it weakens a test.
6. **A new term, "weaken a test",** in `GLOSSARY.md`, because issue #190 will use it too.

## Requirements

**Tests for the criteria**

1. Every acceptance criterion about the behaviour of a feature has an automated test before the pull request is opened as ready for review. One test can cover several criteria, and one criterion can need several tests.
2. A criterion about behaviour says what the product does, in a way that someone who uses it could notice. Documents, and rules for agents, need no such test.
3. The expected result comes from the criterion, `spec.md` or another source that says what is right, never from the output of the new code. If none of them gives the result, the agent asks.
4. Writing the tests before the code stays advice, for work where the right result is clear and has many cases. The rules choose no test framework and do not say how to design a test.

**A criterion that no automated test can check**

5. The agent may leave a criterion without an automated test, without asking, only if one of three reasons applies: a person has to judge the result, the result depends on an outside system that a test cannot reach, or it shows only after the merge.
6. If a test would only be hard, slow or expensive to write, the agent writes it, or asks a person before it leaves the test out.
7. The agent tests the part of such a criterion that can be tested, and checks the rest as `conventions/evidence.md` says. What only a person can judge stays `NOT TESTED`, so that the decision brief shows it to the person.
8. The line under Verification names the criterion and the reason, or the yes of a person who agreed to leave out a test under requirement 6.
9. The box of a criterion that stays `NOT TESTED` for one of the reasons in requirement 5 stays open, and does not stop the merge.

**Weakening a test**

10. A change weakens a test if, afterwards, the test can miss a fault that it would have caught before, although the wanted behaviour is the same. The size of the change does not matter. The sentence is worded so that issue #190 can use it for other checks.
11. The rules name these examples of weakening: skipping or deleting a test, or a setting that stops it from running; removing a check or comparing more loosely; copying the expected value from the new output; a longer time limit or more retries; changing the test data to avoid the case that fails; a stand-in for the thing that is tested.
12. The rules name these examples that do not weaken a test: a new name or place; tests that are merged with every check kept; another call because an internal interface changed, with the same check of the result; a stricter test in its place; deleting the test, or a check in it, of behaviour that is removed on purpose.
13. Code that only fits the test, such as a fixed result for the values that the test uses, counts like a weakened test.
14. An agent weakens a test only after a yes from a person. An existing test changes without a yes only if the issue or `spec.md` says that the wanted behaviour changes, if the change does not weaken the test, or if the test is corrected under requirement 15.

**A test that is itself wrong**

15. If the wanted behaviour is the same and an existing test is wrong, the agent may correct the test without asking only if a source other than the code and the test says what the right result is, such as an acceptance criterion, `spec.md` or official documentation. An old issue is no source, because a test counts more than an old issue. Without such a source, it asks a person first. A wrong test that has nothing to do with the change belongs to an issue of its own.
16. The correction gets a commit of its own, apart from changes to the code. The agent breaks the behaviour for a moment to see that the corrected test fails, and undoes this before the commit. If a test fails in the commit between the correction and the change to the code, the two are pushed together. If the code is still wrong too, the corrected test already fails, and no break is needed.
17. A test that passes and fails on the same code is repaired at its cause. As long as every check and limit stays, this needs no source, no break of the behaviour, no commit of its own and no line in the pull request. Skipping it, a longer time limit and more retries weaken it, so requirement 14 applies.

**What the pull request says, and who checks**

18. Tradeoffs names each existing test that was weakened or corrected, or that was changed or deleted because the wanted behaviour changed, with the reason: the new behaviour, the source, or who said yes and when. It also names code that only fits a test, if a person said yes to it. One line can cover several tests with the same reason. Tests that are merged with every check kept need no line.
19. `AGENTS.md` names weakening a test, correcting one without a source, and leaving out one that is only hard to write among the things to ask first.
20. `REVIEW.md` has the reviewing agent check by reading that each criterion about behaviour has a test, one of the three reasons or the yes of a person, that the expected result fits the words of the criterion and not only the code, that the test would fail if the behaviour broke, and that no test was changed in one of the ways of requirement 18 without the pull request saying so, with the yes of a person where one is needed.
21. The reviewing agent finds the test for each criterion by itself, and says at the end of its review which test it compared with which criterion. The author writes no table.

**What stays the same, and edge cases**

22. The meaning of the rules on a failing test for a bug, on behaviour that no test covers and in `conventions/evidence.md` does not change. The new file links to them and does not repeat them.
23. The topics of issues #190 to #194 stay open: thresholds and other checks, whether a reviewer runs code, `/code-review`, work with a number as its goal, and the definition of done.

## Design

**`conventions/tests.md`** is new and holds requirements 1 to 18 in four sections: tests for the criteria, with a part on criteria that no automated test can check, weakening a test, a test that is itself wrong, and what the pull request says. It ends with the reasons and the costs, as the other files do.

**These files change,** because they say who reads the new file, repeat its subject or would contradict it:

| File | Change |
|---|---|
| `AGENTS.md` | When to read the new file, and requirement 19 |
| `CONTRIBUTING.md` | A row for the new file |
| `REVIEW.md` | Requirements 20 and 21 |
| `conventions/agent-workflow.md` | Two steps in the table, for the tests of the criteria and for asking first. The ban on making a check weaker links to the definition |
| `conventions/pull-requests.md` and the pull request template | Tradeoffs names the changed tests, and the check before a review covers the tests |
| `conventions/evidence.md`, `conventions/commits.md` | A link to the new file |
| `conventions/handoffs.md` | The row on a wrong test says today that no person is asked, which would contradict requirement 15 |
| `docs/principles.md`, ADR-0001 | A link to the rules |
| `conventions/issues.md`, `conventions/merging.md` | A box that stays open for one of the three reasons does not stop the merge |
| `conventions/work-documents.md` | A row that says where a yes about a test is recorded |
| `GLOSSARY.md` | The new term |
| `ROADMAP.md` | The note on tests for Step 4.3 goes, and the row of the step names the new file. The part of the note on `/code-review` and security reviews stays for issue #192 |
| `docs/research/agents/` | "Used by" in the three files on tests |

**No decision record is needed.** The three decisions behind these rules are in [ADR-0001](../../decisions/0001-adapt-the-two-ai-native-sdlc-articles.md#verify-and-evals). The choices here can be changed later with a new pull request, so they do not meet the [test for a record](../../../AGENTS.md#documents), which asks that a decision is hard to reverse.

## Risks

1. **An agent finds a way around the definition,** such as calling a weakened test a corrected one. The source and the line under Tradeoffs make it visible, and the reviewing agent looks for changes that are not named. Reading alone misses some: in one study, models that watched for cheating found 42% to 65% of it on larger tasks.
2. **The rules stop work too often,** for tests that are hard to write or flaky. The trial project will show it, and a revert of this pull request removes the rules, but not the effect on work that was done under them.
3. **An agent misreads the criterion, and its test repeats the mistake.** The reviewing agent compares the expected result with the words of the criterion, but it can misread them too.
4. **More to read.** The new file is read only for work that touches tests. We expect about 1,500 to 2,000 tokens, which is a guess.
