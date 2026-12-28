# Labels

How projects name and use labels on issues and pull requests, what GitHub does with labels, and how to keep them in a file.

## What the sources say

**Kind of work**

- Kubernetes marks the kind with labels such as `kind/bug` and `kind/feature`. Of its 50 latest issues, 45 had one. A bot requires a kind on pull requests, but not on issues.
- Angular rarely marks the kind. It treats every issue as a bug unless a label says otherwise.
- Bug and feature appear almost everywhere. Projects split the remaining work differently: cleanup and documentation (Kubernetes), maintenance (targets), chore (Grafana) or task (odo).
- odo and GitLab state that an issue has exactly one kind.
- Kubernetes uses one set of kinds for issues and pull requests. OpenHands uses two, so a bug is `bug` on an issue and `type: fix` on a pull request.

GitHub's own field for the kind of work is in [work-tracking/issue-types.md](issue-types.md).

**Labels on pull requests**

- We found no GitHub feature that copies labels from an issue to its pull request. The `label:` filter on pull requests reads only their own labels.
- GitHub's automatic release notes cannot group by title or by issue label. A pull request that matches no group can be missing from the notes.
- release-please and semantic-release read commits. Release Drafter can read labels or titles.
- Kubernetes requires a kind on pull requests. OpenHands sets a label from the title. Vite adds one by hand. git-cliff and cocogitto use Conventional Commits titles and no labels.
- Where an issue and its pull request each had one kind, the two differed in 21 of 195 pairs in Kubernetes and 16 of 68 in containerd.

**Names**

- Prefixes in use include `kind/bug` (Kubernetes, containerd), `type/bug` (Grafana), `type: bug` (targets) and `C-bug` (Rust). claude-code and codex use plain `bug`, and both have labels with overlapping meanings.
- In our test, `gh issue list --search` found nothing for a label with a space unless the name was in quotes.
- `gh issue list --label` gives no error for a label that does not exist.

**Other groups**

- In the latest 60 issues of nine projects, area or topic labels were rarely used, and only beads used priority labels heavily.
- Kubernetes uses labels for ownership to send work to the right team.
- Matt Pocock's projects use `ready-for-agent` for an issue that is specified well enough for an agent to work on alone.
- GitHub has its own Priority field, managed for the whole account, and `gh` has no option to set it. Its issue statuses are in public preview.

**GitHub's behaviour**

- A new repository gets ten default labels, which can be edited or deleted. Deleting a label removes it from issues and pull requests.
- One list of labels serves the issues, pull requests and discussions of a repository.
- `good first issue` fills the repository's contribute page. We found no feature tied to the other nine.
- An issue can be closed as completed, not planned or duplicate.
- GitHub's automatic release notes group changes by pull request labels, not issue labels.
- Nothing we read describes a built-in way to require a label or to allow only one from a group.
- `gh issue create` fails before creating the issue if a label does not exist.

**Keeping labels in a file**

- We found no way for GitHub to read labels from a file in the repository. `gh` cannot import them either, and a request for it was closed.
- `gh label create --force` creates a label, or updates the colour and description of an existing one. It never deletes. If no colour is given, it picks a random one.
- `gh label clone` copies every label from another repository and never deletes.
- Several projects use a short script that reads a file and calls `gh label create --force`.
- Of six ready-made tools, four delete labels that are not in the file unless told otherwise.
- Most tools share the fields `name`, `color` and `description`. GitHub's API wants a colour without `#` and a description of at most 100 characters.

## Limits of the evidence

- We found no study that compares label names, or the number of kinds.
- Some of the differences between issue and pull request kinds may be deliberate. We cannot tell which.
- The usage counts are small samples of recent issues from projects we picked by hand. Labels that were removed again do not show.
- We found no measurement of what a project loses without area, priority or agent labels.
- GitHub's page does not say what happens to old issues when a label is renamed. Test this before renaming labels in a project that already has issues.
- The behaviour of `gh issue create`, the random colour and the tools' defaults were read from source or documentation, not tested.

