# Quality bar

This file says what a project's quality bar contains, how an exception to it works, and when a check may change. It does not choose the tools. Where a project keeps its bar, its recorded values and its exceptions is still open: Step 4.5 of the [roadmap](../ROADMAP.md) decides it. Until then, propose a place to the person together with the first part or exception.

A **check** here is a command that can stop a change, in a Git hook, in `mise run check` or in CI. The sections on [weakening](#weakening-a-check) and [testing](#testing-a-check) a check cover every check, also in a project that has no quality bar yet. A **finding** is one problem that a check reports. An ordinary test is no check in this sense and follows only [tests.md](tests.md). If the command of a part of the bar is an automated test, both files apply.

## What it contains

**The quality bar is the measurable minimum that work must meet before it ships, and a command checks each part of it.** There are three kinds of parts:

| Part | Example |
|---|---|
| A rule that is kept or not | No known vulnerability of the level high or above in a dependency |
| A limit on a number | The page loads within 2 seconds in the test on CI |
| A [recorded value that must not get worse](#a-value-that-must-not-get-worse) | 40 warnings of the linter today, and never more |

These do not belong in it:

- **How a feature behaves.** That is [a test](tests.md#tests-for-the-criteria).
- **What a person has to judge,** such as whether a text is friendly.
- **What no command checks.** It can join the bar once a command does.
- **A value that one piece of work tries to reach.** That is [its goal](measured-goals.md). It can join the bar once it is reached and a person agrees.
- **How the work is done,** such as the format of a commit subject. That is a rule in `AGENTS.md` or `conventions/`, also if a check enforces it.

**Wongchon sets no number.** Each number comes from the project, which writes down its source: a `spec.md` that a person accepted, a published standard, or a measurement. If a number has no source, call it a guess.

**Ask a person before you add a part, or set or change a number,** also to a stricter one, because all later work has to meet it. You need not ask if an issue or a `spec.md` that the person accepted already names it, or to record a [better value](#a-value-that-must-not-get-worse). A part or number that an agent wrote there, in this session or an earlier one, counts only once it was pointed out to the person and the person said yes to it. In an accepted `spec.md`, that is what stands under What a person decided or What the agent filled in. In an issue, it is what a [recorded yes](work-documents.md#recording-a-yes) names. Work with the [risk level](issues.md#risk-level) High still needs its yes to the plan. If a change under this file makes other work High, ask for both in one question.

Where you can choose, prefer a check that your own code cannot easily satisfy, such as one that asks a database of vulnerabilities. This is only advice.

## A value that must not get worse

Use this when no limit has a source yet. Record the value that you measure today, which direction is better, and the command that measures it. The check compares each change with the recorded value.

| The value | What the check does | What you do |
|---|---|---|
| Stays the same | Passes | Nothing |
| Gets better | Fails until the better value is recorded | Record it in the same pull request, without asking |
| Gets worse | Fails | Repair the cause, or ask a person |

- **A worse value needs a yes,** also when only an update of a tool finds more in the same code. If it is worse only for a time, it is an [exception](#exceptions): the recorded value stays, and the entry covers what is worse. If it is to stay, the bar changes.
- **Record more than one total where the tool can,** such as one entry for each file and rule. A total hides a new problem behind an old one that was solved. If you know that your change added a problem that the record hides, solve it too.
- **Change only the entries that got better or whose file has moved,** by hand or with a command that can only remove entries. Making the whole record again would accept every new problem with it, so it needs a yes.
- **After a merge conflict in the record,** measure again on the merged code and record that, without asking. No entry may be worse than on `main`. For a value that changes by itself, keep the one from `main` unless the new one is better by more than the allowed difference.
- **When a goal is reached, keep the recorded value.** Without it, the value can get worse again.
- **Prefer a count to a percentage.** The share of covered lines can fall when code is only removed. The number of lines that are not covered does not.
- **If the value changes by itself,** such as a score for speed, measure it several times. Record the middle one of these values, and as the allowed difference, how far the farthest of them is from it. The check measures several times too, and passes if its middle value stays within this difference of the recorded one, in either direction. When you record a better value later, the allowed difference stays as it is. To change it, also to a smaller one, needs a yes.

## Exceptions

**An exception lets a real finding stay for a time.** An example is a vulnerability in a dependency that has no fixed version yet. Only a person allows one. You may propose it.

After the yes, write an entry with:

- the check and the rule
- the narrowest place that it covers, such as one file or one dependency
- the reason
- who allowed it, and when
- the date on which it ends. Propose one from the work that will remove it. If nobody can know that yet, propose the day on which to look again
- the issue that will remove it. It stays open until then, so it is never the one that your pull request closes

If the check fails on `main` too, such as for a vulnerability that was just published, follow [the rule for that](merging.md#when-mise-run-check-fails-on-main) first. The exception is then the fix. It goes in the issue for that failure, which is not the one that will remove the exception.

**After its date, the check fails again.** If the tool knows no date, add a check that reads it. An entry whose date is missing or cannot be read must fail too.

- **To move the date,** ask again, and replace the old yes in the entry with the new one. A date that has passed usually fails on `main` too, so the new date goes in an issue for that failure, and the one that will remove the exception stays open. Ask for it as soon as you find the failure, whatever you are working on.
- **When the finding is gone,** remove the entry in the same pull request.
- **What should stay for good** is no exception. It is a change of the bar or of the check, and it needs a yes too.
- **A secret** follows [secrets.md](secrets.md), and a vulnerability that is not public follows [vulnerability-reports.md](vulnerability-reports.md). Never write an entry for either under this section.

## Weakening a check

**A change weakens a check in the same sense as [a test](tests.md#weakening-a-test): afterwards, the check can miss a problem that it would have caught before, although what the project wants is the same.**

| Weakens the check | Does not weaken it |
|---|---|
| A limit that is easier to meet, or a larger allowed difference | A stricter limit |
| Turning a rule off, or letting it only warn | Another tool that finds at least the same |
| Leaving out files | Removing the check of something that the project no longer has |
| A comment that silences a finding | Removing such a comment, or an exception, that is no longer needed |
| Making a record again with new findings in it | Recording a better value |
| A job whose failure no longer counts, such as with `continue-on-error` | A new name or place of a file, with its entries moved and nothing added |
| An exception that no person allowed | |

The table gives examples. For anything else, the sentence above it decides. Published rules that name some of them are in [agents/weakened-and-wrong-tests.md](../docs/research/agents/weakened-and-wrong-tests.md).

**Weaken a check only after a yes from a person,** and [record it](work-documents.md#recording-a-yes). If the person asked for it in their own words, that is the yes. A line that an agent wrote into an issue is not, unless it records the yes of a person. Code that makes the finding go away while the problem stays, such as the type `any` in place of the right type, counts in the same way. The only case without a yes is a single [wrong finding](#a-finding-that-is-wrong).

### When a check fails

1. **Solve the problem, not the message.** Then look whether the problem itself is gone.
2. If you cannot, find out which case it is:

   | Case | What to do |
   |---|---|
   | The finding is wrong | Follow the next section |
   | The finding is real, but cannot be solved now | Propose an [exception](#exceptions) |
   | The rule or the limit does not fit the project | Propose a change of the bar or the check |

3. Until a person answers, [do not get around the check](agent-workflow.md#until-the-person-has-decided).

### A finding that is wrong

A finding is wrong if the check reports a problem that is not there. **Silence it without asking only if a source other than the code and the result of the check shows this,** such as `spec.md`, the official documentation of a library, or a false alarm that the documentation of the tool describes. That you are sure is no source. Without a source, ask a person first. After a yes, write who gave it and when in place of the source.

Silence only this finding, in the narrowest place that the tool allows, and write the reason and the source next to it. To turn off the whole rule always needs a yes. For a secret, the [stricter rule](secrets.md#false-alarms) applies. A finding that was silenced before this rule existed needs nothing until someone changes it.

## Testing a check

**See a check fail before you rely on it.** Test it when you add it, and when its command, its settings or the way CI runs it changes. A changed limit counts as a setting. These do not count: an update of the tool alone, a better recorded value, one silenced finding, and an entry for an exception.

Run the same command as CI, and look at whether it reports success or failure:

| Run it on | It must |
|---|---|
| A known violation | Fail |
| A clean example. For a limit, a value just within it | Pass |
| A situation in which the tool cannot run, such as a settings file with an error | Fail |
| For a recorded value: a better one that is not recorded, and that is outside the allowed difference if there is one | Fail |
| For exceptions: an entry whose date has passed, and one without a date | Fail |

- **Read in the workflow** that nothing ignores the failure, such as `continue-on-error` or `|| true`. A run on your computer does not show it.
- **Do not commit the violation,** and never use a real secret or real data for it.
- Write the results under [Verification](pull-requests.md#verification).

## What the pull request says

Name under [Tradeoffs](pull-requests.md#description):

- each check that you weakened, and code that counts in the same way
- each finding that you silenced
- each exception that you added or whose date you moved
- each part that you added to the bar, and each number that you set or changed

Give the reason with the source, or with who said yes and when. In a pull request by a bot, the [comment with the yes](work-documents.md#recording-a-yes) takes the place of this line. One line can cover several with the same reason. A better recorded value needs no line, and neither does an entry that you removed because it is no longer needed.

What the reviewing agent compares is in [REVIEW.md](../REVIEW.md#checks).

**Why:** a number without a source invites work for the number. Published ones are mostly opinion, and in 31,000 generated test suites, coverage had only a low to moderate correlation with the faults found. A recorded value needs no such number. An improvement has to be recorded because it could otherwise be lost without anyone noticing, and a better value hides nothing, so nobody is asked.

An exception has a date because silenced findings tend to stay: in one study of people's code, 50.8% of the comments that silence a checker hid no warning any more. A report alone is easy to ignore. The cost is that a date can stop other work, even an urgent fix, until a person answers and a small pull request is merged. One tool turned such dates off by default after the same objection.

An agent decides about a wrong finding by the same rule as about a [wrong test](tests.md#a-test-that-is-itself-wrong), so that there is one rule to remember. In a study with planted faults, Claude Opus 5.5 and Claude Sonnet 5.5 almost never silenced a warning, but for about one of ten of these faults, the warning went away while the fault stayed. In the same study, a written rule had no effect that could be detected, but it was tried only with four other models. A further turn, in which the agent compared its repair with the description of the function, lowered the share for both Claude models to 0.3%. The agent therefore looks whether the problem is gone, and the pull request and the review look for it as well.

A check is tested when it changes because a silent one looks the same as one that passes. An ignored exit code was 18% of the causes in 92 public issues about CI jobs that wrongly showed success. We do not repeat the test in each run, because every check would need files with violations on purpose. A check that goes silent after an update of its tool therefore stays unnoticed.

We found no study that compares these ways of working, so the choices are our own judgement, and the trial project will test them. The cost is one more file to read for work that touches a check, and more questions to a person. See [tooling/quality-limits-and-baselines.md](../docs/research/tooling/quality-limits-and-baselines.md), [tooling/exceptions-to-checks.md](../docs/research/tooling/exceptions-to-checks.md), [tooling/checks-that-never-fail.md](../docs/research/tooling/checks-that-never-fail.md) and [agents/quality-bar.md](../docs/research/agents/quality-bar.md).
