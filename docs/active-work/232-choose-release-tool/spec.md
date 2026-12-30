# Choose a tool that prepares a release

This is the spec for [issue #232](https://github.com/vasapolrittideah/wongchon/issues/232). It is not finished: Requirements, Design and Risks follow after the answers.

## To confirm

1. **What does our check on descriptions do with the pull request of release-please?** The notes have to be in the description, but [check_description.py](../../../scripts/check_description.py) refuses their headings and bullets. On 2026-12-30 we ran it on such a text, and it failed for these two reasons.

## What a person decided

- **Which tool prepares a release?** release-please, run from the command line and not as a GitHub action. Its labels and the name of its branch are accepted. Not chosen: no tool, with an agent that uses `git` and `gh`, and git-cliff, which only proposes the number and a draft. Decided by @vasapolrittideah on 2026-12-30.
- **Who writes `CHANGELOG.md`?** The tool. Where the subject of a commit does not tell users enough, the agent writes the text in the description of the merged pull request that made the change. Internal work, such as a `chore`, stays hidden. Not chosen: an agent that rewrites the notes after the last run, and notes from the subjects alone. Decided by @vasapolrittideah on 2026-12-30.
- **Who closes the milestone?** The agent, as before. Not chosen: a workflow that starts at the release on GitHub. Decided by @vasapolrittideah on 2026-12-30.
- **What happens when the tool does not work for a project or a version?** The agent does the same steps by hand with `git` and `gh`. Not chosen: asking each time. Decided by @vasapolrittideah on 2026-12-30.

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
