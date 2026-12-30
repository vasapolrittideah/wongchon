# Spec: when a reviewer proves a finding by running the code

For [issue #191](https://github.com/vasapolrittideah/wongchon/issues/191). The work size is medium and the risk level is High.

This file is not finished. It holds what a person has decided so far.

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
