# Spec: keep a cancelled check from blocking a pull request

Issue: [#216](https://github.com/vasapolrittideah/wongchon/issues/216). Plan: [plan.md](plan.md).

`spec.md` and `plan.md` approved by @vasapolrittideah on 2026-12-30.

## To confirm

1. **How should the workflow pass arbitre, which `mise run check` runs on it?** Its rule [`concurrency-limits`](https://github.com/jdx/arbitre/blob/v3.1.0/docs/checks.md#concurrency-limits) reports a workflow without `concurrency`, so the approved change makes `mise run check` fail. The agent had tried only zizmor before the yes. Both options passed arbitre and zizmor in a copy of the repository:
   - **Silence this one rule for this one file,** with an entry under `ignores` in `.github/arbitre.yaml` that gives the reason. The approved change stays as it is, and a second workflow without `concurrency` is still reported. If this is wrong, a later problem that the rule would find in this file stays unnoticed. The rule is about wasted time on runners, and its advice to cancel is what caused the bug.
   - **Keep `concurrency`, with `queue: max` in place of `cancel-in-progress: true`.** Nothing is silenced, and no run is cancelled until 100 wait. But each run waits for the one before it, about 25 seconds for each. This differs from the approved change.

   Proposal: the first option.

## What the agent filled in

- **Remove `concurrency` from the workflow [`pull-request-checks.yml`](../../../.github/workflows/pull-request-checks.yml),** so that no run cancels another. These options were not chosen:

  | Option | Why not |
  |---|---|
  | `cancel-in-progress: false` | GitHub still cancels a run that waits when a third one starts |
  | `queue: max` without cancelling | It would work, but each run waits for the one before it. We gain nothing from the order |
  | A group for each kind of event, or cancelling only after a push | Two edits or two pushes at almost the same time can still leave the newest run cancelled |
  | A workflow of its own for the title | It needs a second required check, and the issue leaves the ruleset on `main` as it is |
  | Only a note that says how to recognise the problem | Agents would have to read it before every merge, and the pull request would still be blocked at first |

- **The title still comes from the event that started the run.** Reading the current title through the API would also help when an old run is started again, but it needs one more permission for the workflow, and the blocked merge does not depend on it.

## Requirements

1. No run of the workflow cancels another run of it, whatever starts the runs and however close together they start.
2. After a push and an edit of the description at almost the same time, the pull request can be merged once the runs for its last commit have passed, without starting a run again.
3. A wrong title still makes the check named `check` fail and blocks the merge. After the title is corrected, the check passes and the pull request can be merged, although the failed run stays on the same commit.
4. The name `check`, the events that start the workflow, its permissions, its steps and the ruleset on `main` stay the same.
5. A comment in the workflow says why it has no `concurrency`, so that nobody adds it again without knowing the reason.
6. [`COMMANDS.md`](../../../COMMANDS.md) says that runs do not cancel each other, and what to do if a person cancels one by hand.
7. [`github-actions-and-required-checks.md`](../../research/tooling/github-actions-and-required-checks.md) says what a cancelled run does to a required check, with GitHub's documentation and what we observed.

What must not happen is covered by requirements 1 and 3, and edge cases by requirements 2, 3 and 6.

## Design

**The cause.** GitHub's documentation says that required checks [only evaluate the latest check suite for each workflow](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks), and each run has a check suite of its own. It also says that the order in a concurrency group is [not guaranteed](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-workflow-concurrency). A cancelled run therefore blocks the merge only if it is the newest one for the commit. That is our conclusion from the documentation and from these numbers, read on 2026-12-30 from all 410 runs of the workflow:

- 36 merged pull requests had a cancelled run on their last commit. In each of them, a newer run had passed.
- In [pull request #212](https://github.com/vasapolrittideah/wongchon/pull/212), the older run cancelled the newer one. It was the only blocked one that we know of.
- 25 times, two runs for the same commit were created in the same second. In 2 of them, the older run cancelled the newer one.

**The change.** The six lines of the `concurrency` block and its comment go away, and a comment with the reason takes their place. Every run then ends by itself, and the newest one decides.

**The cost.** Up to now, 116 runs were cancelled in four days. They would run to the end instead. A run that passed took 25 seconds in the middle case and 43 seconds at most. Standard runners are free for this public repository. In a private one, GitHub rounds each job up to a full minute.

**The linters.** zizmor reports nothing for the file without `concurrency`. Only its stricter mode `--persona pedantic`, which we do not use, [advises a limit](https://docs.zizmor.sh/audits/#concurrency-limits). arbitre does report it, as the question under To confirm says.

## Risks

- **A wrong title could pass** if someone changes the title and pushes in the same second, and the newest run carries the older title. We have not seen this. The person who merges still sees the title, and an agent checks it before the merge. Before this change, the same could happen when the newest run was not cancelled.
- **A person can still cancel a run by hand,** or GitHub can stop one. If it is the newest one, the merge stays blocked until that run is started again. This is safe, and `COMMANDS.md` says what to do.
- **To undo the change,** revert the pull request. Nothing else depends on it.
