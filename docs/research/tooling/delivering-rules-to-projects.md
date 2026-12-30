# Delivering rules to projects

How process tools for coding agents get their texts into the projects that use them: what they copy into the repository and what stays in the tool, how they change a file such as `AGENTS.md` that already exists, where their own files go, and what happens to copies later.

In short, the tools do not agree. Some copy their texts into the repository and some do not, and three of them have stopped writing a block into `AGENTS.md` or `CLAUDE.md` by default.

## What the sources say

**What is copied into the project**

| Tool | In the repository | In the tool or plugin |
|---|---|---|
| spec-kit | Skills, scripts, templates and a file with principles, which an upgrade never changes | The source of the copies |
| OpenSpec | Specs, changes and settings. Its skills only with `--scope project` | Its skills, on each computer, which it recommends "for most teams" since version 2.1 |
| BMAD-METHOD | Settings and the project's own changes | Skills |
| superpowers | Only results, such as specs and plans | Everything else. A hook loads one skill at the start |
| agent-skills | Nothing by itself. It says not to copy its `AGENTS.md` or `CLAUDE.md` | Everything |

- spec-kit no longer copies the project's principles into its templates, so that they stay in one place that a central team can see and check.
- GitHub's default files for a whole account, such as contribution rules, are changed in one place. The cost is that they are not in the file list, the history or a clone of each repository.

**A block in a file that already exists**

- spec-kit, OpenSpec, BMAD-METHOD and Next.js have all written a block between two markers, such as `<!-- BEGIN:nextjs-agent-rules -->` and `<!-- END:nextjs-agent-rules -->`.
- spec-kit now does this only in an extension that people turn on. OpenSpec replaced the block with skills. BMAD-METHOD now writes a short `AGENTS.md`, shows the difference and waits for a yes. Next.js still writes its block.
- **Text was lost.** An open issue reports that spec-kit's script deletes a person's text when that text mentions the markers. It looks for them anywhere, and not only on a line of their own.
- **A changed file was called empty of changes.** OpenSpec offered to delete a file with 223 lines written by hand, and said that it held no content of the user.
- **Agents distrusted the block of Next.js.** In a test by its authors with Sonnet 5, agents called a block that was not committed a prompt injection in 12 of 21 runs, and in 4 of 20 after a change to its text. When it was committed, none of 30 runs did.

**Folders**

- BMAD-METHOD moved from `.bmad` to `_bmad`, and says that AI tools often skip folders that start with a dot. It gives no measurement.
- spec-kit uses `.specify/`, OpenSpec `openspec/`, and superpowers `docs/superpowers/`. One project reported that its plans in `docs/` were published with its documentation.

**Copies and pointers later**

- In a study of skills in public repositories, 1,295 copies were never changed. For 40.2% of them the source had been updated, and the update never arrived. Of 689 copies where both sides had changed, 62.3% went their own way.
- The author of a spec-kit extension reports that agents working alone used its commands in none of 30 runs.
- OpenSpec says that agents did not read its passive file with facts about a project reliably.

## Limits of the evidence

- We found no comparison of copied rules with rules that stay in a tool, and no tool with a set of rules as large as ours.
- The study counts copies that had no command for updating them. It is a preprint.
- Reports in issues are the reporters' own. We installed and tried none of the tools.
- The test of Next.js used one model and few runs.

## Sources

Read on 2026-12-31 by a research subagent. We then checked these claims against the text of the pages. The exceptions are the folder names, and what BMAD-METHOD and superpowers copy, which we checked only in part.

- spec-kit: [upgrading](https://github.com/github/spec-kit/blob/main/docs/upgrade.md), [pull request 3097](https://github.com/github/spec-kit/pull/3097), issues [5790](https://github.com/github/spec-kit/issues/5790) and [4200](https://github.com/github/spec-kit/issues/4200)
- OpenSpec: [upgrading to 2.1](https://github.com/Fission-AI/OpenSpec/blob/main/docs-lab/help/upgrade-to-2-1.md), [migration guide](https://github.com/Fission-AI/OpenSpec/blob/main/docs/migration-guide.md) and [issue 1819](https://github.com/Fission-AI/OpenSpec/issues/1819)
- BMAD-METHOD: [installing](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/start/install-bmad.md), [the project's `AGENTS.md`](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/existing-codebases/set-and-maintain-project-context.md) and the [changelog](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/CHANGELOG.md)
- superpowers: [the hook at the start](https://github.com/obra/superpowers/blob/main/hooks/session-start) and [issue 1690](https://github.com/obra/superpowers/issues/1690)
- agent-skills: [getting started](https://github.com/addyosmani/agent-skills/blob/main/docs/getting-started.md)
- Next.js: [guide for agents](https://github.com/vercel/next.js/blob/canary/docs/01-app/02-guides/ai-agents/index.mdx) and [pull request 95467](https://github.com/vercel/next.js/pull/95467)
- GitHub: [default files for an account](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file)
- The study: [copied skills](https://arxiv.org/html/2607.00911)
