# Milestones

A milestone shows which issues go into one version, and how many of them are left.

- Every version that is planned for release has exactly one milestone.
- Do not use a milestone for anything else, such as a phase, a theme or a backlog.

A project that has no version planned has no milestones.

## Format

| Field | What to write | Example |
|---|---|---|
| Title | Exactly the same text as the version's Git tag | `v1.2.0` |
| Description | One plain sentence with the goal: what people can do, or what is better, once the version is out | `Customers can reset their own password.` |
| Due date | Nothing | |

- If a version only fixes bugs, name the version it fixes: `Bug fixes for v1.2.0.`
- If the version number changes, rename the milestone. Do not make a new one. [What is merged](version-numbers.md#what-is-merged-leads) decides the number.
- Do not put a status, a date, a list of issues or a changelog in the description. Do not use Markdown in it, because the list of milestones shows it as raw text.

## What goes in it

A person chooses the version of an issue, when a version is planned or at any time later. The agent may propose one, but does not ask each time it opens an issue. An issue without a version has no milestone.

Add an issue only if it has a pull request of its own:

- **Work with one pull request:** the issue.
- **[Work with sub-issues](issues.md#parent-issues-and-sub-issues):** each sub-issue, never the parent. The sub-issues can then go into different versions.
- **Pull requests:** never. GitHub counts a pull request as a separate item, so the work would count twice.

```bash
gh issue edit 42 --milestone "v1.2.0"
```

**What is merged goes out with the next version,** whether or not someone planned it. After a merge, the agent adds the issue to the milestone of the next version from `main`, if it has no milestone or one for a later version. It does this in the [clean-up](merging.md#cleaning-up), and tells the person if it moved the issue from a later version. From the merge of the pull request of a [release](releases.md), its milestone takes no more issues, and the next version is the one after it. If that release stops before its tag, its milestone takes issues again. If no version is planned, it leaves the issue as it is. An issue can be in only one milestone, so a fix that also goes into an older version stays in the milestone of the older one.

## At a release

These are the steps for the milestone. All steps of a release are in [releases.md](releases.md#the-steps).

1. **Before the release, compare the milestone with what the version will hold:** everything merged since the [last version](version-numbers.md#choosing-the-number), or the fixes on the [release branch](releases.md#a-fix-to-an-older-version) of an older one. Add each issue that has no milestone or one for a later version. Take the milestone away from an issue whose change was taken out again, and tell the person. Then check that the title still has [the right number](version-numbers.md#choosing-the-number). If not, [rename the milestone](version-numbers.md#what-is-merged-leads) before the next step, because the next version may need the old title.
2. **Then move every issue that is still open** to the milestone of the next version. Create that milestone if it does not exist. The agent lists these issues in the [release brief](releases.md#the-release-brief). If one of them must be [done](merging.md#done) first, such as the revert after a [rollback](rollbacks.md#after-a-rollback), it stays and the release waits.
3. **After the version is [published](releases.md#publishing-and-checking),** the agent closes the milestone straight away. The [yes to the release](releases.md#what-the-yes-covers) covers this, so it does not ask again.

## Commands

`gh` has no command for milestones, so use the API. Titles must be unique, and closed milestones seem to count too, so look at all of them first:

```bash
gh api --paginate 'repos/{owner}/{repo}/milestones?state=all' --jq '.[] | [.number, .state, .title] | @tsv'
```

Create one:

```bash
gh api 'repos/{owner}/{repo}/milestones' -f title="v1.2.0" -f description="Customers can reset their own password."
```

Close one, using the number from the list and not the title:

```bash
gh api -X PATCH 'repos/{owner}/{repo}/milestones/3' -f state=closed
```

To rename one, send `-f title="v2.0.0"` instead of the state.

When you list the issues of a milestone, type its whole title. `gh issue list --milestone` shows an empty list for a title that does not exist, which looks as if no work is left.

**Why:** one meaning for every milestone lets anyone see what a version still needs, without repeating the status in a roadmap. Small teams release when the work is ready, so a due date would mostly be wrong. The goal is the one thing that the issues themselves do not say, and it helps to decide whether a new issue belongs in the version. A person chooses the issues, because that decides what the version is for. The agent adds what was merged without a plan, because the milestone would otherwise not show everything that the version holds. We found no study that compares the two ways, and the cost is one more step after each merge. The agent closes the milestone because the [release tool](releases.md#the-release-tool) cannot. A workflow could start only at the release on GitHub, which in some projects comes before people can get the version. See [work-tracking/milestones.md](../docs/research/work-tracking/milestones.md) and [version-control/release-tools.md](../docs/research/version-control/release-tools.md).
