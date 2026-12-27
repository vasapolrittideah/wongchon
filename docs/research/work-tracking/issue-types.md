# Issue types

What GitHub's issue types are, how to set and search for them, and how projects use them instead of labels or beside them.

## What the sources say

**What they are**

- GitHub gives an account three issue types: Task, Bug and Feature. An issue holds one type at most.
- They have been available to personal accounts since 11 November 2026. GitHub Enterprise Server has them from version 3.18.
- They are managed for the whole account, up to 25. The defaults can be edited, disabled or deleted. We found no way to change them for one repository.
- Pull requests have no type.

**Setting a type**

- A Markdown template can set one with `type:` in its front matter.
- `gh issue create --type` creates the issue first and sets the type afterwards. If the type does not exist or the person lacks permission, the command fails but the issue remains. A label that does not exist stops the command before anything is created.
- When a template names a type that does not exist, the issue has no type. We saw no error.
- Through the REST API, a type set by someone without push access is dropped without an error.

**Using a type**

- Search accepts `type:Bug`, and `gh issue list` has `--type`. Projects, the APIs, webhooks and GitHub Actions support types too.
- `gh issue list --type` gives no error for a type that does not exist.

**Projects**

- Of 98 mostly large repositories, 14 had a type on at least half of their latest 60 issues, and 64 had none.
- Zed, Nuxt and OpenEnroth moved from labels to types. Electron and Camunda use both.
- Python turned types off for its whole organisation, because they repeated its labels. Avogadro stayed with labels.
- After moving, projects still use labels for the area, the platform, missing information, priority or work that is ready for an agent.

## Limits of the evidence

- The repositories were picked by hand, so the counts do not show how common types are.
- We found no project that moved to types and went back, but the search was shallow.
- That `gh` creates the issue before it sets the type was read from source and bug reports, not tested.
- We found no limit by GitHub plan, but no page rules one out.
- We have not confirmed that types work for repositories owned by a person on GitHub Enterprise Server.

## Sources

Read on 2026-12-25 by research subagents. We checked the three types of this repository with a query on the same day.

- GitHub: [managing issue types](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/managing-issue-types-in-an-organization), [types for personal accounts](https://github.blog/changelog/2026-11-11-issue-types-and-fields-are-available-for-personal-accounts/), [Enterprise Server 3.18](https://github.blog/changelog/2025-10-14-github-enterprise-server-3-18-is-now-generally-available), [configuring templates](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/configuring-issue-templates-for-your-repository), [REST API for issues](https://docs.github.com/en/rest/issues/issues) and [searching issues](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/filtering-and-searching-issues-and-pull-requests)
- `gh`: [source of the create command](https://github.com/cli/cli/blob/v2.108.0/pkg/cmd/issue/create/create.go), [duplicates after an error](https://github.com/cli/cli/issues/14703) and [permission error after creation](https://github.com/cli/cli/issues/13804)
- Moved to types: [Zed](https://github.com/zed-industries/zed/labels), [Nuxt](https://github.com/nuxt/nuxt/labels) and [OpenEnroth](https://github.com/OpenEnroth/OpenEnroth/pull/3075)
- Declined: [Python](https://discuss.python.org/t/github-issue-types-should-we-use-them/79440) and [Avogadro](https://discuss.avogadro.cc/t/github-issue-types-vs-labels/7003)
- Templates that set a type: [goose](https://github.com/aaif-goose/goose/tree/main/.github/ISSUE_TEMPLATE), and [EvoScientist](https://github.com/EvoScientist/EvoScientist/blob/main/.github/ISSUE_TEMPLATE/documentation.md), which names one that does not exist

## Used by

- The issue type rules in [conventions/issues.md](../../../conventions/issues.md)
- The templates in [.github/ISSUE_TEMPLATE/](../../../.github/ISSUE_TEMPLATE/)
- The note on issue types for step 4.5 in [ROADMAP.md](../../../ROADMAP.md)
