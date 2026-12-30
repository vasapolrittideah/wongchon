# Choose a tool that prepares a release

This is the spec for [issue #232](https://github.com/vasapolrittideah/wongchon/issues/232). It is not finished: Requirements, Design and Risks follow after the answers.

## To confirm

1. **Where do the notes that an agent writes go, so that the tool does not replace them?** The [prototype](#what-a-prototype-showed) showed that two ways work. If the choice is wrong, notes are lost or people read a list of commits.
   - Proposed: the agent corrects `CHANGELOG.md` and the description of the release pull request after the last run. The text is then the same in both places and in our order. Another run deletes it, so the agent keeps a copy.
   - Otherwise: the agent writes the text in the descriptions of the merged pull requests that made the changes. It survives another run, but the layout is that of the tool, and a breaking change is listed twice.
2. **Who closes the milestone?** release-please [does not](../../research/version-control/release-tools.md#what-the-sources-say). Proposed: the agent, as now. A workflow could start only at the release on GitHub, and in a project where that release starts the publishing, it would close the milestone too early.
3. **What does a project do if release-please does not work for it?** Proposed: the agent does the same steps by hand with `git` and `gh`. The prototype showed that this is needed in every project for one case, a version that holds only a commit without a type, and that the tool goes on from such a release.
4. **What does our check on descriptions do with the pull request of release-please?** The notes have to be in the description, but [check_description.py](../../../scripts/check_description.py) refuses their headings and bullets. On 2026-12-30 we ran it on such a text, and it failed for these two reasons. This depends on the first question.

## What a person decided

- **Which tool prepares a release?** release-please, run from the command line and not as a GitHub action. Its labels and the name of its branch are accepted. Not chosen: no tool, with an agent that uses `git` and `gh`, and git-cliff, which only proposes the number and a draft. Decided by @vasapolrittideah on 2026-12-30.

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
- Both places for the notes work. A correction after the last run is lost if the tool runs again.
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
