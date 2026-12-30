# Milestones

What a GitHub milestone holds, what projects use milestones for, when an issue is added to one, and how they handle titles, descriptions, due dates and closing.

## What the sources say

**What a milestone holds**

- A milestone has a title, a description, a due date and a completion percentage. Only the title is required.
- An issue can be in one milestone, and a milestone belongs to one repository.
- Issues and pull requests both count. In six milestones we checked, the two added up to the total exactly.
- The milestone page shows the pull requests linked to an issue, even when they are not in the milestone.
- Since September 2025, a sub-issue takes its parent's milestone by default. Of 313 sub-issues in seven large repositories, 169 had the same milestone as the parent, 107 had another and 37 had none.
- We found nothing that closes a milestone by itself.

**Milestone or parent issue**

- We found no page from GitHub that compares the two, and no project with a rule on which of parent and sub-issues to add.
- GitHub's advice for Projects suggests sub-issues for breaking work down and milestones for showing a larger goal. It also says to keep a target date in one place only.

**What projects use them for**

- Of 12 repositories with milestones, 11 mainly used one per version. ripgrep used a theme.
- BMAD uses a milestone for an initiative, which is one product effort. agent-skills does not mention milestones.
- Milestones are often left open after a release, such as v0.26.0 in bat.
- Eclipse Che stopped using them because they were incomplete. Qubes OS now adds only issues that are chosen for a release.

**Issues or pull requests**

- swift-metrics adds the issue, and a pull request only if it has no issue. It never adds both.
- CoBlocks and an old version of Contour's rules add both.
- Recent milestones of datasette, llm and VS Code hold mostly issues. Those of Caddy, Vite and Gitea hold mostly pull requests.

**When it is added**

- swift-metrics adds the issue when its pull request is merged, and checks before a release that nothing which was closed recently is missing.
- react-admin sets the milestone of every pull request at the merge, so that anyone can see in which version a change was or will be published. It always has two open milestones, for the next version with fixes and the next one with features.
- Qubes OS adds an issue when it is chosen for a release, before the work.

**Due dates**

- GitHub marks a late milestone as overdue. We found no documentation of a reminder.
- Of the milestones closed since 2024, none had a date in Rust (39), Caddy (28) or Kubernetes (10). In Home Assistant, 197 of 209 did.
- VS Code closed 64 of 98 more than two days late, and Gitea 26 of 40. Home Assistant closed 25 of 196 late.

**Closing**

- In swift-metrics, xmldom, systemd and Core Lightning, a person closes the milestone from a checklist. In CoBlocks, closing it starts the release.
- GoReleaser can close one, and matches it to the tag by title. We found no such feature in release-please, semantic-release or changesets.
- swift-metrics moves open issues to the next milestone before closing. Jupyter and CoBlocks finish them or move them. Contour's old rules let only the most important issues block a release.
- GitHub allows closing with open issues. Rust did so for 1.100.0.

**Titles**

- Of 17 repositories, six used exactly the Git tag as the title and two almost always did. Only datasette and llm added a product name or theme.
- Users report that GitHub refuses a title that is already used, even by a closed milestone.
- Renaming keeps the issues. We saw this in datasette.
- `--milestone` in `gh` needs the whole title and ignores case. `gh issue list` gives an empty list, not an error, for a title that does not exist. It reads a whole number as the milestone's number.
- Semantic Versioning says that `v1.2.3` is not itself a version, but that the prefix is common in tag names.
- PMD keeps a milestone called `next` and renames it at release.

**Descriptions**

- Of 251 recent milestones in 17 repositories, 205 had none. Six gave a goal or theme in one or two sentences.
- The milestone page renders Markdown, but the list of milestones shows it as raw text. The sidebar of an issue does not show the description.
- `gh issue view --json milestone` returns it.
- Descriptions go stale. Kubernetes v1.38 still said it was in progress nine days after its release.

## Limits of the evidence

