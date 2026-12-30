# Labels

We do not use labels for now, apart from two that [release-please](releases.md#the-release-tool) sets on the pull request of a release: `autorelease: pending`, and `autorelease: tagged` once the version has a release on GitHub. The tool finds its pull request by them. Never set them yourself. Take one away only [after a release that stopped](releases.md#releasing-by-hand).

- **Issue:** its [type](issues.md#type) shows what sort of work it is.
- **Pull request:** the [commit type](commits.md#type) in its title shows the same, so it needs no label.
- **Work size and risk level:** two [lines in the issue](issues.md#work-size) say them, with the reasons.

Do not add a label without agreement. The [roadmap](../ROADMAP.md) lists the steps that will consider one. Write a new label as `group/name`, in lowercase and without spaces, and join words with a hyphen.

Never delete a label without asking, because deleting it also removes it from old issues and pull requests.

## Instead of GitHub's default labels

We do not use the labels that GitHub adds to a new repository. Do this instead:

| Default label | What to do |
|---|---|
| `bug` | Use the issue type `Bug` |
| `enhancement` | Use the issue type `Feature` |
| `documentation` | Use the issue type `Task` |
| `duplicate` | Close the issue as a duplicate and name the original: `gh issue close 123 --duplicate-of 456` |
| `wontfix`, `invalid` | Close the issue as not planned and say why: `gh issue close 123 --reason "not planned" --comment "..."`. If the work had started, follow the rules for [cancelled work](cancelled-work.md) |
| `question` | Ask in a comment |
| `accessibility`, `good first issue`, `help wanted` | Nothing for now |

**Why:** GitHub's issue types already hold the three values we need. A label with the same meaning would be a second copy that can disagree with the first. The labels of the release tool are the exception because it does not work without them. See [work-tracking/labels.md](../docs/research/work-tracking/labels.md) and [version-control/release-tools.md](../docs/research/version-control/release-tools.md).
