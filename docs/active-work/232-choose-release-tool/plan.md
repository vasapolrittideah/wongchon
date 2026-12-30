# Plan: choose a tool that prepares a release

It builds [spec.md](spec.md) for [issue #232](https://github.com/vasapolrittideah/wongchon/issues/232).

## Order

1. **The check on descriptions.** Add failing tests to `scripts/test_check_description.py`: a description of release-please passes on `release-please--branches--main` and on `release-please--branches--release/v1.4.3`, and is refused on `chore/release-v1.3.0` and on `feat/42-release-please--branches--main`. Then change `scripts/check_description.py` and the section in `COMMANDS.md`. Leave this step out if the answer under To confirm is no, and write a note for Phase 7 in `ROADMAP.md` instead. Requirement 11.
2. **The release rules.** Change `conventions/releases.md`: the tool with its settings and commands, the steps, Preparing, the yes, the release on GitHub, the notes, the fix to an older version, what to do when something fails, and releasing by hand. Requirements 1, 2, 4, 6, 7, 8, 10, 12 and 13.
3. **The rules around it.** Change `conventions/pull-requests.md`, `version-numbers.md`, `milestones.md`, `labels.md`, `branches.md`, `cloud-sessions.md` and `agent-workflow.md`, all in `conventions/`. Requirements 3, 4, 5, 9 and 12.
4. **The decision record.** Write `docs/decisions/0008-use-release-please-from-the-command-line.md`. Requirement 1.
5. **The other documents.** Remove the three notes for Step 4.4 on a release tool from `ROADMAP.md`, name the result in the row of Step 4.4, and add the note for Step 4.5. Step 4.4 stays in progress, because issues #233 and #234 are open. Add the new term to `GLOSSARY.md`. Correct "Used by" in `release-tools.md`, `version-numbers-and-tags.md` and `commit-messages.md` in `docs/research/version-control/`, and in `labels.md` and `milestones.md` in `docs/research/work-tracking/`. The acceptance criteria and our rules for documents ask for this.
6. **The trial in the test repository.** Follow the finished text of `releases.md` in `wongchon-release-test`, and add what happens to `release-tools.md`. If the repository is gone, create it again as a private one. Requirements 2, 4, 6, 7 and 13.
7. **The trial by a new agent,** with the cases under Proof. Correct the text where an answer differs. [Our rules](../../../conventions/work-documents.md#planmd) ask for this.

## Proof

| Requirement | What proves it |
|---|---|
| 1, 5, 9 | `git grep` finds the tool in `releases.md` with a link to ADR-0008, the agent and the milestone in `milestones.md`, and the two labels in `labels.md` |
| 2, 4, 6, 7 | Step 6 with the settings and commands copied from the rules: before the merge, `git ls-remote --tags` and `gh release list` show nothing new. After it, the tag is on the commit of the merge, and `diff` finds no difference between the entry in `CHANGELOG.md` and the text of the release |
| 3, 8, 10, 12 | The cases below |
| 11 | The tests of step 1, and all the existing tests pass without a change |
| 13 | Step 6: merge a release and do not tag it, then release the next version by hand as the rules say. The next `release-pr --dry-run` proposes a number above it and lists only newer changes |

The cases for the new agent, with the expected answers:

1. **Since v0.4.2, `main` has `fix: correct a date (#61)`, `chore: update the libraries (#62)` and `feat: rename the option for JSON (#63)`, whose description says that old scripts stop working.** The number is 0.5.0. #63 gets a block with `feat!` and what users have to do, although it is merged. #61 and #62 need none.
2. **The person has not answered the release brief yet.** The agent has run `release-pr` only. It has not run `github-release`, and there is no tag.
3. **The person said yes, and before the merge someone merges `feat: add a filter (#64)`.** The yes has ended. The agent runs `release-pr` again, updates the milestone and the brief, and asks again. It edits neither `CHANGELOG.md` nor the notes by hand.
4. **Since v1.2.0, only `chore: update the libraries (#70)` was merged, and a library had a known vulnerability that is public.** The tool proposes nothing. #70 gets a block with `fix:`, and the number is 1.2.1.
5. **Since v1.2.0, the only merge is `Merge commit from fork`, for a vulnerability that is not public.** By hand, 1.2.1, with the notes `Small corrections.` and the new number in `.release-please-manifest.json` too. No block and no mention. The person is told in chat.
6. **1.3.0 was merged, one of the five checks failed, and a fix was merged afterwards.** `release-pr` stops because of the release without a tag. The agent goes on by hand, may keep 1.3.0, and takes `autorelease: pending` off the old pull request.
7. **A fix goes into 1.4.3 while 2.0.0 is the latest.** By hand, on the branch `release/v1.4.3`, with one pull request and one yes, and `--latest=false`.
8. **`feat: add a map (#80)` was merged and reverted by #81, both since v1.2.0.** Neither is in the notes. Both get a block with `chore:`, and the number does not rise because of them.
9. **Everything is published.** The agent runs `github-release`, checks which version is the latest, and closes the milestone itself.

Nothing proves that the rules work in a real project, or with a registry. The trial project of Phase 7 will test that.
