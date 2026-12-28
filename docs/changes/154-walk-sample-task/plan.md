# Plan: walk one sample task through the six stages

The requirements and the design are in [spec.md](spec.md). This file says only what is done, in which order, and what proves it.

1. **Start the two agents** at the same time, with the same text: the task, the limits and the form of the report from the spec.
   - Proof: both reports cover all three parts. `git status` shows no change by them, and GitHub shows no new issue, pull request or comment.
2. **Compare the reports** and check each difference and each reported problem against the rules.
   - Proof: every one of them is in `walkthrough.md`, as a problem or under Not counted with a reason.
3. **Write `walkthrough.md`** with the four parts that the spec names.
   - Proof: the coverage has every row of the table of the agent workflow and of the table of the handoffs. `mise run check` passes.
4. **Show the list of problems in chat,** with a proposed place for each, and wait for a person's decision on the ones that add a rule or change what one means.
5. **Give each problem its place:** open the agreed issues and write the notes in `ROADMAP.md`.
   - Proof: every problem in `walkthrough.md` names its issue or its note.
6. **Finish `ROADMAP.md`:** the note for Phase 7, the row of Step 3.4 with the link to the last version of `walkthrough.md`, and the current step if Step 3.4 is done.
   - Proof: the link opens the file on GitHub.
7. **Delete `docs/changes/154-walk-sample-task/`,** check the work, open the pull request and have it reviewed.
   - Proof: the acceptance criteria of [issue #154](https://github.com/vasapolrittideah/wongchon/issues/154), one by one.
