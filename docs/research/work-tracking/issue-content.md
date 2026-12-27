# Issue content

What to write in an issue: its content, template, title and size, the links between issues, and when an issue is required.

## What the sources say

**Content**

- GitHub, Anthropic and OpenAI give similar advice for coding agents: describe the problem clearly and say what done looks like.
- In a study of 3,180 Copilot pull requests, issues that were self-contained or well scoped had merge rates about 16 points higher. Shorter descriptions did better.
- Developers need steps to reproduce most in a bug report. Fields such as version and operating system matter less.
- agent-skills and Matt Pocock's skills both write acceptance criteria as a checklist. Pocock's ticket has what to build, acceptance criteria and blocked by. His brief for agents adds out of scope.

**Templates**

- GitHub offers Markdown templates and YAML forms. Forms can require fields but are still in public preview.
- `gh issue create` skips both when it is given a body, and its `--template` option reads Markdown only.
- A template's `name` must be longer than three characters. Templates are listed by file name, and a number in front sets the order.
- At least six of the eight projects we looked at use forms. Their templates mostly serve reports from outside contributors.

**Titles**

- Mozilla wants a bug title to state the problem, not the solution. GitLab wants a task title to describe the work.
- In recent issues from uv, Kubernetes and cli/cli, no bug title was a command, while most feature titles were.
- claude-code, spec-kit and BMAD add a kind prefix through their templates. uv and Kubernetes rarely use one.
- Mozilla suggests fewer than 60 characters, without a reason for that number. The Copilot study found higher merge rates as titles grew to about 20 words.
- GitHub refuses an issue title of more than 256 characters, according to the error message quoted in two projects' issues.
- GitHub, GitLab and Apache advise on issue titles without giving a number.
- In a study of 21,116 issues from scientific workflow projects, the length of the title made a negligible difference to whether an issue was closed.
- Tim Pope's 50 characters for a commit subject come from Git tools that shorten it, and his 72 is the line width of the body in a terminal. He writes about commits, not issue titles.

**Size and links between issues**

