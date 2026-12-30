# Plan: version numbers and tags

The plan for [issue #230](https://github.com/vasapolrittideah/wongchon/issues/230). The requirements and the design are in [spec.md](spec.md).

## Order

1. Write `docs/research/version-control/version-numbers-and-tags.md`, and add the new facts to the research files on plugin dependencies and on milestones. Write only what was compared with its source, as [AGENTS.md](../../../AGENTS.md#how-to-work) and the rules for [results of studies](../../../conventions/study-results.md) ask.
2. Write `conventions/version-numbers.md` (requirements 1 to 15).
3. Change `conventions/milestones.md` and the clean-up in `conventions/merging.md` (13, 16, 17).
4. Link from `conventions/commits.md`, and add the question to `REVIEW.md` (7, 9).
5. Write `docs/decisions/0006-use-semantic-versioning-and-v-tags.md` (1, 11, 12), as the [test for a decision record](../../../AGENTS.md#documents) asks.
6. Update `CONTRIBUTING.md`, `AGENTS.md`, `GLOSSARY.md` and `ROADMAP.md`, as the acceptance criteria of the issue ask. Update "Used by" in each research file that the new text links to.
7. Have a new agent try the rules on the cases below, and correct what is unclear.

## Proof

| What | How it is proven |
|---|---|
| Requirements 1 to 17 | A new agent answers the cases below from the rules only. Its answers match the expected ones |
| Requirement 12 | In a test repository, `git tag -a v1.2.0 -m v1.2.0` and `claude plugin tag` run one after the other. `git for-each-ref refs/tags` lists both tags, and `git rev-parse` shows the same commit for both |
| Requirement 18 | `git diff origin/main` shows no change to the types and the format in `commits.md`, to the tables of `milestones.md`, or to who approves a release |
| The open choices are gone | `grep -n "Version numbers" CONTRIBUTING.md` finds nothing under "Not decided yet". The notes for 4.4 in `ROADMAP.md` name no choice on version numbers, tag names or the version of an issue |
| Links and "Used by" | `mise run check` passes |

### Cases for the new agent

| # | Case | Expected answer |
|---|---|---|
| 1 | The last version is `v1.4.2`. Since then, two fixes and one feature were merged | `v1.5.0` |
| 2 | The last version is `v0.3.1`. A command-line tool renamed an option | `v0.4.0`, and the commit has `!`. Not `v1.0.0` |
| 3 | A web app at `v2.1.0` removes the export to PDF. It has no API | Breaking: `!` and `v3.0.0` |
| 4 | A web app gives a button a new colour and a new text | Not breaking |
| 5 | A plugin rewrites the text of a skill so that Claude follows it better. Its name and use stay the same | Not breaking |
| 6 | A plugin changes a rule, and adopters have to move a file in their own repository | Breaking |
| 7 | The milestone is `v1.3.0`, the last version `v1.2.3`. A pull request with a breaking change is merged. A milestone `v2.0.0` exists already | In the clean-up, rename `v2.0.0` to `v3.0.0` first, then `v1.3.0` to `v2.0.0`, and tell the person, who can have the change taken out instead |
| 8 | The milestone is `v1.3.0`, the last version `v1.2.3`. At the release, only fixes are merged, and the feature is still open | The feature moves to the next version, the milestone becomes `v1.2.4`, and the person is told |
| 9 | A merged commit says `fix:`, but it removed a setting that people use | The number follows the change, so the first number rises |
| 10 | An agent opens a new issue while the milestone `v1.3.0` is open. Nobody named a version | No milestone, and no question about it |
| 11 | The work on that issue is merged before `v1.3.0` is released | The agent adds the issue to `v1.3.0` in the clean-up |
| 12 | An issue planned for `v2.0.0` has no breaking change and is merged before `v1.3.0` is released | The agent moves it to `v1.3.0` and tells the person |
| 13 | A plugin named `demo` is released as 1.2.0. No other plugin depends on it | Two tags on one commit: `v1.2.0` and `demo--v1.2.0`, the second made with `claude plugin tag` |
| 14 | A product at `v0.9.0` now has real users | The agent proposes 1.0.0, and a person decides |
| 15 | `v1.2.0` was released with a serious bug | A new version `v1.2.1`. The tag is not moved |
| 16 | A project publishes every merge at once and has no releases | No version numbers, no tags and no milestones |
| 17 | A feature was merged after `v1.2.0` and reverted before the next release. One fix was merged too | `v1.2.1` |
| 18 | `v1.3.0` is out. `v1.2.3` needs a fix on a release branch, and the fix breaks nothing | `v1.2.4` |
| 19 | The same, but the fix takes away an option that people use | The agent asks |
| 20 | A new command-line tool in a Node.js package is released for the first time | The tag is `v0.1.0`, and `package.json` holds `0.1.0` |
| 21 | An agent merged a change to an API and cannot tell whether someone relies on the old form | It should have asked before the merge. The number follows the answer |
| 22 | The last version is `v1.2.3`. The only change since then is a fix that people can see: a total that was wrong is now right | `v1.2.4` |
| 23 | `v1.3.0` is the newest version. A fix was made for the milestone `v1.2.4`, merged into `main` and cherry-picked to the release branch. `v1.4.0` is planned | The issue stays in `v1.2.4`, also at the release of `v1.4.0` |
| 24 | A project without releases removes a page | Breaking, so the title has a `!`. No version number |
| 25 | A plugin is about to be released, and someone asks who pushes the tags | Not decided yet, so the agent asks |
