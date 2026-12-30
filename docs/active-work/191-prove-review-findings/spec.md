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