- agent-skills splits a task that needs more than one session, has more than three criteria, touches several subsystems or has "and" in its title.
- Pocock sizes a ticket to one context window. BMAD sizes a story to one capability, and maps larger work to a parent issue with sub-issues.
- GitHub has sub-issues and a Blocked by relationship, and `gh` can set both. `gh` creates the issue before it links it, so a failed command can leave an issue behind. Both links also work in a free private repository, as [our test](../repository-settings/github-free-private-repositories.md#what-we-observed) shows.

**When an issue is required**

- gemini-cli closes pull requests that have no issue. goose makes exceptions for dependency updates, releases and urgent security fixes. BMAD accepts small fixes without one.

## What we observed

On 2026-12-26 we reviewed the titles of issues #15 to #22 in this repository, which an agent had written from a plan in the chat. We renamed all eight. Some needed the plan to make sense, such as `Run the checks in GitHub Actions`. Others sounded like a single action although the work sets up something lasting, such as `Scan for secrets with betterleaks`. One, `Check the format of Markdown and configuration files`, left out that the work also finds other mistakes. The agent had read the title rule, but nothing told it to check the result.

On 2026-12-26 we also looked at long titles on GitHub's website, signed out. The default issue list and a project board showed titles of 120 to 200 characters in full. The compact issue list cut three titles after about 80 characters, in a window 1,440 pixels wide.

## Limits of the evidence

- The vendors' advice for agents comes without data.
- Our own observation covers eight titles by one agent. The check for unclear titles comes from it, and we have not tested whether the check helps.
- The Copilot study shows correlation only, covers one agent, and used a language model to score the issues.
- Studies of whether templates speed up fixing issues disagree. We read only the abstract of one of them.
- Rules on when an issue is required mostly manage outside contributors. We found nothing about a small team's own work.
- The counts of titles come from 40 recent issues per project and one reader's judgement.
- We found no study of title prefixes, or of the best size for an issue.
- We found no study that links the length of a title alone to how fast an issue is resolved. No source gives a strong reason for one exact length.
- We did not find the limit of 256 characters in GitHub's documentation. We did not test how long titles look in notifications, email or the mobile app.
- The study of 21,116 issues is a preprint and covers one field.
- GitHub's pages disagree on whether forms can require fields in private repositories.

## Sources

Read on 2026-12-24 by research subagents. The sources on the length of titles were read on 2026-12-26.

- GitHub on templates: [about templates](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/about-issue-and-pull-request-templates), [configuring templates](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/configuring-issue-templates-for-your-repository), [issue forms](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-issue-forms), [form schema](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-githubs-form-schema) and [required fields in private repositories](https://github.com/orgs/community/discussions/148713)
- GitHub on issues: [sub-issues](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/adding-sub-issues) and [dependencies](https://github.blog/changelog/2025-08-21-dependencies-on-issues/)
- `gh`: [source of the create command](https://github.com/cli/cli/blob/v2.108.0/pkg/cmd/issue/create/create.go), [Markdown only for `--template`](https://github.com/cli/cli/issues/11681) and [duplicates after an error](https://github.com/cli/cli/issues/14703)
- Advice for agents: [GitHub Copilot](https://docs.github.com/en/copilot/tutorials/cloud-agent/get-the-best-results), [Anthropic](https://code.claude.com/docs/en/best-practices) and [OpenAI](https://learn.chatgpt.com/docs/learn/best-practices.md)
- Studies: [issues and Copilot pull requests](https://arxiv.org/html/2512.21426), [What makes a good bug report](https://thomas-zimmermann.com/publications/files/zimmermann-tse-2010.pdf), and on templates [Li et al.](https://yuyue.github.io/res/paper/template-TSE2022.pdf) and [Sülün et al.](https://repository.bilkent.edu.tr/items/a0c0b7c6-621e-4ca8-b17f-2843dfa072bf)
- Titles: [Mozilla](https://bugzilla.mozilla.org/page.cgi?id=bug-writing.html) and [GitLab](https://handbook.gitlab.com/handbook/marketing/project-management-guidelines/issues/)
- Length of titles: [Mozilla](https://bugzilla.mozilla.org/page.cgi?id=bug-writing.html), [GitHub](https://docs.github.com/en/issues/tracking-your-work-with-issues/learning-about-issues/quickstart), [GitLab](https://handbook.gitlab.com/handbook/marketing/project-management-guidelines/issues/), [Apache](https://infra.apache.org/jira-guidelines.html), [issues in scientific workflow projects](https://arxiv.org/html/2512.18852v2), [Tim Pope on commit messages](https://tbaggery.com/2008/04/19/a-note-about-git-commit-messages.html), and the 256-character error in [larch](https://github.com/zhupanov/larch/issues/5782) and [torque](https://github.com/runtorque/torque/issues/1136)
- agent-skills: [planning and task breakdown](https://github.com/addyosmani/agent-skills/blob/main/skills/planning-and-task-breakdown/SKILL.md)
- Matt Pocock's skills: [to-tickets](https://github.com/mattpocock/skills/blob/main/skills/engineering/to-tickets/SKILL.md) and [agent brief](https://github.com/mattpocock/skills/blob/main/skills/engineering/triage/AGENT-BRIEF.md)
- BMAD: [planning epics and stories](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/plan/plan-an-epics-stories.md) and [mapping to a tracker](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/reference/map-your-tracker.md)
- Templates in use: [claude-code](https://github.com/anthropics/claude-code/tree/main/.github/ISSUE_TEMPLATE), [cli/cli](https://github.com/cli/cli/tree/trunk/.github/ISSUE_TEMPLATE), [uv](https://github.com/astral-sh/uv/tree/main/.github/ISSUE_TEMPLATE), [mise](https://github.com/jdx/mise/tree/main/.github/ISSUE_TEMPLATE), [Matt Pocock's skills](https://github.com/mattpocock/skills/tree/main/.github/ISSUE_TEMPLATE), [spec-kit](https://github.com/github/spec-kit/tree/main/.github/ISSUE_TEMPLATE), [BMAD](https://github.com/bmad-code-org/BMAD-METHOD/tree/main/.github/ISSUE_TEMPLATE) and [superpowers](https://github.com/obra/superpowers/tree/main/.github/ISSUE_TEMPLATE)
- Contribution rules: [gemini-cli](https://github.com/google-gemini/gemini-cli/blob/main/CONTRIBUTING.md), [goose](https://github.com/aaif-goose/goose/blob/main/CONTRIBUTING.md) and [BMAD](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/CONTRIBUTING.md)

What the playbook says about `intent.md` is in [agents/ai-native-sdlc.md](../agents/ai-native-sdlc.md). Issue types are in [work-tracking/issue-types.md](issue-types.md), and labels are in [work-tracking/labels.md](labels.md).

## Used by

- The issue rules in [conventions/issues.md](../../../conventions/issues.md)
- The templates in [.github/ISSUE_TEMPLATE/](../../../.github/ISSUE_TEMPLATE/)
