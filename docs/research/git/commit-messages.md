# Commit messages

What a commit message should contain: the Conventional Commits format, types, the length and style of the subject, and the body. It also covers when to commit, the tools that read commits, and the text that Claude Code adds.

## What the sources say

**Conventional Commits 1.0.0**

- It requires a type, a colon and a description. The scope, body and footers are optional.
- It fixes the meaning of `feat` and `fix` only. Other types are allowed and have no effect on the version number.
- A breaking change is marked with `!` or a `BREAKING CHANGE` footer. `!` alone is enough.
- With squash merging, commits on a branch do not have to follow the format.
- When a commit fits several types, it advises splitting the commit.

**Types**

| List | Types |
|---|---|
| commitlint's default | `build`, `chore`, `ci`, `docs`, `feat`, `fix`, `perf`, `refactor`, `revert`, `style`, `test` |
| Angular | `build`, `ci`, `docs`, `feat`, `fix`, `perf`, `refactor`, `test` |

- commitlint describes `chore` as other changes that do not touch source or test files. Angular has no `chore`.
- Angular uses a fixed list of scopes.

**Subject**

| Source | Length | Style |
|---|---|---|
| Git | 50 characters, as advice | Imperative, lowercase after a prefix, no full stop |
| Chris Beams | Aim for 50, at most 72 | Imperative, capitalised, no full stop |
| Linux kernel | At most 70 to 75 | Prefix names the part of the system |
| Angular | No limit found | Imperative, lowercase, no full stop |
| commitlint's default | At most 100 | Rejects a capital first letter and a full stop |

- Chris Beams wrote in 2014 that GitHub cuts subjects longer than 72 characters. We did not find this in GitHub's documentation.

**Body**

- Git, the Linux kernel, Google and Chris Beams ask for the problem or the reason. Angular requires a body for every type except `docs`.
- We found no standard for the body of a checkpoint commit made by an agent. agent-skills asks for the reason. aider writes only a subject.
- Tools that track remaining work keep it in a file or the pull request, not in ordinary commit bodies.

**When to commit**

- agent-skills commits when tests pass and otherwise goes back. aider commits after every edit.
- pstack allows one unfinished commit when work pauses. It starts with `wip:` and says if the code is broken.

**Issue numbers**

- `Closes #42` in a pull request description links the issue and closes it on merge. In a commit message it closes the issue but does not show the pull request as linked.

**Tools that read commits**

- release-please and semantic-release work out versions from commits. release-please reads `!` in the subject. The default preset of semantic-release does not.
- changesets and GitHub's automatic release notes do not need a commit format.

**Research**

- Of 1,597 messages in five Java projects, about 44% lacked what was changed or why.
- In a study of Conventional Commits, 30 of 52 problems collected from GitHub and Stack Overflow were about choosing the type. `chore` was criticised as too broad.
- The median Claude Code message had 73 words, against 10 for humans in the same repositories.

**Criticism**

- Sumner Evans argues that the part of the system matters more than the type, and that changelogs and commit logs have different readers.

**Text that Claude Code adds**

- By default, Claude Code ends a commit with a co-author line that names the model, and a pull request description with a line that says it was generated with Claude Code.
- The settings `attribution.commit` and `attribution.pr` replace these texts. They can be set in any settings file, including the one in a repository.
- In a cloud or Remote Control session, it also adds a link to the session: a `Claude-Session` trailer on commits and an address in pull request descriptions. This is on by default, and `attribution.sessionUrl` set to `false` turns it off.
- The page we read names no such setting for issues or comments.
- Claude Code tells the agent that a person's own instructions, such as a `CLAUDE.md`, come before these texts, unless an organisation's managed settings set them.
- Users report lines or links that they did not want. Only the first of these three reports, all open on 2026-12-27, describes a setting that was in use and not followed:
  - Claude Opus 5.6 once added a co-author line in the VS Code extension, although the user had turned it off in the setting.
  - A session with Remote Control was told to add session links. The user had set only `attribution.commit` and `attribution.pr` to empty, and `attribution.sessionUrl` controls the links.
  - A session with Remote Control put its link in four pull request descriptions. The report names no `attribution` setting in use, only the user's own rule against such links in commits. It suggests `attribution.sessionUrl` set to `false` as part of a workaround.

## What we observed

