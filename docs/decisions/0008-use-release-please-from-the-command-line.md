# ADR-0008: Use release-please from the command line, and let it write the notes

[@vasapolrittideah](https://github.com/vasapolrittideah) decided this on 2026-12-30, one topic at a time, in [issue #232](https://github.com/vasapolrittideah/wongchon/issues/232).

## Context and problem statement

Every release needs a number, notes, a pull request, a tag and a release on GitHub. Without a tool, an agent does all of it by hand each time. A tool reads the subjects of the commits, but in our rules [the change itself decides the number](../../conventions/version-numbers.md#choosing-the-number), and the notes say what users have to do. Nothing may be tagged or published before [one yes](0007-one-yes-for-a-release-and-a-branch-stable.md). Is there one tool for every project, and who writes the notes?

## Considered options

The option in bold was chosen.

| Question | Options |
|---|---|
| Which tool? | No tool, only `git` and `gh` · git-cliff, which proposes the number and a draft of the notes · **release-please, run from the command line** |
| Who writes the notes? | An agent rewrites them after the last run · **The tool, from the subjects and from blocks in the merged pull requests** · The tool, from the subjects alone |
| What if the tool does not work for a project or a version? | **The agent does the same steps by hand** · Ask each time |

The [comparison of nine tools](../research/version-control/release-tools.md) also covers semantic-release, changesets, GoReleaser, Release Drafter, GitHub's automatic notes, Knope and commit-and-tag-version.

## Decision outcome

The rules are in [conventions/releases.md](../../conventions/releases.md#the-release-tool) and [conventions/pull-requests.md](../../conventions/pull-requests.md#the-notes-block). The reasons:

- **release-please,** because it reads `!` in the subject, raises the number in many kinds of files, also in the `plugin.json` of a Claude Code plugin, and can follow our numbers below 1.0.0. semantic-release cannot be told a number, and changesets needs a `package.json`. No tool would have been the smallest solution, and git-cliff changes no files.
- **From the command line and not as an action,** because each step then happens only when the agent runs it, after the yes where one is needed. A project needs no workflow and no stored token. The two commands leave room for the five checks and for publishing between them.
- **Blocks in the merged pull requests,** because a text that an agent wrote into the release pull request [was lost](../research/version-control/release-tools.md#what-we-observed) when the tool ran again. Subjects alone do not say what users have to do.
- **By hand when the tool does not work,** because the tool can go on after such a release, and asking each time would bring nothing new to decide.

### Consequences

- Good, because the notes in `CHANGELOG.md` and in the release on GitHub come from one text.
- Good, because a wrong type or an unclear subject can still be corrected after the merge.
- Bad, because the tool needs two [labels](../../conventions/labels.md) and names its own branch, and our [check on descriptions](../../COMMANDS.md#the-description-of-a-pull-request) skips every branch with such a name.
- Bad, because the notes have the layout of the tool, and a breaking change is listed twice.
- Bad, because the tool runs with the token of `gh`, which reaches every repository of the person. The version of the tool is fixed, but not those of the packages that it installs.
- Bad, because only text stops an agent that runs `github-release` too early, until Step 5.3 of the [roadmap](../../ROADMAP.md) adds hooks.
- Bad, because a maintainer [wrote in 2025](../research/version-control/release-tools.md#what-the-sources-say) that Google was moving away from the tool. A project that has to leave it can go on by hand.
