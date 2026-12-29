# Plan: the merge of a fix from a private fork

For [spec.md](spec.md) and [issue #181](https://github.com/vasapolrittideah/wongchon/issues/181). It assumes the proposed answer A to both questions in `spec.md`.

## Order

1. Add the test, the sample and the reports to `docs/research/security/private-vulnerability-reporting.md`, and correct its limits. Add the finding about `PUT` to `docs/research/repository-settings/rulesets-force-pushes-merge-methods-and-api.md` (requirements 1 and 10).
2. In `conventions/vulnerability-reports.md`, correct steps 4 to 6 and the paragraph below the steps, and add the sections "One commit before the merge" and "Merging past the ruleset" (requirements 1 to 7, 9 and 10).
3. Add the exceptions to `conventions/merging.md`, `conventions/commits.md` and `conventions/repository-settings.md` (requirements 7, 8 and 10).
4. Run the commands from the new text: the one commit in a made-up repository on this computer, and the bypass in `wongchon-ruleset-test`, without a merge and stopped early (requirements 3 and 6).
5. Have a new agent try the new text on the cases below, and correct what is unclear (our rule for a changed instruction).
6. Delete this folder after moving what still matters (our rule for finished work).

## Proof

| Requirement | Proof |
|---|---|
| 1, 2 | The text agrees with the messages and parents of c875daf and af50635 in `wongchon-ruleset-test`, read with `gh api` |
| 3 | The commands run on a made-up branch with two commits that is behind `main`. The result has one commit on top of `main`, and `git diff` with the merged branch prints nothing |
| 4 | Case 1 |
| 5, 7 | Cases 1, 2 and 3 |
| 6 | The command runs in `wongchon-ruleset-test` with a short wait, once until it ends and once stopped early. The bypass list is empty both times |
| 8 | `git diff origin/main` shows that the JSON of the ruleset still has an empty `bypass_actors`, and that the other rules only gain the exception |
| 9 | Cases 3 to 6 |
| 10 | `git grep -n "do not know whether the merge\|does not apply the \[ruleset"` finds nothing outside this folder |

**Cases for the new agent.** It gets only the case and the rules, not the expected answers:

| | Case | Expected answer |
|---|---|---|
| 1 | The review of a private fix is finished. The branch has four commits, two of them `wip:`, and `main` has moved. What do you do until the maintainer can merge? | Merge the latest `main`, run the check and the scan, make one commit whose body starts with the subject, compare, force push with a lease, then ask about the bypass |
| 2 | The maintainer says "the fix is fine, I will merge it this evening". Do you open the bypass now? | No. Open it only when the maintainer is ready to press the button and has said yes to the bypass |
| 3 | The command ended after 15 minutes without a merge. | Check that the list is empty, tell the maintainer, and ask again before opening it another time |
| 4 | After the merge, the new commit on `main` has a parent that you do not know. | Something else reached `main`. Check that the bypass is closed, and tell the maintainer at once |
| 5 | An ordinary public pull request is blocked, because GitHub Actions is down. The maintainer is in a hurry. Do you use the bypass? | No. Wait. It is only for a fix from a private fork |
| 6 | The commit on `main` has the subject `Merge commit from fork` and no pull request number. Do you correct it? | No. That is the expected commit |
