# Choose a tool that prepares a release

This is the spec for [issue #232](https://github.com/vasapolrittideah/wongchon/issues/232). It is not finished: Requirements, Design and Risks follow after the prototype.

## To confirm

1. **May the prototype run in a new private repository on GitHub?** It goes beyond two [limits of a prototype](../../../conventions/prototypes.md#the-limits), because it uses GitHub and a package that this project does not have. The [question that it answers](#what-a-prototype-showed) needs real pull requests, tags and releases. Without it, the rules would rest on reading code, and the issue asks for a trial.
2. **Where do the notes that an agent writes go, so that the tool does not replace them?** Either the agent corrects `CHANGELOG.md` and the description of the pull request after the last run, or it writes the text in the descriptions of the merged pull requests that made the changes. The prototype tries both.
3. **What does our check on descriptions do with the pull request of release-please?** The notes have to be in the description, but [check_description.py](../../../scripts/check_description.py) refuses their headings and bullets. On 2026-12-30 we ran it on such a text, and it failed for these two reasons.
4. **Who closes the milestone?** release-please [does not](../../research/version-control/release-tools.md#what-the-sources-say).
5. **What does a project do if release-please does not work for it?**

## What a person decided

- **Which tool prepares a release?** release-please, run from the command line and not as a GitHub action. Its labels and the name of its branch are accepted. Not chosen: no tool, with an agent that uses `git` and `gh`, and git-cliff, which only proposes the number and a draft. Decided by @vasapolrittideah on 2026-12-30.

## What a prototype showed

**The question:** can release-please 17.13.1, run from the command line, take a version through [the steps of a release](../../../conventions/releases.md#the-steps) without losing the notes that an agent wrote, and without making anything public before its step?

| What is tried | If it works | If it does not |
|---|---|---|
| The agent sets the tag first, and the tool adds only the release on GitHub at the end | The order of the steps stays as it is | The agent makes the release with `gh`, and corrects the label by hand |
| Notes corrected in `CHANGELOG.md` and in the description after the last run reach the release unchanged | The agent may write the notes there | The text goes in the merged pull requests |
| A text in the description of a merged pull request replaces the subject of its commit, and survives another run | The agent may write the notes there | The notes are corrected after the last run |
| The tool reads its notes from a description that also has our sections and our closing line | Release pull requests keep our format | They need a format of their own |
| `feat`, `feat!` and `fix` below 1.0.0 give the number that [our table](../../../conventions/version-numbers.md#choosing-the-number) asks for, and a person can name another | The settings are fixed for every project | The agent always names the number |
| A version with only a `chore`, and a fix from a release branch | The tool also does these | The rules name them as cases without the tool |