On 2026-12-27 we tested the `attribution` setting with Claude Code 2.1.312 on a Mac. Each run was a new session started with `claude -p`. It committed a small change, pushed it to a local folder and called a stand-in for `gh` that only recorded the text. Where the setting was used, it was in `.claude/settings.json` in the repository and held our [co-author line](../../../conventions/commits.md#co-author-line) and [closing line](../../../CONTRIBUTING.md#text-written-by-an-agent).

| Repository | Setting | Runs | Co-author line on the commit | Closing line on the pull request |
|---|---|---|---|---|
| Small, without any rules | No | Claude Opus 5.5 and 5.6, one each | Claude Code's own | Claude Code's own |
| Small, without any rules | Yes | Claude Opus 5.6 twice; Opus 5.5, Sonnet 5.6 and Haiku 5.5 once each | Ours in all 5 | Ours in all 5, with the blank line above `---` |
| Copy of this repository | No | Claude Opus 5.6 once | Ours | Ours |
| Copy of this repository | Yes | Claude Opus 5.6 once | Ours | Ours |

- The setting works without any written rule. In a copy of this repository, the written rules were already enough in the one run without it.
- The setting did nothing for issues and comments. In the small repositories, each of the 7 runs also wrote one issue and one comment, and none had a closing line.
- Without the setting, Claude Opus 5.6 signed as `Claude Code`, not with its model name. This version of Claude Code did not recognise that model.
- Claude Code updated itself to 2.1.358 during the day. We ran the small repository with the setting once more on that version, with Claude Opus 5.6, and got the same result.
- A session that was already running in the Claude desktop app was told to use Claude Code's own lines at first, and our two lines after we added the settings file. It did not have to be restarted.

On the same day we tested `attribution.sessionUrl` with Claude Code 2.1.358 and Claude Opus 5.6, in two small repositories. A person started each session with Remote Control and gave it a similar task. Both repositories had our two lines in the setting.

| `attribution.sessionUrl` | Runs | Link on the commit | Link in the pull request description |
|---|---|---|---|
| Not set, so `true` | 1 | Yes, a `Claude-Session` line below our co-author line | Yes, below our closing line |
| `false` | 1 | No | No |

- With `false`, the record of the session has no instruction to add a `Claude-Session` line. With the default, it has one.
- Both sessions still wrote our co-author and closing lines.
- The session with the default had loaded this repository's `AGENTS.md`, and the other had not. `AGENTS.md` says nothing about session links, and the files that hold our two lines were not in the test repository. The test therefore does not show whether those rules alone would keep the link out.

## Limits of the evidence

- We found no study that tests whether Conventional Commits improves messages, review or maintenance.
- We found no study that measures whether reviewers read individual commits or their bodies.
- The 52 problems show what people ask about, not how often users have trouble.
- That semantic-release's default preset ignores `!` comes from reading its source and testing its pattern, not from running the tool.
- Our scopes, the limit of three sentences and the rule that matches issue types to commit types are our own design.
- Our test of the `attribution` setting is small: 12 short runs, 10 with `claude -p` and 2 with Remote Control. In the desktop app we saw only what one session was told, not what it writes without our rules. We did not test whether an agent still follows the setting late in a long session.
- We tested `attribution.sessionUrl` with Remote Control only, once for each value, and not in a cloud session.

## Sources

Read on 2026-12-25 by research subagents, and the pages on the text that Claude Code adds again on 2026-12-27.

- Format: [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/), [commitlint's default rules](https://github.com/conventional-changelog/commitlint/blob/master/@commitlint/config-conventional/src/index.ts) and [Angular](https://github.com/angular/angular/blob/main/contributing-docs/commit-message-guidelines.md)
- General advice: [git commit](https://git-scm.com/docs/git-commit#_discussion), [Git's own project](https://git-scm.com/docs/SubmittingPatches), [Chris Beams](https://cbea.ms/git-commit/), [Linux kernel](https://docs.kernel.org/process/submitting-patches.html) and [Google](https://google.github.io/eng-practices/review/developer/cl-descriptions.html)
- Agents: [agent-skills](https://github.com/addyosmani/agent-skills/blob/main/skills/git-workflow-and-versioning/SKILL.md), [pstack on pausing](https://github.com/cursor/plugins/blob/main/harness/pstack/claude-code/skills/poteto-mode/playbooks/pause-safely.md), [aider](https://aider.chat/docs/git.html), [superpowers](https://github.com/obra/superpowers/blob/main/skills/executing-plans/SKILL.md) and [Anthropic on long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)
- Issue numbers: [linking a pull request to an issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue)
- Release tools: [release-please](https://github.com/googleapis/release-please), [semantic-release](https://github.com/semantic-release/semantic-release), [its default parser](https://github.com/conventional-changelog/conventional-changelog/blob/master/packages/conventional-changelog-angular/src/parser.js), [changesets](https://github.com/changesets/changesets/blob/maintenance/v2/docs/detailed-explanation.md) and [GitHub release notes](https://docs.github.com/en/repositories/releasing-projects-on-github/automatically-generated-release-notes)
- Research: [message quality](https://arxiv.org/abs/2202.02974), [choosing a type](https://0x404.github.io/assets/pdf/conventional_commit.pdf) and [length of agents' messages](https://arxiv.org/abs/2610.36229)
- Text that Claude Code adds: [its settings reference](https://code.claude.com/docs/en/settings-reference#attribution), and the reports on [the co-author line](https://github.com/anthropics/claude-code/issues/120143), [empty settings](https://github.com/anthropics/claude-code/issues/115611) and [session links](https://github.com/anthropics/claude-code/issues/117904)
- Criticism: [Sumner Evans](https://sumnerevans.com/posts/software-engineering/stop-using-conventional-commits/)

## Used by

- The commit rules in [conventions/commits.md](../../../conventions/commits.md)
- The rules for [text written by an agent](../../../CONTRIBUTING.md#text-written-by-an-agent)
- The `attribution` setting in [.claude/settings.json](../../../.claude/settings.json)
- The notes for steps 4.4 and 5.3 in [ROADMAP.md](../../../ROADMAP.md)
