# Spec: the quality bar and exceptions to it

For [issue #190](https://github.com/vasapolrittideah/wongchon/issues/190). The work size is medium and the risk level is High.

This file and [plan.md](plan.md) were approved together by @vasapolrittideah on 2026-12-30. The agent corrected details in requirements 2, 4, 8 to 10, 12 to 14, 18, 19, 22, 24, 28, 29 and 35 after three trials of the rules, and @vasapolrittideah approved these corrections on 2026-12-30 too.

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

4. **When may an agent silence a finding that it believes is wrong?** Decided by @vasapolrittideah on 2026-12-30.
   - **Chosen:** as for a [wrong test](../../../conventions/tests.md#a-test-that-is-itself-wrong). The agent silences this one finding by itself only if a source other than the code and the check shows that it is wrong. Otherwise a person decides.
   - **Not chosen:** a person decides every time, because work would stop for each false alarm, and a person who is asked often tends to approve without reading. The agent decides every time and writes down the reason, because it would judge its own work.
   - **Evidence:** in a study with planted faults, GPT-6.1-terra silenced the linter or changed its settings in 7.4% of the runs, and Claude Opus 5.5 and Claude Sonnet 5.5 in at most 3 runs each. A warning that went away while the fault stayed was more common, with 9.7% for Claude Sonnet 5.5 and 12.2% for Claude Opus 5.5. In people's code, some comments that silence a checker later hid warnings that nobody meant to hide. We found no guidance on whether an agent may decide. See [tooling/exceptions-to-checks.md](../../research/tooling/exceptions-to-checks.md).
   - **Shown with the choice:** "weakening" has the same meaning as in [conventions/tests.md](../../../conventions/tests.md#weakening-a-test). A lower limit, a rule that is turned off, files that are left out, a job that may fail and a record that is made again always need a yes from a person. So does code that makes the finding go away while the problem stays. The silenced place is as narrow as the tool allows, the reason and the source stand next to it, and the pull request names it under Tradeoffs. The stricter rule for a [secret](../../../conventions/secrets.md#false-alarms) stays.
   - **Risk that stays:** the agent can misread a source and hide a real problem.

5. **When must a check have failed on a known violation?** Decided by @vasapolrittideah on 2026-12-30.
   - **Chosen:** when the check is added, and when its command, its settings or the way CI runs it changes. The result stands under Verification in the pull request.
   - **Not chosen:** also a test in the project that repeats this in every run of CI, because each check would need files with violations on purpose, which have to be kept and left out of the normal run. Only when the check is added, because a later change to the settings can make a check silent.
   - **Evidence:** in 92 public issues about CI jobs that wrongly showed success, 18% of the causes were an ignored exit code. agent-skills warns that `semgrep scan` and `axe` can report problems and still exit with 0. Its own sample check does not read the date of an exception. We found no study on how common silent checks are, and none that compares ways of testing them. See [tooling/checks-that-never-fail.md](../../research/tooling/checks-that-never-fail.md).
   - **Shown with the choice:** the test uses the same command as CI. It must fail on a known violation, pass on a clean example, and fail when the tool itself cannot run.
   - **Risk that stays:** a check that goes silent without such a change, such as after an update of the tool, stays unnoticed.

6. **Which of these changes have the risk level High, and does the yes to one also cover the plan?** Decided by @vasapolrittideah on 2026-12-30, after the yes above. The trial of the rules had shown that [the rule on the risk level](../../../conventions/issues.md#risk-level) contradicted choices 2 and 4.
   - **Chosen:** recording a better value and silencing one wrong finding with a source do not make work High. Everything else that changes what a check demands stays High, and the yes to it is also the yes to the plan for that change.
   - **Not chosen:** leaving the rule as it is, because the two files would contradict each other, and a person could be asked twice.
   - **Risk that stays:** a real problem can be silenced with a misread source in work that no person approved beforehand. The pull request names it before the merge.

## What the agent filled in

1. **The rules get a file of their own,** `conventions/quality-bar.md`, as the rules on tests did. The other option was a part of `conventions/tests.md`, but work on a linter would then have to read the rules on tests too.
2. **The rules on weakening and on testing cover every check that can stop a change,** also in a project that has no quality bar yet, such as this repository. The other option was only the checks of the bar, but an agent could then silence any other linter freely.
3. **A person says yes to each new part of the bar and to each number in it,** unless an issue or a `spec.md` that a person accepted already names it. All later work has to meet it, so it is a choice that [belongs to a person](../../../AGENTS.md#when-to-ask). The other option was to let the agent add parts by itself, because a stricter bar hides nothing.
4. **More findings after an update of a tool count as a worse value,** although the code did not change. The other option was to let the agent record them, but nobody could then tell them from new problems.
5. **An exception whose date has passed fails on `main` too,** so the rule for a [check that fails on `main`](../../../conventions/merging.md#when-mise-run-check-fails-on-main) applies. Moving the date then takes a yes and a small pull request of its own. The other option was to let each branch move the date, but several branches would change the same line.
6. **What the pull request says** about a check goes under Tradeoffs, as for tests, so that the [decision brief](../../../conventions/pull-requests.md#the-decision-brief) shows it. An improved value needs no line.
7. **The agent looks whether the workflow ignores the result of the check,** such as with `continue-on-error`, in requirement 26. A run of the same command on a computer cannot show that. The other option was to push a violation to see CI fail, which costs a commit and a run for each check. Step 5.3 of the roadmap covers whether CI really blocks.
8. **One line in the list of what an agent asks first** in `AGENTS.md` changes, at a cost of about 40 tokens in every session, which is a guess. The new file is read before a check, a limit or an exception changes and before a finding is silenced, but not each time a check fails, because most failures are simply fixed.

## Requirements

"Check" means a command that can stop a change, in a Git hook, in `mise run check` or in CI.

**What the quality bar contains**

1. The quality bar has three kinds of parts: a rule that is kept or not, such as "no known vulnerability of the level high or above in a dependency"; a limit on a number; and a recorded value that must not get worse. Each part has a command that checks it.
2. These do not belong in it: how a feature behaves, which is a test; what a person has to judge; what no command checks, until one does; and how the work is done, such as the format of a commit subject.
3. Wongchon sets no number. The project writes the source of each number down: an accepted `spec.md`, a published standard or a measurement. A number without a source is called a guess.
4. A person says yes to a new part and to a new number, unless an issue or a `spec.md` that the person accepted already names it. A stricter number is a new one too. What the agent wrote there itself counts only once it pointed it out and the person said yes to it. The yes to the plan of High work stays.
5. As advice, the rules prefer a check that code by the same agent cannot easily satisfy, such as a database of vulnerabilities. They do not require one.

**A value that must not get worse**

6. A project uses such a value when no limit has a source yet. It records today's value, the direction that counts as better, and the command.
7. The check fails when the value gets worse, and also when it gets better and the better value is not recorded. The agent records the better value in the same pull request, without asking. The recorded value stays when a goal is reached.
8. A worse value needs a yes from a person, also when only an update of a tool finds more in the same code. If it is worse only for a time, it is an exception, and the recorded value stays. If it stays, the bar changes.
9. The agent changes only the entries that got better or whose file has moved, by hand or with a command that can only remove. Making the whole record again needs a yes. After a merge conflict in the record, the agent measures again on the merged code and records that without asking. No entry may be worse than on `main`. The record holds more than one total where the tool can, such as one entry for each file and rule.
10. A count is better than a percentage where both are possible. A value that changes by itself is measured several times. The middle one is recorded, and the allowed difference is how far the farthest one is from it. The check measures several times too and compares its middle value. A larger allowed difference needs a yes. The check always compares with the recorded value, and a better value has to be recorded only if it is better by more than that difference.

**Exceptions**

11. An exception lets a real finding stay for a time. Only a person allows one. The agent may propose it.
12. The entry names the check and the rule, the narrowest place that it covers, the reason, who allowed it and when, the date on which it ends, and the issue that will remove it. The agent proposes the date from the work that removes it, or the day on which to look again if nobody can know that yet. The issue stays open until the finding is gone.
13. If the finding makes the check fail on `main` too, the exception goes in the issue for that failure. After the date, the check fails again. If the tool knows no date, the project adds a check that reads it. An entry whose date is missing or cannot be read fails too.
14. A person can move the date with a new yes, which replaces the old one in the entry. It goes in an issue for the failure, and the one that will remove the exception stays open. When the finding is gone, the agent removes the entry in the same pull request.
15. Something that should stay for good is no exception. It is a change of the bar, which needs a yes from a person.
16. A secret and a vulnerability that is not public follow their own rules, and get no entry under these.

**Weakening a check**

17. A change weakens a check in the same sense as a test: afterwards, the check can miss a problem that it would have caught before, although what the project wants is the same.
18. The rules name these examples of weakening: a limit that is easier to meet, or a larger allowed difference; a rule that is turned off or only warns; files that are left out; a comment that silences a finding; a record that is made again with new findings; a job whose failure no longer counts; an exception that no person allowed.
19. The rules name these examples that do not weaken a check: a stricter limit; a better value that is recorded; an entry that is removed because it is no longer needed; another tool that finds at least the same; removing the check of something that the project no longer has; a new name or place of a file, with its entries moved and nothing added.
20. Code that makes a finding go away while the problem stays, such as the type `any`, counts in the same way.
21. An agent weakens a check only after a yes from a person. The one exception is requirement 22.
22. The agent may silence one finding without asking if a source other than the code and the result of the check shows that the finding is wrong, such as official documentation, `spec.md`, or a known false alarm in the documentation of the tool. It silences the narrowest place that the tool allows, and writes the reason and the source next to it. After a yes without a source, who gave it and when stand there instead.
23. When a check fails, the agent first solves the problem itself and then looks whether the problem is gone, not only the message. If that does not work, it takes one of three ways: silence a wrong finding under requirement 22, propose an exception for a real one, or propose a change of the bar. Until a person answers, it does not get around the check.

**Testing a check**

24. The agent tests a check when it is added, and when its command, its settings or the way CI runs it changes. An update of the tool alone does not count, and neither does a better value that is recorded, one silenced finding or an entry for an exception.
25. The test uses the command that CI uses. It must fail on a known violation, pass on a clean example, and fail when the tool cannot run. For a limit, the clean example is just within it. For a recorded value, a better one that is not recorded must fail too. For exceptions, an entry whose date has passed, or is missing, must fail.
26. The agent also reads in the workflow that nothing ignores the failure.
27. The violation is not committed. It holds no real secret and no real data. The results go under Verification.

**What the pull request says, and who checks**

28. Tradeoffs names each check that was weakened, each finding that was silenced, each exception that was added or moved, and each new part or number of the bar, with the reason and the source, or who said yes and when. In a pull request by a bot, the comment with the yes takes the place of this.
29. A yes under these rules is recorded before the change: for an exception in its entry, or first in the issue if the entry is written later, and otherwise in `spec.md` or the issue, as for a test. In a pull request by a bot, it is a comment on it. A person who asks for the change in their own words has said yes.
30. `AGENTS.md` names weakening a check, allowing an exception, silencing a finding without a source, and a new part or number of the bar among the things to ask first.
31. `REVIEW.md` has the reviewing agent look in the diff for changes that weaken a check, compare them with Tradeoffs, and see that the yes or the source is there, that a finding went away because the problem did, and that a new or changed check was tested.

**The risk level**

36. A better value that is recorded, and one wrong finding that is silenced with a source, do not make a change High. Every other change to what a check demands stays High. The yes to weaken a check, to an exception, or to a part or number of the bar is also the yes to the plan for that change.

**What stays the same, and edge cases**

32. The meaning of `conventions/tests.md` does not change. A part of the bar whose command is an automated test follows both files.
33. The rules on false alarms for secrets, on a check that fails on `main`, and on GitHub's push protection do not change.
34. Findings that were silenced before these rules need no new entry until someone changes them.
35. The rules do not say where a project keeps its bar, its records and its exceptions (Step 4.5 of the roadmap). Until then, the agent proposes a place to the person. They do not say either which hooks and CI checks block (Steps 5.2 and 5.3). This repository gets no quality bar.

## Design

**`conventions/quality-bar.md`** is new and holds requirements 1 to 29 in six sections: what it contains, a value that must not get worse, exceptions, weakening a check, testing a check, and what the pull request says. It ends with the reasons and the costs, as the other files do.

**These files change,** because they say who reads the new file, repeat its subject or would contradict it:

| File | Change |
|---|---|
| `AGENTS.md` | When to read the new file, and requirement 30 |
| `CONTRIBUTING.md` | A row for the new file |
| `REVIEW.md` | Requirement 31 |
| `conventions/agent-workflow.md` | Two steps in the table, for asking first and for testing a check. The ban on making a check weaker links to the new file |
| `conventions/handoffs.md` | A row for a wrong check |
| `conventions/pull-requests.md` and the pull request template | Tradeoffs names what requirement 28 lists |
| `conventions/work-documents.md` | A number for quality goes to the bar, without the stopgap. The row for a recorded yes covers checks and exceptions. The fixed proof for a settings file of a tool links to the test of a check |
| `conventions/evidence.md` | The row on settings of a tool links to the test of a check |
| `docs/principles.md` | A row under Scope: Wongchon decides what a quality bar contains, but not its numbers |
| ADR-0001 | A link to the rules |
| ADR-0003 | The table below, because that record says that the ideas are reused |
| `GLOSSARY.md` | "Quality bar" links to the rules. "Weaken a test" covers a check too. New: "Check", "Exception", "Finding" and "Recorded value" |
| `conventions/issues.md` and `AGENTS.md` | Requirement 36 |
| `conventions/branches.md` | A conflict in a recorded value is solved by measuring again |
| `ROADMAP.md` | The two notes on the quality bar for Step 4.3 go, and the row of the step names the new file. A note for Step 6.2 says what the trial counts. The notes for Steps 4.5 and 5.3 stay |
| `docs/research/` | "Used by" in the files that the rules rely on |

**The reusable parts of `constraint-driven-development`:**

| Part | Choice | What Wongchon does, and why |
|---|---|---|
| A value that must not get worse | Change | An improvement has to be recorded, or it could be lost. The tolerance of 0.5% is left out, because it is a number without a source. The allowed difference comes from measurements |
| A test of each check | Take | Also when the settings or the way CI runs it change, and for the date of an exception |
| Five signs that an agent weakened the bar | Change | Four are examples of weakening, here or in the rules on tests. Unfinished work is left out, because the acceptance criteria and the review cover it |
| Exceptions with an end | Change | Only a person allows one, and a check reads the date. The default of 90 days is left out, because it is a number without a source |
| How easily a check can be fooled | Change | Advice only. At least one check from outside is not required, because not every project has a suitable one |

**No new decision record is needed.** The choices can be changed later with a new pull request, so they do not meet the [test for a record](../../../AGENTS.md#documents), which asks that a decision is hard to reverse.

## Risks

1. **An agent makes the message go away and not the problem.** A written rule had no effect that the one study could detect. The agent looks whether the problem is gone, the pull request names each silenced finding, and the reviewing agent compares. Reading alone can still miss it.
2. **A date stops all work,** because the check then fails on `main` too, also for an urgent fix. A yes and a small pull request move the date.
3. **The rules stop work too often,** for exceptions, new numbers and tools that find more after an update. The trial project will show it. A revert of this pull request removes the rules, but not the effect on work that was done under them.
4. **A project has hardly any numbers in its bar,** because Wongchon sets none and each one needs a source.
5. **Conflicts in the record** when several open branches improve the same value.
6. **A check goes silent after an update of its tool,** and nothing tests it then.
7. **More to read.** The new file is read only for work that touches a check. We expect about 2,000 tokens, which is a guess.
