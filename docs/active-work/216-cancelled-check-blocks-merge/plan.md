# Plan: keep a cancelled check from blocking a pull request

Spec: [spec.md](spec.md). Issue: [#216](https://github.com/vasapolrittideah/wongchon/issues/216).

## Order

1. In `.github/workflows/pull-request-checks.yml`, replace the `concurrency` block and its comment with a comment that gives the reason (requirements 1, 4 and 5).
2. In `.github/arbitre.yaml`, silence the rule `concurrency-limits` for this workflow (requirement 8).
3. In `COMMANDS.md`, extend the section "In GitHub Actions" (requirement 6).
4. In `docs/research/tooling/github-actions-and-required-checks.md`, add what the documentation says about the latest check suite, about cancelled runs and about `concurrency`. Add a section "What we observed" with the numbers from `spec.md`, and correct what the new sources change under "Limits of the evidence" (requirement 7).
5. Open the pull request, and carry out the tests on it that are listed under Proof (requirements 1 to 3). Add their results to "What we observed".
6. Delete this folder, after moving what still matters.

## Proof

| Requirement | Proof |
|---|---|
| 1 and 2 | On the pull request of this work, push a commit and edit the description at the same moment, five times. Also edit the description three times at the same moment, once. `gh api 'repos/{owner}/{repo}/commits/<commit>/check-runs?filter=all'` shows several runs for a commit and none with the result `cancelled`. After the last one, `gh pr view --json mergeStateStatus` shows `CLEAN` without a run that was started again |
| 3 | On the same pull request, change the title to `Wrong title`. The check fails, and `mergeStateStatus` is `BLOCKED`. Correct the title. The check passes, and the state is `CLEAN`, on the same commit |
| 4 | `git diff origin/main -- .github/workflows/pull-request-checks.yml` shows only the `concurrency` block and comments, and the ruleset read with `gh api` has the same `updated_at` as before, `2026-12-27T17:06:51.690+07:00` |
| 5 to 7 | A comparison of the text with GitHub's pages on required checks and on concurrency, and with the numbers read from the API |
| 8 | Run arbitre as `mise run lint` does. With the entry, it passes. In a temporary copy, it fails for a second workflow without `concurrency`, for another mistake in this workflow, and for a mistake in `.github/arbitre.yaml` |
| The check can still fail when a tool cannot run, as `conventions/quality-bar.md` asks | Run the title check without a title, and `mise run check` in a temporary copy whose Biome settings have an error. Both end with an error |

The order in which GitHub starts two runs cannot be forced, so the tests may not show the reversed order of pull request #212. They show that no run is cancelled, and then the order no longer matters.
