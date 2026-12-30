# Choose a tool that prepares a release

This is the spec for [issue #232](https://github.com/vasapolrittideah/wongchon/issues/232).

## To confirm

1. **May our check on descriptions skip the pull request of release-please?** This weakens a [check](../../../conventions/quality-bar.md#weakening-a-check).
   - Evidence: the tool puts the notes in the description and reads them from there after the merge. On 2026-12-30, [check_description.py](../../../scripts/check_description.py) refused such a description, because it has other headings and no Summary. Every pull request of a release would fail.
   - If the choice is wrong: someone who names a branch like the tool does gets around the check on the format. The review still reads the description.
   - Proposed: the script skips a branch whose name starts with `release-please--branches--`, as it already skips Renovate. Otherwise, the script stays as it is, and the first release in Phase 7 of the roadmap has to solve this.

## What a person decided

- **Which tool prepares a release?** release-please, run from the command line and not as a GitHub action. Its labels and the name of its branch are accepted. Not chosen: no tool, with an agent that uses `git` and `gh`, and git-cliff, which only proposes the number and a draft. Decided by @vasapolrittideah on 2026-12-30.
- **Who writes `CHANGELOG.md`?** The tool. Where the subject of a commit does not tell users enough, the agent writes the text in the description of the merged pull request that made the change. Internal work, such as a `chore`, stays hidden. Not chosen: an agent that rewrites the notes after the last run, and notes from the subjects alone. Decided by @vasapolrittideah on 2026-12-30.
- **Who closes the milestone?** The agent, as before. Not chosen: a workflow that starts at the release on GitHub. Decided by @vasapolrittideah on 2026-12-30.
- **What happens when the tool does not work for a project or a version?** The agent does the same steps by hand with `git` and `gh`. Not chosen: asking each time. Decided by @vasapolrittideah on 2026-12-30.

## What the agent filled in

- **The text for users is a block in the description,** written with the pull request if the change is breaking. Before a release, the agent reads every merged change and adds or corrects blocks. The other option was to write all of them only before the release, when nobody remembers the change as well.
- **The number still follows our table.** The tool proposes it. If it differs, the agent corrects the block of the change that is wrong, and names the number with `--release-as` only if that does not help or a person chose 1.0.0.
- **A fix to an older version is released by hand.** The tool can do it, but it needs the fix to be merged first. That would mean two pull requests and two questions in place of one.
- **A release that stopped after its merge goes on by hand.** The tool refuses to run while a merged release has no release on GitHub.
- **A cloud session does not prepare a release.** The tool probably needs GitHub's GraphQL API, which the network of a cloud session refuses. Nobody has tried it.
- **The version of the tool is in `mise.toml`,** as for every other tool. The settings are the same in every project, except the kind of project and the files that hold the number.
- **The token comes from `gh`,** through `<(gh auth token)`. A token for one repository would be safer, but every person would have to make and renew one for each project.

## What a prototype showed

**The question:** can release-please 17.13.1, run from the command line, take a version through [the steps of a release](../../../conventions/releases.md#the-steps) without losing the notes that an agent wrote, and without making anything public before its step?

@vasapolrittideah allowed this prototype on 2026-12-30, beyond two [limits](../../../conventions/prototypes.md#the-limits): it uses a new private repository on GitHub, `wongchon-release-test`, and the npm package release-please 17.13.1, which runs with the token of `gh` on this computer.

| What is tried | If it works | If it does not |
|---|---|---|
| The agent sets the tag first, and the tool adds only the release on GitHub at the end | The order of the steps stays as it is | The agent makes the release with `gh`, and corrects the label by hand |
| Notes corrected in `CHANGELOG.md` and in the description after the last run reach the release unchanged | The agent may write the notes there | The text goes in the merged pull requests |
| A text in the description of a merged pull request replaces the subject of its commit, and survives another run | The agent may write the notes there | The notes are corrected after the last run |
| The tool reads its notes from a description that also has our sections and our closing line | Release pull requests keep our format | They need a format of their own |
| `feat`, `feat!` and `fix` below 1.0.0 give the number that [our table](../../../conventions/version-numbers.md#choosing-the-number) asks for, and a person can name another | The settings are fixed for every project | The agent always names the number |
| A version with only a `chore`, and a fix from a release branch | The tool also does these | The rules name them as cases without the tool |

**What came out:** the tool can take a version through the steps, and every row of the table worked except the last one. The results are in [release-tools.md](../../research/version-control/release-tools.md#what-we-observed).

- The agent can set the tag, and the tool adds the release at the end.
- Both places for the notes work. A correction after the last run is lost if the tool runs again. A block in the merged pull request stays, also if it is added after the merge.
- The tool reads its notes from a description that has our sections and our closing line.
- The numbers fit our table, and a person can name another.
- A version with only a `chore` works once every type is listed in the settings. A commit without a type never starts a release.
- A fix from a release branch works, but needs `make-latest: false` on that branch.

There is no code to link to. The prototype was a few commands in a temporary folder, with these settings in `release-please-config.json` of the test repository, and `{}` in `.release-please-manifest.json`:

```json
{
  "release-type": "simple",
  "bump-minor-pre-major": true,
  "include-component-in-tag": false,
  "pull-request-title-pattern": "chore: release${component} ${version}",
  "packages": {
    ".": { "initial-version": "0.1.0", "extra-files": [".claude-plugin/plugin.json"] }
  }
}
```

**What the result does not prove:** how it behaves with a registry such as npm, in a language other than `simple`, with a ruleset on `main`, or with many commits.

## Requirements

**What must always be true**

1. The rules name release-please, run from the command line, as the release tool of every project that releases versions, and link to the reasons.
2. The rules hold the settings that every project uses, and the commands for the pull request and for the release on GitHub.
3. The number follows the table in [version-numbers.md](../../../conventions/version-numbers.md#choosing-the-number), whatever the tool proposes.
4. The notes say what users have to do after a breaking change. `CHANGELOG.md` and the release on GitHub have the same text.
5. The agent closes the milestone, and [milestones.md](../../../conventions/milestones.md#at-a-release) says so.

**What must not happen**

6. Nothing is tagged or published before the yes to the release brief. Before it, the agent runs only `release-pr`.
7. The tool never makes the tag. The agent sets it after the five checks, and runs `github-release` only when the tag is there.
8. A vulnerability that is not public never gets a block, and no description mentions it.
9. No label is added by a person or an agent. The labels of the tool are the only ones.

**Which behaviour must not change**

10. One yes covers a release. The order stays: merge, five checks, tag, publishing, release on GitHub, milestone.
11. The check on descriptions still refuses what it refuses now, on every other branch.

**Edge cases and errors**

12. The rules say what the agent does if `main` moves before the merge, if a version holds only internal work, and if a change was taken out again.
13. They say when a release is made by hand and how: for a project or a version that the tool cannot do, for a fix to an older version, and after a release that stopped. The tool can go on afterwards.

## Design

| File | Change |
|---|---|
| `conventions/releases.md` | A new section on the tool with its settings and commands. The steps, Preparing, What the yes covers, The release on GitHub, Release notes, A fix to an older version and When something fails follow it. A new section says how to release by hand |
| `conventions/pull-requests.md` | The block: when to write one, its form, and its place between Verification and the closing line |
| `conventions/version-numbers.md` | What to do if the tool proposes another number |
| `conventions/milestones.md` | Why the agent closes the milestone and no workflow does |
| `conventions/labels.md`, `conventions/branches.md` | The labels and the branch of the tool. The branch may be replaced by the tool, as Renovate does with its own |
| `conventions/cloud-sessions.md`, `conventions/agent-workflow.md` | A cloud session does not prepare a release. The rows on releases name the tool |
| `scripts/check_description.py` with its tests, `COMMANDS.md` | The branch of the tool is skipped, if the answer is yes |
| `docs/decisions/0008-use-release-please-from-the-command-line.md` | The choice of the tool, how it runs, and who writes the notes, with the options that were not chosen |
| `docs/research/`, `GLOSSARY.md`, `ROADMAP.md` | The results of the trial, the new term, and Step 4.4. A note for Step 4.5 says what setup has to add |

The settings, in `release-please-config.json`. `.release-please-manifest.json` starts as `{}`:

```json
{
  "release-type": "simple",
  "bump-minor-pre-major": true,
  "include-component-in-tag": false,
  "pull-request-title-pattern": "chore: release${component} ${version}",
  "packages": {
    ".": { "initial-version": "0.1.0", "extra-files": [".claude-plugin/plugin.json"] }
  }
}
```

The block:

```text
BEGIN_COMMIT_OVERRIDE
feat!: rename the option `--json`

BREAKING CHANGE: The option `--json` is now `--format json`. Change it in your scripts.
END_COMMIT_OVERRIDE
```

## Risks

1. **The tool runs with a token that reaches every repository of the person.** A harmful version of the tool or of one of its 163 packages could use it. The version of the tool is fixed, but not those of its packages. The settings of the tool hold no token, and no workflow has one. To undo it, the person revokes the token.
2. **An agent runs `github-release` too early,** which makes a tag and a release at once. The rules put it after the tag. Only text prevents it until the hooks of Step 5.3.
3. **Google may stop maintaining the tool.** In 2025, a maintainer wrote that Google was moving away from it. Releasing by hand is described and needs nothing from the tool, so a project can stop using it at any time.
4. **A block has a mistake,** such as a missing last line, and the change is missing from the notes. The agent compares the text with the list of merged changes before the brief.
5. **The trial was small.** A registry, another kind of project and a ruleset on `main` were not tried. The trial project will test them.

A revert of the pull request brings the old rules back. Nothing is released with them yet.
