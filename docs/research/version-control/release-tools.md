# Release tools

What release tools do that work out a version, write its notes, or make the tag and the release: how each one reads `!`, whether it needs labels, which number leads, what happens to notes that someone wrote, what it does with a milestone, which access it needs, and for which projects it works. It also covers what repositories of Claude Code plugins use, and what is left to do without a tool. How a release, its tag and its notes work on GitHub is in [another file](releases-and-release-notes.md).

## What the sources say

**Comparison**

"Subject" means the subject of a commit without a body, such as `feat!: remove the old page (#57)`.

| Tool | `!` in the subject | Labels | Which number leads | Milestone |
|---|---|---|---|---|
| release-please | Read | Makes and needs its own, such as `autorelease: pending` | The commits. A person can name another | Nothing. A request was closed in 2022 |
| semantic-release | Not read by default. Read with the preset `conventionalcommits` | Not needed | The commits. Nobody can name another | Nothing |
| changesets | Does not read commits | Not needed | A file that the author adds to each change | Nothing |
| GoReleaser | Only to group the notes | Not needed | The tag that already exists | Closes the one with the title of the tag, if it is set to |
| Release Drafter | Read since version 8, if it is set to | Not needed if it reads titles | The titles of the pull requests, or a person | Nothing |
| GitHub's automatic notes | Not read | Needed for any grouping | A person | Nothing |
| git-cliff | Read | Not needed | The commits. A person can name another | Nothing |
| Knope | Read | Not needed | The commits and files that authors add. A person can name another | Nothing |
| commit-and-tag-version | Read | Not needed | The commits. A person can name another | Nothing |

| Tool | Notes that someone wrote | Can it only propose? | Access | Projects |
|---|---|---|---|---|
| release-please | Replaced by the next run | Yes, `--dry-run` | A token that can write. The command line needs no workflow | Many languages, and any JSON, TOML or YAML file |
| semantic-release | It makes the notes itself | Yes, `--dry-run` | A token that can push | Any, with Node.js |
| changesets | Kept, one text for each change | Yes, `status` | Git only. Its action needs a token | Needs a `package.json` |
| GoReleaser | Taken from a file | Builds without publishing | A token that can write | Mostly compiled programs. Does not raise a number in a file |
| Release Drafter | Its draft is replaced, unless a setting keeps them | Yes, `--dry-run` | A token that can write | Any. Does not raise a number in a file |
| GitHub's automatic notes | A person can replace the text | Yes, the API can return notes without saving them | A token that can write | Any |
| git-cliff | Kept. It only adds a draft to the file | Yes, it can only print | Git only | Any, as one program. Does not raise a number in a file |
| Knope | Kept, one text for each change | Yes, `--dry-run` | Git. A token for the release | Any, as one program |
| commit-and-tag-version | Kept, if they are corrected before the commit | Yes, `--dry-run` | Git only | Any, with Node.js |

- That a tool does not raise a number in a file, or does nothing with a milestone, means that we found no such feature.
- We found no limit of GitHub's Free plan on these tools in a private repository. A workflow there uses up the minutes that the plan includes.

**Below version 1.0.0**

- git-cliff lets a breaking change go to 1.0.0 by default. With `breaking_always_bump_major = false`, it raises the second number. A feature raises the second number by default. The first version is `0.1.0` by default.
- release-please starts at 1.0.0 by default, and `initial-version` changes that. Its settings for a breaking change are in [version-numbers-and-tags.md](version-numbers-and-tags.md).
- With Knope and commit-and-tag-version, a feature raises only the third number.
- changesets has no special rule: a change that its author calls `major` leads to 1.0.0.

**release-please in more detail**

- The command line can make the pull request and the release from a person's computer, through GitHub's API and without a workflow.
- When it runs again and the description of its open pull request differs from the text that it would write, it replaces the description. A request from 2021 to stop this is still open.
- The release on GitHub takes its text from the description of the merged pull request, and not from `CHANGELOG.md`.
- If a merged pull request of an earlier release still has the label `autorelease: pending`, the next run stops.
- In June 2025, a maintainer wrote that Google was moving away from this code internally. It had frequent releases in 2026, up to 17.13.1 on 2026-12-18.

**What repositories of Claude Code plugins use**

