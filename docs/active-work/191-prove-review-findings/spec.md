# Spec: when a reviewer proves a finding by running the code

For [issue #191](https://github.com/vasapolrittideah/wongchon/issues/191). The work size is medium and the risk level is High.

This file and [plan.md](plan.md) were approved together by @vasapolrittideah on 2026-12-30.

## What a person decided

1. **Which findings about code does a reviewer have to prove by running something?** Decided by @vasapolrittideah on 2026-12-30.
   - **Chosen:** only a `(blocking)` finding that says that code does something wrong. Reading is enough for the others.
   - **Not chosen:** every finding, with the unproven ones dropped, as in pstack's [`interrogate` skill](https://github.com/cursor/plugins/blob/main/pstack/skills/interrogate/SKILL.md), because real problems would be lost and every finding is posted here. No finding, with only a note that says whether the reviewer ran or read the code, because a wrong `(blocking)` finding could still hold up a merge.
   - **Evidence:** in [a study of alerts from a static analyser](https://arxiv.org/abs/2607.09979), a valid run confirmed 18 of 30 real flaws and no false alarm. In [another study](https://arxiv.org/abs/2604.11950), Claude Code with Claude Opus 4.5 claimed a proof for 92 of 96 false bug reports, so a run can mislead too. On [SWT-bench Verified](https://swtbench.com), Claude Code with Claude Opus 5.5 wrote a test that shows the bug in 87.8% of the cases. In this repository, 10 labelled findings up to 2026-12-30 were about files that are not Markdown. The reviewer had run something for 8 of them without a rule, and all 10 led to a fix. We found no study that compares the same reviewer with and without such a rule.
   - **Shown with the choice:** the consequence still decides whether a finding is `(blocking)`, and not whether it could be run.
   - **Risk that stays:** a `(non-blocking)` finding can still be wrong, and a reviewer could choose the lower label to avoid the run.

2. **What does a reviewer do with a `(blocking)` finding that a run cannot show?** Decided by @vasapolrittideah on 2026-12-30.
   - **Chosen:** it stays `issue (blocking)`. The reviewer says why it was not run, and shows from the lines of the code how the problem happens.
   - **Not chosen:** leaving it out, because a real problem would disappear without anyone knowing, and every finding is posted. Posting it as `question (blocking)`, because a problem that the reviewer is sure of would look less serious than it is.
   - **Evidence:** in [the study of alerts](https://arxiv.org/abs/2607.09979), runs did not confirm 12 of 30 real flaws. In [c-CRAB](https://arxiv.org/abs/2603.23448), a benchmark made from review comments by people, only 42 of the 234 comments that could be turned into a test have one that runs the code. The others have a test that inspects the text of the code. We found no study that compares the three ways.
   - **Shown with the choice:** a reviewer who is still unsure after reading asks a `question`, as [REVIEW.md](../../../REVIEW.md#evidence) already says. If the run was possible but the problem did not appear, that is not "cannot be run": the reviewer checks the finding again, drops it if it is no problem, and otherwise asks a `question` that gives the result of the run.
   - **Risk that stays:** a wrong finding can still hold up a merge, and a reviewer could say that a run was not possible without having tried.

3. **Where does a reviewer write and run a test or a script?** Decided by @vasapolrittideah on 2026-12-30.
   - **Chosen:** in a copy of the reviewed commit, in a temporary folder outside the repository, which the reviewer deletes afterwards. The agent chooses how to make the copy.
   - **Not chosen:** in the worktree of the work, with the files put back afterwards, because something could be left behind and only one agent at a time changes files. Leaving the run to the author agent, because the finding would then be posted before it is proven, and the author would judge its own work.
   - **Evidence:** on 2026-12-30, with Git 2.54.0, all 34 tests of this repository passed in a clone and in a folder made with `git archive`, both temporary. A new file in the clone did not show up in the worktree. In [a study of reviewers](https://arxiv.org/abs/2611.39209), one with permission to run code used commands in 171 of 300 runs, and in 168 of them ran only its own repaired version of the program.
   - **Shown with the choice:**
     - A run counts only if it runs the code of the pull request unchanged, not an imitation of it, and fails because of the problem that the finding names.
     - The comment gives the command, the result and the result that it should have had, so that someone else can repeat it.
     - The rules in [conventions/risky-commands.md](../../../conventions/risky-commands.md) apply, so production and real data stay untouched.
     - The code of a pull request from someone we do not know is not run on our computer, because a test or an install script can hold harmful code. The reviewer reads instead and gives this as the reason, as in choice 2.
   - **Risk that stays:** a copy separates only files, not a database or a port. A project with packages has to install them again in the copy.

4. **Does a reviewer read the callers and the tests before posting a finding about code?** The callers are the code that calls the changed part. Decided by @vasapolrittideah on 2026-12-30.
   - **Chosen:** yes, for every finding that says that code does something wrong, whatever its label, but only the callers and tests that bear on that finding.
   - **Not chosen:** only for a `(blocking)` finding, because that one is run anyway and the others would get no check that a rule names. No rule, because it would then depend on each reviewer.
   - **Evidence:** in [SWR-Bench](https://arxiv.org/abs/2509.01494), 48 of 100 false alarms of one review tool came from ignoring the code around the change, a group that is wider than callers. In the same study, an agent that could explore the repository was no more precise on average than a plain prompt, 9.11% against 9.22%. [GitHub](https://github.blog/ai-and-ml/github-copilot/better-tools-made-copilot-code-review-worse-heres-how-we-actually-improved-it/) told Copilot to start from the diff, search for callers and read only the ranges that matter, and its reviews became about 20% cheaper with no sign of lower quality. In [the study with 96 false bug reports](https://arxiv.org/abs/2604.11950), 71.8% of the rejections came from reading the code, before anything was run, but the variant that rejected more this way also lost more true reports. We found no study that measures this step alone.
   - **Shown with the choice:** a reviewer drops a finding only after seeing the line that rules it out. When unsure, it asks a `question`. A test that passes does not rule a problem out by itself, because it can be wrong or miss the case. The reviewer looks once for each finding and does not read the whole repository.
   - **Risk that stays:** a reviewer can misread a caller and drop a real problem, and nobody sees that.

## What the agent filled in

1. **"Code" also covers a script, a test, a setting of a tool or the product, and a command that a document tells the reader to run.** The other option was only the code of a product. This repository has none, and reviewers here have found most wrong commands by running them.
2. **A finding about something that is missing altogether needs no run,** such as a criterion that nothing in the change meets. The search that found nothing shows it. The other option was a run for this too, but it would only repeat what the diff shows.
3. **For a finding that a test misses a fault, the reviewer breaks the behaviour in the copy** and shows that the test still passes. This is the one exception to running the code unchanged, because nothing else can show it. A reviewer did this in [pull request #58](https://github.com/vasapolrittideah/wongchon/pull/58).
4. **After three failed attempts to get the copy to run, the reviewer stops** and treats the finding as one that a run cannot show. That a run takes time or work is no reason by itself. Three is a guess, taken from [the rule for a problem that does not give way](../../../conventions/agent-workflow.md#when-a-problem-does-not-give-way). The other option was no limit, but a review could then spend more on the copy than on the change.
5. **"Someone we do not know" is an author without write access to the repository.** GitHub shows this, so an agent does not have to judge it. The rule also covers a cloud session, because it holds access to the repository. The other option was a list of trusted people, which someone would have to keep.
6. **The rules bind only an agent that reviews.** A person may post a finding without a run.
7. **The rules go in `REVIEW.md`,** because the reviewer reads that file. A file of its own was the other option, but every reviewer would have to open it too.

## Requirements

**Which findings**

1. The rules apply to each agent that reviews: in every round, in a look at new commits and in a check of late fixes.
2. They cover a finding that says that code does something wrong when it runs. Code includes a script, a test, a setting and a command that a document tells the reader to run.
3. Before posting such a finding, whatever its label, the reviewer looks once at the callers and the tests that bear on it. It drops the finding only if it sees the line that rules the problem out. A passing test alone does not. When unsure, it asks a `question`.
4. The reviewer chooses the label from the consequence, as `REVIEW.md` says, and not from whether a run is possible. If the label is `issue (blocking)`, it shows the problem with a run before posting.
5. No run is needed for a `(non-blocking)` finding, a `question`, something that is missing altogether, such as a criterion without a test, a wrong statement, a rule that is broken without harm, or a problem of design.

**What counts as a run**

6. The run uses the code of the reviewed commit, unchanged, and not an imitation. It fails because of the problem that the finding names. The reviewer may add a test or a script beside the code. Only to show that a test misses a fault does it break the behaviour in the copy.
7. The expected result comes from a source such as an acceptance criterion, `spec.md` or official documentation, and not only from what the reviewer believes. Without a source, the reviewer asks a `question`.
8. The comment gives the command, with the test or script if there is one, the result, and the expected result with its source. It holds no secret and no real data.

**Where**

9. The reviewer works in a copy of the reviewed commit, in a new temporary folder outside the repository, and deletes the folder afterwards. It commits and pushes nothing from there. How it makes the copy is up to the agent.
10. A copy separates only files. The rules on ignored files, on shared services and on risky commands apply as in a worktree. Where they ask for the answer of a person, the reviewer does not wait, and treats the finding as one that a run cannot show.
11. The reviewer does not run the code of a pull request whose author has no write access to the repository. It looks this up on GitHub, and treats an unknown answer as no access.

**When a run cannot show it**

12. The finding stays `issue (blocking)`. The comment says that it was not run and why, and goes from line to line to show how the problem happens.
13. These reasons count: the problem appears too rarely; the run needs something that the reviewer does not have, such as an outside service; a rule forbids the run; or the copy still does not run after three attempts.
14. If the run created the situation that the finding names and the problem did not appear, the reviewer checks the finding again. It drops a finding that is no problem, and otherwise asks a `question` with the result of the run.

**What stays the same**

15. The criteria for `(blocking)`, the limit of three rounds, the rule that every finding of the review is posted as the reviewer wrote it, the check of each finding by the author agent, and the rules for vulnerabilities do not change. The reviewer still changes no file in the repository.

## Design

| File | Change |
|---|---|
| `REVIEW.md` | A new part "Proving a finding about code" under Evidence, with requirements 1 to 14, the reasons and the cost. The line on proving yourself wrong links to it |
| `conventions/pull-requests.md` | The rule that a reviewer must not edit files says that it covers the repository, and links to the copy |
| `docs/research/pull-requests/checking-findings-before-posting.md` | New. What the sources and our own reviews say about checking a finding by a run and by reading, with the limits |
| `docs/research/pull-requests/code-review.md`, `docs/research/agents/agent-skills-and-similar-tools.md` | A link to the new file, and "Used by" |
| `docs/decisions/0003-adapt-parts-of-agent-skills.md` | The check against the callers and the tests as an idea that Wongchon takes with a change. The row on a reviewer who edits code names the copy |
| `ROADMAP.md` | The note on proving a finding goes, and so does the part on callers and tests in the note on agent-skills. The part on `performance-optimization` stays for issue #193. The row of Step 4.3 names the new rules and stays "In progress". A new note for Step 6.2 says what the trial counts |

- **No decision record.** The choices are easy to change later, so they do not meet the [test](../../../AGENTS.md#documents). ADR-0003 only gets the idea that it already lists as open in the roadmap.
- **No new term in `GLOSSARY.md`.** "Finding" is already there. The text says "run" and "copy" in their ordinary sense, and avoids "proof", which there means something that a plan names.
- **The cost.** On 2026-12-28, the median of a first round here was about 140,000 tokens. Up to 2026-12-30, 114 of 395 labelled findings were `(blocking)`, and 10 of 395 were about files that are not Markdown, so few reviews here need a run. In the study of 96 false and 96 true bug reports in large systems, checking one report cost $1.26 to $5.02. What a run costs in our reviews is not measured. That it is less than the cost of a wrong `(blocking)` finding is a guess.

## Risks

1. **A reviewer lowers the label or claims that a run was impossible, to avoid it.** The label comes from the consequence, only four reasons count, and the comment has to name one.
2. **A run reaches something shared, such as a database, or runs harmful code.** The rules on risky commands apply, and code by an author without write access is not run. A person with write access can still make a mistake that a test then carries out.
3. **A run shows something false,** because it runs an imitation or expects the wrong result. The expected result needs a source, the comment lets others repeat the run, and the author agent checks each finding.
4. **A real problem is dropped after a look at a caller.** The reviewer has to see the line that rules it out. Nobody else sees a dropped finding.
5. **Reviews cost more** in projects with much code. The trial project will measure it.

A revert of the pull request puts all rules back. Reviews done in the meantime stay as they are.