- The repositories were picked by hand, so the counts do not show how common a practice is.
- The figures on late milestones show when each was closed, not when the version was released.
- We found no direct evidence that due dates, or milestones themselves, help a team.
- We found no project that lets an AI agent close its milestones. That step is our own.
- We found no policy for a planned version whose number changes. swift-metrics only says that the next milestone can be `1.3.0` instead of `1.2.4` if necessary.
- We found no study that compares adding an issue before the work with adding it at the merge.
- The missing feature in three release tools comes from searching their code, which can miss files.
- GitHub's documentation does not say that titles must be unique, or how long one can be.
- The commands that create, rename and close a milestone come from the documentation. We have not run them.
- We have not tested whether `gh issue create --parent` passes on the parent's milestone.

## Sources

Read on 2026-12-25 by a research subagent. The pages of swift-metrics and react-admin on when an issue is added were read on 2026-12-30.

- GitHub: [about milestones](https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/about-milestones), [creating and editing them](https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/creating-and-editing-milestones-for-issues-and-pull-requests), [REST API](https://docs.github.com/en/rest/issues/milestones), [sub-issues and the parent's milestone](https://github.blog/changelog/2025-09-11-a-rest-api-for-github-projects-sub-issues-improvements-and-more/) and [advice for Projects](https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/best-practices-for-projects)
- `gh`: [request for a milestone command](https://github.com/cli/cli/issues/1200), [closed milestones are not found](https://github.com/cli/cli/issues/5305) and [how titles are matched](https://github.com/cli/cli/blob/trunk/api/queries_repo.go)
- Release rules: [swift-metrics](https://github.com/apple/swift-metrics/blob/main/RELEASING.md), [CoBlocks](https://github.com/godaddy-wordpress/coblocks/blob/master/.github/RELEASE.md), [Contour](https://projectcontour.io/docs/v1.8.1/github), [Jupyter](https://docs.jupyter.org/en/latest/contributing/dev-contributions/releasing.html), [react-admin](https://marmelab.com/blog/2023/10/26/milestones.html), [xmldom](https://github.com/xmldom/xmldom/blob/master/docs/RELEASE.md), [systemd](https://github.com/systemd/systemd/blob/main/docs/RELEASE.md) and [Core Lightning](https://github.com/ElementsProject/lightning/blob/master/doc/contribute-to-core-lightning/release-checklist.md)
- Stopped or narrowed: [Eclipse Che](https://www.eclipse.org/lists/che-dev/msg04475.html) and [Qubes OS](https://groups.google.com/g/qubes-devel/c/y_D6AZPbbFI)
- Milestones we counted: [datasette](https://github.com/simonw/datasette/milestones?state=closed), [llm](https://github.com/simonw/llm/milestones?state=closed), [bat](https://github.com/sharkdp/bat/milestones), [ripgrep](https://github.com/BurntSushi/ripgrep/milestones), [Caddy](https://github.com/caddyserver/caddy/milestones?state=closed), [Vite](https://github.com/vitejs/vite/milestones?state=closed), [Gitea](https://github.com/go-gitea/gitea/milestones?state=closed), [VS Code](https://github.com/microsoft/vscode/milestones?state=closed), [Home Assistant](https://github.com/home-assistant/core/milestones?state=closed), [Rust](https://github.com/rust-lang/rust/milestones?state=closed) and [Kubernetes](https://github.com/kubernetes/kubernetes/milestones)
- Titles: [Semantic Versioning](https://semver.org/), [PMD](https://github.com/pmd/pmd-github-action/issues/3), and reports that a title must be unique from [github-issues-import](https://github.com/IQAndreas/github-issues-import/pull/40) and [troupe-run](https://github.com/troupe-run/infrastructure/issues/129)
- Release tools: [GoReleaser](https://goreleaser.com/customization/milestone/) and [a request to release-please](https://github.com/googleapis/release-please/issues/1077)
- Similar tools: [BMAD](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/reference/map-your-tracker.md) and [agent-skills](https://github.com/addyosmani/agent-skills)

## Used by

- The milestone rules in [conventions/milestones.md](../../../conventions/milestones.md)
- The notes on milestones for step 4.4 in [ROADMAP.md](../../../ROADMAP.md)
