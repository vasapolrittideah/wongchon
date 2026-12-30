# Tests

This file says which tests a feature needs, when an existing test may change, and what to do when a test is wrong. It chooses no test framework and does not say how to design a test.

Two cases have their rules elsewhere: a bug gets [a failing test first](commits.md#a-failing-test-for-a-bug), and behaviour that must stay the same gets [a test before the change](agent-workflow.md#behaviour-that-no-test-covers) if none covers it. Which changes need a test as evidence is in [evidence.md](evidence.md#what-counts).

## Tests for the criteria

**Every acceptance criterion about the behaviour of a feature has an automated test before you open the pull request as ready for review.** Such a criterion says what the product does, in a way that someone who uses it could notice. Documents, and rules for agents, need no such test.

- One test can cover several criteria, and one criterion can need several tests.
- **Take the expected result from the criterion,** from `spec.md`, or from another source that says what is right, such as official documentation. Never take it from the output of the new code. If none of them gives the result, ask.
- **The target of work with a number as its goal** needs no test, and neither does a number that must not get worse in that work. The [last measurement](measured-goals.md#the-finished-work) takes its place.
- Writing the tests before the code is only advice, for work where the right result is clear and has many cases. See [agents/tests-and-regressions.md](../docs/research/agents/tests-and-regressions.md).

### When no automated test can check it

You may leave a criterion without an automated test, without asking, only for one of these reasons:

- **A person has to judge the result,** such as whether a page is easy to understand.
- **The result depends on an outside system** that a test cannot reach, such as delivery to a real mailbox.
- **It shows only after the merge,** such as the speed with real users.

Then:

1. Test the part that a test can check, such as that the email is handed over for delivery.
2. Check the rest as [evidence.md](evidence.md) says. What only a person can judge stays `NOT TESTED`. Say what the person has to look at, because the [decision brief](pull-requests.md#the-decision-brief) shows them that line before the merge. The box of the criterion [stays open](issues.md#ticking-the-acceptance-criteria).
3. Name the criterion and the reason in its line under [Verification](pull-requests.md#verification).

If a test would only be hard, slow or expensive to write, write it, or ask a person before you leave it out. After a yes, the line under Verification names the criterion, who said yes and when.

## Weakening a test

**A change weakens a test if, afterwards, the test can miss a fault that it would have caught before, although the wanted behaviour is the same.** The size of the change does not matter.

| Weakens the test | Does not weaken it |
|---|---|
| Skipping or deleting it, or a setting that stops it from running | A new name or place |
| Removing a check, or comparing more loosely | Merging tests with every check kept |
| Copying the expected value from the new output, also by generating a snapshot again | Another call because an internal interface changed, with the same check of the result |
| A longer time limit or more retries | A stricter test in its place |
| Changing the test data to avoid the case that fails | Deleting the test, or a check in it, of behaviour that is removed on purpose |
| A stand-in for the thing that is tested | |

The table gives examples. For anything else, the sentence above it decides.

**Weaken a test only after a yes from a person,** and [record it](work-documents.md#recording-a-yes). Code that only fits the test, such as a fixed result for the values that the test uses, counts in the same way.

An existing test may change without a yes in three cases:

- **The wanted behaviour changes,** and the issue or `spec.md` says so.
- **The change does not weaken it.**
- **The test is wrong,** and the next section lets you correct it.

## A test that is itself wrong

A test is wrong if the wanted behaviour is the same, but the test expects something else. When a test fails, first look for the fault in the code.

**Correct the test without asking only if a source other than the code and the test says what the right result is,** such as an acceptance criterion, `spec.md` or official documentation. That the code gives another result is no source, and neither is [an old issue](agent-workflow.md#reading-before-a-change). Without a source, ask a person first.

1. Correct the test. Then break the behaviour for a moment, see that the corrected test fails, and undo the break. If the code is still wrong too, the corrected test already fails, and you need no break.
2. Commit the correction by itself, apart from changes to the code. If a test then fails in the commit between the two, say so in its body, and push them together.

A wrong test that has nothing to do with your change belongs in [an issue of its own](issues.md#one-issue-in-each-session).

**A test that sometimes passes and sometimes fails on the same code** is wrong too. Repair the cause. As long as every check and limit stays, the rules above for a correction do not apply, and the pull request needs no line. To skip it, to give it more time or to repeat it until it passes would weaken it.

## What the pull request says

Name under [Tradeoffs](pull-requests.md#description) each existing test that you weakened or corrected, or that you changed or deleted because the wanted behaviour changed. Give the reason: the new behaviour, the source, or who said yes and when. If a person said yes to code that only fits a test, name that here too. One line can cover several tests with the same reason. Other changes to tests need no line, such as a merge that keeps every check.

What the reviewing agent compares is in [REVIEW.md](../REVIEW.md#tests).

**Why:** after the work, [the tests say what a feature must do](../docs/decisions/0001-adapt-the-two-ai-native-sdlc-articles.md#where-each-document-lives), so a test that follows wrong code would make the mistake permanent. In one study, tests written after faulty code found 14% of the faults, and tests written without it 25%. In one set of tasks that could be passed only by cheating, more than 79% of the cheating by older Claude models was a change to the tests. That does not show how often it happens in normal work: in another study, Claude Code changed no test file in 145 ordinary tasks.

The definition is one sentence with examples, because a list alone misses forms that nobody thought of, and a sentence alone is easy to read in one's own favour. A longer time limit, more retries and changed test data are our own examples, because no rule that we read names them. A wrong test needs a source other than the code, because, in one study, a small model with the whole class in its prompt called about 8% of the correct checks wrong when the code was right, and about 35% when the code was faulty. The corrected test has to fail once because it could otherwise have lost what it was for.

The three reasons for leaving out a test are a guess, because no source that we found says where "cannot be tested" ends and "hard to test" begins. The trial project will test them. The cost is one more file to read for work that touches tests, and a question to a person when a test is flaky or expensive. See [agents/tests-from-acceptance-criteria.md](../docs/research/agents/tests-from-acceptance-criteria.md) and [agents/weakened-and-wrong-tests.md](../docs/research/agents/weakened-and-wrong-tests.md).