## Sources

Read on 2026-12-24 and 2026-12-25 by research subagents.

- Kubernetes: [label definitions](https://github.com/kubernetes/test-infra/blob/master/label_sync/labels.yaml), [bot settings](https://github.com/kubernetes/test-infra/blob/master/config/prow/plugins.yaml) and [issue triage](https://github.com/kubernetes/community/blob/master/contributors/guide/issue-triage.md)
- Angular: [triage and labelling](https://github.com/angular/angular/blob/main/contributing-docs/triage-and-labelling.md)
- One kind per issue: [odo](https://github.com/redhat-developer/odo/wiki/Issues:-Labeling-guideline), now archived, and [GitLab](https://docs.gitlab.com/development/labels/)
- Label lists: [targets](https://github.com/ropensci/targets/labels), [Grafana](https://github.com/grafana/grafana/labels), [containerd](https://github.com/containerd/containerd/labels), [Rust](https://github.com/rust-lang/rust/labels), [OpenHands](https://github.com/OpenHands/OpenHands/labels), [claude-code](https://github.com/anthropics/claude-code/labels) and [codex](https://github.com/openai/codex/labels)
- Other groups: [beads](https://github.com/gastownhall/beads/blob/main/CONTRIBUTING.md) and [Matt Pocock's triage skill](https://github.com/mattpocock/skills/blob/main/skills/engineering/triage/SKILL.md)
- GitHub on labels: [managing labels](https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/managing-labels), [labels for contributors](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/encouraging-helpful-contributions-to-your-project-with-labels) and [automatic release notes](https://docs.github.com/en/repositories/releasing-projects-on-github/automatically-generated-release-notes)
- GitHub on issues: [closing an issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/administering-issues/closing-an-issue), [issue fields](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/managing-issue-fields) and [issue statuses](https://docs.github.com/en/issues/tracking-your-work-with-issues/learning-about-issues/about-issue-statuses)
- Labels on pull requests: [searching](https://docs.github.com/en/search-github/searching-on-github/searching-issues-and-pull-requests), [request to copy issue labels](https://github.com/actions/labeler/issues/139), [notes that miss an unlabelled pull request](https://github.com/ndugram/fasthttp/releases/tag/v1.3.39) and [OpenHands' label from the title](https://github.com/OpenHands/release-actions/blob/main/.github/workflows/pr-title.yml)
- Release tools: [release-please](https://github.com/googleapis/release-please/blob/main/docs/customizing.md), [semantic-release](https://github.com/semantic-release/semantic-release) and [Release Drafter](https://github.com/release-drafter/release-drafter)
- Labels in a file: [gh label create](https://cli.github.com/manual/gh_label_create), [gh label clone](https://cli.github.com/manual/gh_label_clone), [closed request for import](https://github.com/cli/cli/issues/9180), [GitHub's label API](https://docs.github.com/en/rest/issues/labels) and [a script that reads JSON](https://github.com/Balexda/SmithyCLI/blob/main/scripts/sync-labels.sh)
- Tools that sync labels: [github-label-sync](https://www.npmjs.com/package/github-label-sync), [EndBug](https://github.com/EndBug/label-sync), [micnncim](https://github.com/micnncim/action-label-syncer), [crazy-max](https://github.com/crazy-max/ghaction-github-labeler), [repository-settings](https://github.com/repository-settings/app) and [Kubernetes label_sync](https://github.com/kubernetes/test-infra/tree/master/label_sync)
- `gh`: [source of the create command](https://github.com/cli/cli/blob/trunk/pkg/cmd/issue/create/create.go) and [request to set issue fields](https://github.com/cli/cli/issues/13948)

## Used by

- The label rules in [conventions/labels.md](../../../conventions/labels.md)
- The notes for steps 4.4 and 5.3 and for Phase 8 in [ROADMAP.md](../../../ROADMAP.md)
