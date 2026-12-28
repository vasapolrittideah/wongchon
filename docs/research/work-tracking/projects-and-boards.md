# Projects and boards

GitHub has two kinds of board. A **project** belongs to an account and can cover several repositories. A **repository board** is a saved view of the issues in one repository.

## What the sources say

**Projects**

- An item in a project is the issue itself, not a copy. A change to the assignee in one place shows in the other.
- A project adds tables, boards, a timeline, charts and its own fields.
- Two workflows are on by default, and both set the status to Done. Adding new issues automatically is off, and so is syncing with the issue's own status.
- Adding issues automatically is limited to one workflow on the Free plan. It skips issues that already exist until they are updated.
- Copying a project keeps its views, fields and workflows, except the one that adds issues.
- `gh project` needs an extra token scope. Adding an issue and setting its status takes two commands. `GITHUB_TOKEN` in GitHub Actions cannot reach projects.
- The Claude Code documentation says that cloud sessions cannot reach them.

**Turning off projects in a repository**

- Linked projects are no longer available in the repository's Projects tab. They stay available on the account.
- We found nothing from GitHub on whether this affects repository boards, saved views or statuses, and no user who reports a problem.

**Who uses projects**

- Of 60 active repositories with 800 to 4,000 stars, two had a project that we could see. Of 35 others that we picked by hand, 11 had one.
- Some are kept current, such as those of immich and goose. lazygit's has had nothing new since 2023.
- Two small projects dropped their board. In one it was months out of date. In the other, cloud sessions could not read it, and it repeated what GitHub already shows.
- agent-skills and BMAD do not mention GitHub Projects.

**Repository boards**

- They have been in public preview since 23 November 2026. A saved view gets a board layout and can be grouped by issue status.
- Creating a shared view needs at least the triage role. A repository can have 25 views.
- A view keeps its name, filter, layout and grouping, and has its own address.
- Since 10 December 2026, a status column can be hidden from its `...` menu. We found nothing from GitHub on whether this is saved for everyone, or on what a visitor who is not signed in sees.
- All closed issues share the Done column.
- We found no way to create one with the API.
- Users complain that Done fills up with old work. One reports that new issues were missing from boards.

**Names and filters**

- `is:issue is:open` is documented. A relative date such as `closed:>@today-14d` works on a board, but is documented only for projects.
- In a repository owned by a person, a filter with `status:` can show an empty board to people who are not signed in.
- We found three public repository boards. Two are called "Ongoing issues" and one "Detailed Kanban View". None shows finished work.
- We found no advice from GitHub on names.

## What we observed

On 25 December 2026, [@vasapolrittideah](https://github.com/vasapolrittideah) created the board of this repository on the website, with the settings in [conventions/issues.md](../../../conventions/issues.md#board). [Issue 9](https://github.com/vasapolrittideah/wongchon/issues/9) was in the In progress column. Nobody had added it to the board.

On 27 December 2026, the public boards of refarch and refarch-templates loaded and were grouped by status, although `has_projects` is `false` in both repositories.

On the same day we turned off projects in this repository, which belongs to a personal account. Its board, created earlier, still loaded for a visitor who was not signed in. It showed all seven open issues in the columns that matched their statuses in the API.

Also on 27 December 2026, we compared the hidden Done column of [our board](https://github.com/vasapolrittideah/wongchon/issues/views/MDQ6VmlldzQ1MzMw):

- **Not signed in:** an agent saw all five columns: Backlog, Todo, In progress, In review and Done. The data in the page had `"hiddenGroups":[]`, so it did not list a hidden column.
- **Signed in:** @vasapolrittideah, who created the board, said that Done is hidden. No agent saw this.

The boards of refarch, refarch-templates and macromapper also showed Done and had the same empty list when an agent opened them without signing in. We do not know whether their owners hide it.

## Limits of the evidence

- Private projects and boards do not show, so the counts are too low by an unknown amount.
- The repositories were picked by hand, and three boards are too few to show a habit.
- The accounts from people who dropped a board are single stories from very small projects.
- Issue 9 existed before our board did. We have not yet watched an issue that is opened later appear on it.
- We have not tested projects from a cloud session. GitHub also has a REST API for project items, which the Claude Code documentation does not mention.
- We have not seen a new board created while projects are off, and do not know whether those of refarch and refarch-templates were.
- Only our board was compared signed in and not signed in, on one day, and the signed-in side is what @vasapolrittideah told us. We do not know why the two differ. GitHub may ignore the setting for visitors who are not signed in, or the column may be hidden only for @vasapolrittideah.
- We do not know what a signed-in person other than @vasapolrittideah sees.
- We found no measurement of what a board does for a small team.

## Sources

Read on 2026-12-25 by research subagents.

- GitHub on projects: [about projects](https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/about-projects), [built-in workflows](https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project/using-the-built-in-automations), [adding items automatically](https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project/adding-items-automatically), [copying](https://docs.github.com/en/issues/planning-and-tracking-with-projects/creating-projects/copying-an-existing-project), [using the API](https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project/using-the-api-to-manage-projects), [GitHub Actions](https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project/automating-projects-using-actions) and [REST API for items](https://docs.github.com/en/rest/projects/items)
- GitHub on [turning off projects in a repository](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/disabling-projects-in-a-repository), read on 2026-12-27
- GitHub on [hiding a status column](https://blog.github.com/changelog/2026-12-10-issue-statuses-and-repository-boards-public-preview-improvements-public-preview/), read on 2026-12-27. On the same day, a research subagent found nothing on who sees a hidden column in GitHub's documentation on issues or in the two discussions below
- GitHub on repository boards: [announcement](https://github.blog/changelog/2026-11-23-issue-statuses-and-repository-boards-are-in-public-preview/), [improvements in December](https://blog.github.com/changelog/2026-12-10-issue-statuses-and-repository-boards-public-preview-improvements-public-preview/), [saved views](https://github.blog/changelog/2026-06-25-saved-views-for-repository-issues-and-adjustable-row-heights-in-projects/), [limit of 25 views](https://github.com/orgs/community/discussions/200164), [feedback from users](https://github.com/orgs/community/discussions/212171) and [search filters](https://docs.github.com/en/search-github/searching-on-github/searching-issues-and-pull-requests)
- Claude Code: [cloud sessions](https://code.claude.com/docs/en/cloud-environments#github-proxy)
- Projects in use: [immich](https://github.com/orgs/immich-app/projects/21), [goose](https://github.com/orgs/aaif-goose/projects/1) and [lazygit](https://github.com/users/jesseduffield/projects/3)
- Dropped: [vernacular](https://github.com/drmrd/vernacular/pull/1293) and [ai-dev-process](https://github.com/nicoschmidt/ai-dev-process/issues/16)
- Repository boards in use: [refarch](https://github.com/it-at-m/refarch/issues/views/MDQ6VmlldzM5NTg2), [refarch-templates](https://github.com/it-at-m/refarch-templates/issues/views/MDQ6VmlldzM5NDcz) and [macromapper](https://github.com/VanillaIceCube/macromapper/issues/views/MDQ6VmlldzM0MDcx)
- Similar tools: [agent-skills](https://github.com/addyosmani/agent-skills) and [BMAD](https://github.com/bmad-code-org/BMAD-METHOD)

The statuses themselves are in [work-tracking/issue-status.md](issue-status.md).

## Used by

- The board and the rule against GitHub Projects in [conventions/issues.md](../../../conventions/issues.md#board)
- Turning off projects in [conventions/repository-settings.md](../../../conventions/repository-settings.md#general-settings)
- The note on the board for step 5.4 in [ROADMAP.md](../../../ROADMAP.md)