| Repository | What it uses |
|---|---|
| [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | No tags and no releases |
| [obra/superpowers](https://github.com/obra/superpowers/blob/main/scripts/bump-version.sh) | A script of its own, which raises the number in a list of files, compares them, and searches for files that are missing from the list |
| [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem/blob/main/plugin/skills/version-bump/SKILL.md) | A skill: the agent chooses the number and changes about 20 files |
| [affaan-m/everything-claude-code](https://github.com/affaan-m/everything-claude-code/blob/main/scripts/release.sh) | A script of its own that takes the number |
| [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/main/docs/solutions/workflow/release-please-version-drift-recovery.md) | release-please, with a guide for numbers that no longer agree between files |

**Closing a milestone from a workflow**

- A workflow can start when a release is published, and close a milestone with `issues: write`.
- It does not start for a release that another workflow made with `GITHUB_TOKEN`.

## What we observed

On 2026-12-30, we ran release-please 17.13.1 from the command line on a new private repository on GitHub's Free plan. Commits on `main` had only a subject. The settings were `release-type: simple`, `bump-minor-pre-major`, `initial-version: 0.1.0`, `include-component-in-tag: false`, a title pattern and `.claude-plugin/plugin.json` as an extra file.

| What we tried | What happened |
|---|---|
| The first version, and then the numbers below 1.0.0 | `0.1.0` came first. From there, a `feat` led to `0.2.0`, with and without a `feat!`, and a `fix` to `0.1.1` |
| `--release-as=1.0.0` | It took that number |
| Notes corrected in `CHANGELOG.md` and in the description, then another run | Both were replaced, and the commit with the correction was gone from the branch |
| Notes corrected after the last run, then the merge | The release on GitHub had the corrected text. The next version left the older entry in `CHANGELOG.md` as it was |
| A description with our sections above the notes and our closing line below them | The tool took only the notes, which are between the first and the last line that is just `---` |
| A tag pushed by hand on the commit of the merge, then `github-release` after other work was merged | It made the release for that tag and did not move it |
| A block `BEGIN_COMMIT_OVERRIDE` with `BREAKING CHANGE:` in the description of a merged pull request | The text came first in the notes. A run straight after the merge still showed the subject of the commit, and later runs showed the text |
| The same block, added or changed after the merge | It could change the type, such as from `feat` to `chore`, which hid the change and lowered the number. It could also hold two entries |
| A `chore` with a block that calls it `fix` | It proposed the next third number, with the text of the block |
| A whole version without a correction by hand | The release on GitHub had the same text as `CHANGELOG.md`. A second run before the merge changed nothing. An entry from a block linked to the commit, and not to the pull request |
| A commit by hand on the branch of the tool, with notes of an older version | It stayed when the tool ran again without a new change for users, and was gone after a run with one |
| `release-pr` after the merge but before the release | It stopped. With `--dry-run` it did not stop, and showed a number that was too high |
| Only a `chore` since the last version | No pull request, not even with `--release-as`. With every type listed in `changelog-sections`, it proposed the next third number |
| Only a commit without a type, such as `Merge commit from fork` | No pull request, not even with `--release-as` and every type listed |
| A fix to an older version, with `--target-branch` | It worked, but GitHub then showed the older version as the latest. `gh release edit --latest=false` on it did not change that, and `--latest` on the newer one did. With `make-latest: false` in the settings on the release branch, the newer one stayed the latest |
| A release made by hand between two runs | The tool went on from it once `.release-please-manifest.json` had the new number. Before that, it listed older commits again |
| A release that was merged but got no tag, and then the same number released by hand, with the label `autorelease: pending` taken off | The next run proposed the next number, and listed only the change after that release |
| The same again, with one more fix added to the entry of that version in `CHANGELOG.md` | The entry and the release on GitHub had the same text. In the try before, our own script had left a part of the old entry in the file |
| A project of the type `node`, with `my-package` as the name in `package.json` | The branch was `release-please--branches--main--components--my-package`. The number in `package.json` rose, the tag stayed `v0.7.0`, and the release had the same text as `CHANGELOG.md` |

- The labels, a comment on the pull request and the branch `release-please--branches--main` came from the tool. It made no tag and no release before `github-release`.
- The command line has no variable for the token. `--token` also takes the path of a file, which keeps the token out of the list of processes. It also read the token from `<(gh auth token)` in Bash, which needs no file.
- mise installed it as `npm:release-please`, with Node.js 24.

We also ran the code of the same version on this computer, with a made-up GitHub:

- **Two changes in one block:** if the second one has a `!`, the text after `BREAKING CHANGE:` of the first one is missing from the notes.
- **A block without its last line:** the change stayed in the notes. Without an empty line before it, our closing line was in them too.
- **A block with a line such as `- feat: add x`:** the change was missing, and only a line in the log of the tool said that it could not be read.
- **A version that was released from another branch:** the tool counted from its own file, and proposed a number that was already used.

## Limits of the evidence

- We tried release-please on one small repository, once for most rows, and only the types `simple` and `node`.
- We chose the plugin repositories by hand. They show what some projects do, not what works best.
- We found no study or test of how reliably a language model chooses a version number, or of how its choice compares with that of a tool.
- What the tools do comes from their documentation and code, except where the text says that we tried it. We ran no other tool.
- A new version of a tool can change any of this. The versions that we read are release-please 17.13.1, semantic-release 26.0.3, changesets 3.2.0, GoReleaser 2.20.7, Release Drafter 8.1.0, git-cliff 2.14.2, Knope 0.24.0 and commit-and-tag-version 13.6.3.

## Sources

Read on 2026-12-30 by two research subagents. We then compared these with the text of their sources: how semantic-release reads `!`, the settings of git-cliff, the milestones of GoReleaser, the requests to release-please and how it treats an open pull request, the versions, and all the plugin repositories.

- release-please: [its commands](https://github.com/googleapis/release-please/blob/709df69c70609f7125b44a868e6a0298f512f054/docs/cli.md), [its settings](https://github.com/googleapis/release-please/blob/709df69c70609f7125b44a868e6a0298f512f054/docs/manifest-releaser.md), [the files that it can change](https://github.com/googleapis/release-please/blob/709df69c70609f7125b44a868e6a0298f512f054/docs/customizing.md), [the code for pull requests and labels](https://github.com/googleapis/release-please/blob/709df69c70609f7125b44a868e6a0298f512f054/src/manifest.ts), [the request to keep corrections by hand](https://github.com/googleapis/release-please/issues/877), [the one on milestones](https://github.com/googleapis/release-please/issues/1077) and [the statement of a maintainer](https://github.com/googleapis/release-please/issues/2545)
- semantic-release: [its default parser](https://github.com/conventional-changelog/conventional-changelog/blob/master/packages/conventional-changelog-angular/src/parser.js), [the parser of the other preset](https://github.com/conventional-changelog/conventional-changelog/blob/master/packages/conventional-changelog-conventionalcommits/src/parser.js), [its questions and answers](https://semantic-release.org/support/faq/), [its configuration](https://semantic-release.org/usage/configuration/) and [its plugin for GitHub](https://github.com/semantic-release/github)
- changesets: [its commands](https://github.com/changesets/changesets/blob/main/docs/guide/cli.md), [projects outside npm](https://github.com/changesets/changesets/blob/main/docs/guide/beyond-npm.md), [the code that raises the number](https://github.com/changesets/changesets/blob/main/packages/assemble-release-plan/src/increment.ts) and [its action](https://github.com/changesets/action)
- GoReleaser: [milestones](https://goreleaser.com/customization/publish/milestone/), [notes](https://github.com/goreleaser/goreleaser/blob/main/www/content/customization/publish/changelog.md) and [access](https://goreleaser.com/customization/publish/scm/)
- [Release Drafter](https://github.com/release-drafter/release-drafter/blob/main/packages/release-drafter/README.md)
- git-cliff: [raising the number](https://github.com/orhun/git-cliff/blob/main/website/docs/configuration/bump.md) and [its options](https://github.com/orhun/git-cliff/blob/main/website/docs/usage/args.md)
- Knope: [version numbers](https://knope.tech/reference/concepts/semantic-versioning/) and [its documentation](https://github.com/knope-dev/knope/tree/main/docs/src/content/docs/reference)
- [commit-and-tag-version](https://github.com/absolute-version/commit-and-tag-version)
- GitHub: [automatic notes](https://docs.github.com/en/repositories/releasing-projects-on-github/automatically-generated-release-notes), [the API for releases](https://docs.github.com/en/rest/releases/releases), [the API for milestones](https://docs.github.com/en/rest/issues/milestones), [events](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows), [`GITHUB_TOKEN`](https://docs.github.com/en/actions/concepts/security/github_token) and [costs of workflows](https://docs.github.com/en/billing/concepts/product-billing/github-actions)

## Used by

- The rules for the release tool in [conventions/releases.md](../../../conventions/releases.md)
- Why the agent closes the milestone in [conventions/milestones.md](../../../conventions/milestones.md)
- The labels of the tool in [conventions/labels.md](../../../conventions/labels.md)
- [ADR-0008](../../decisions/0008-use-release-please-from-the-command-line.md)
