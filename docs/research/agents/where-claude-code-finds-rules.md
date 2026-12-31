# Where Claude Code finds rules

From which places Claude Code and tools that review code take a project's written rules, how rules in a plugin differ from rules in the repository on a computer, in a cloud session and in a review, and what each place costs in tokens.

## What the sources say

**From the repository**

- At the start of a session, Claude Code loads `CLAUDE.md`, and `AGENTS.md` if there is no `CLAUDE.md`. It also loads each file in `.claude/rules/` that names no `paths`, with the same priority as `.claude/CLAUDE.md`. A file there that names `paths` loads only with matching files.
- A `CLAUDE.md` in the working folder or above it stops Claude Code from reading `AGENTS.md` by itself. So does a `.claude/CLAUDE.md` or a `CLAUDE.local.md`. A file in `.claude/rules/` does not, and loads beside either.
- A subagent also gets these files, except the built-in types Explore, Plan and `web-fetch`, and one that is set to leave them out.
- If two of these files contradict each other, Claude may follow either one. `/doctor prompt-audit` looks for such places when a person runs it.
- The documentation advises fewer than 200 lines for a `CLAUDE.md`. An imported file saves no context.
- When a long conversation is compacted, the `CLAUDE.md` at the root and the rules without `paths` are read from the disk again. From version 2.1.345, Claude gets only the paths of up to five files that were changed last, not the text of files that it had read.
- `.claude/` is one of the protected paths. In the modes `default` and `acceptEdits`, a person is asked before Claude changes a file there, and an `allow` rule does not change that. In the mode `auto`, the second model decides. The prompt can offer a yes for the whole session.
- On macOS, Linux and WSL, Claude Code leaves out its Grep tool, which is built on ripgrep, and searches with `grep` in the shell. That runs an embedded `ugrep`, which skips files that Git ignores. On Windows, the Grep tool is there.

**In a review**

- `/code-review` on a computer follows the `REVIEW.md` at the root, as it is on the default branch of `origin`. It needs version 2.1.333 or later.
- Anthropic's Code Review reads the same file. A line that holds only `@` and a file name includes another file, which must be at the root too. The exception is the `SKILL.md` of a skill in the repository. A Markdown link is not followed.
- A `REVIEW.md` in a subfolder applies only to changes in that subfolder.
- Code Review includes files only from a protected branch, and at most eight. It ignores the whole `REVIEW.md` if that file and the included ones have more than 64 links to other files.

**From a plugin**

- A plugin has no field for rules that always load, and a `CLAUDE.md` in it is not loaded. A user's [request for a `rules/` folder](https://github.com/anthropics/claude-code/issues/14200) is open.
- A skill brings its name and description into every session, and its text when it is used. Its other files are read when needed.
- A `SessionStart` hook can add text to every session. Each text is limited to 10,000 characters. Above that, Claude gets a preview of up to 2,000 characters and the path of a file, and is not asked to read it.
- Setting `enabledPlugins` in a repository does not install a plugin from a marketplace. Each person runs `claude plugin install` with `--scope project`.
- Those settings hold no version. A user's [request for one](https://github.com/anthropics/claude-code/issues/63986) is open. Two people can therefore have different versions. That is our conclusion.
- A plugin can also be committed to the repository, in `.claude/skills/<name>/` with a `.claude-plugin/plugin.json`. It then needs no marketplace. On a computer it loads only after a person has trusted that folder, and running with `-p` is not enough.

**Who sees which place**

| Reader | Rules in the repository | Rules in a plugin |
|---|---|---|
| Claude Code on a computer | Yes | Yes, after each person has installed it |
| Cloud session hosted by Anthropic | Yes, `CLAUDE.md`, `.claude/rules/` and `.claude/skills/` | Not from a marketplace that the repository lists. Yes, if the plugin is turned on for the person's claude.ai account or their organisation, or is committed in `.claude/skills/` |
| Anthropic's Code Review for pull requests | Yes, `REVIEW.md`, `CLAUDE.md` and `AGENTS.md` | No. The documentation says to copy the text of a plugin's skill to a file beside `REVIEW.md` |
| A person who reads the project on GitHub | Yes | No |

The last row is our conclusion.

## What we observed

On 2026-12-31, we tried this with Claude Code 2.1.358 on macOS and Claude Opus 5.6, mostly once each.

**Cost in tokens.** We started a session with one short request, with and without the text, and compared the tokens that went in:

| Text in the context | Tokens added |
|---|---|
| All of `AGENTS.md` of this repository, 21,540 characters | About 7,100 |
| Only its section "Read before you start", which points to the files with rules, 6,121 characters | About 2,100 |
| A draft of a rules file for projects: `AGENTS.md` without what is only for this repository, and with longer links, 18,489 characters | About 6,250, the same in 2 runs |
| "Read before you start" from the `SessionStart` hook of a plugin | About 2,100 |
| The list with one skill for all 33 rule files | About 50 |
| The list with one skill for each of the 33 rule files | About 1,600 |
| `conventions/pull-requests.md`, the longest rule file | About 14,800 |

A token was about three characters. By that ratio, all 34 files with rules would take about 174,000 tokens, if an agent read every one.

**Reading a rule file.** We let Claude Code read a file with rules, without a person who could answer a question about permission:

| Place of the file | Mode `default` | Mode `auto` |
|---|---|---|
| In the repository | Read | Not tried |
| Beside a skill, in the folder where Claude Code keeps installed plugins | Refused, also in a trusted folder and with the plugin loaded | Not tried |
| Beside a skill, in a plugin in another folder | Refused | Read |
| The text of the skill itself | Loaded | Not tried |

In the mode `default`, a person would be asked at that point. `allowed-tools: Read` in the skill did not help in the one case that we tried, which was in a folder that nobody had trusted.

**A file in `.claude/rules/`.** We put a file without `paths` there, beside the `CLAUDE.md` of this repository, and removed it after the test:

| Case | Result |
|---|---|
| A new session | Had both files in its context |
| A question whose answer was only in another file, to which the new file linked with "Before naming a team colour" | The agent opened that file and answered correctly, in both of 2 runs |
| A new session after we had removed `CLAUDE.md`, so that only `AGENTS.md` was left | Had `AGENTS.md` and the new file in its context, in both of 2 runs |
| A `general-purpose` subagent | Had the new file in its context |
| An `Explore` subagent | Did not |

**Three folders.** In an empty project, we put the same small file in `.claude/wongchon/`, `wongchon/` and `docs/wongchon/`:

| Case | `.claude/wongchon/` | `wongchon/` and `docs/wongchon/` |
|---|---|---|
| A search without options for hidden files | Not found | Found |
| An edit in the mode `acceptEdits` | Refused, where a person would be asked | Done |

When we only asked which files mention a word, the agent also found the file in `.claude/wongchon/`. We did not try to change a file there with a shell command.

A folder `.wongchon/` at the root behaved like this, also once each unless the table says otherwise:

| Case | Result |
|---|---|
| A question whose answer was in a file there, to which a file in `.claude/rules/` linked | The agent opened it and answered correctly, in both of 2 runs |
| An edit in the mode `acceptEdits` | Done, because only the folders on Claude Code's list are protected |
| `rg` without options | Not found |
| `git grep` | Found |
| A question about where a word is used, without naming a tool | Found, in all of 4 runs. The agent used `grep` each time |

**A review with `/code-review low`.** The criteria asked for a comment above each new function, and the change had a function without one. Each case was a repository of its own with a local `origin`:

| Place of the criteria | Rule applied |
|---|---|
| In `REVIEW.md` itself | In 2 of 2 runs |
| In `.wongchon/review.md`, with a Markdown link in `REVIEW.md` | In 0 of 2 runs. One of them said that a linked file does not count |
| In `.wongchon/review.md`, with an `@` line in `REVIEW.md` | In 0 of 2 runs |
| In `review-wongchon.md` at the root, with an `@` line in `REVIEW.md` | In 2 of 2 runs |
| In `REVIEW-WONGCHON.md` at the root, with an `@` line in `REVIEW.md` | In 2 of 2 runs |
| In `.wongchon/REVIEW.md`, with no `REVIEW.md` at the root | In 0 of 2 runs |
| In `.wongchon/REVIEW.md`, with a symbolic link to it as `REVIEW.md` at the root | In 0 of 2 runs |
| In the `SKILL.md` of a skill in `.claude/skills/`, with an `@` line in `REVIEW.md` | In 0 of 2 runs, and both said that they had not read the skill |

The `REVIEW.md` of this repository had 46 links to other files on that day.

**Links between the rules.** On the same day, the 34 files with rules had 1,040 links to each other. The median file linked to 11 others.

## Limits of the evidence

- The table of readers is from the documentation. We tried neither a cloud session nor Code Review.
- We loaded the plugins with `--plugin-dir`, and did not install them. An installed plugin could behave differently.
- The page on Code Review names `REVIEW.md`, `CLAUDE.md` and `AGENTS.md` as what a review reads for a project. We found no word on `.claude/rules/` there.
- `CLAUDE.md` did not load in folders that nobody had trusted, so we measured its text through `--append-system-prompt-file`.
- We found nothing in the documentation on whether reading a plugin's files needs permission.
- None of this shows whether an agent follows a rule better from one place than from another. What is known about that is in [documents/locations-names-and-agent-reading.md](../documents/locations-names-and-agent-reading.md).

## Sources

Read on 2026-12-31 by a research subagent. We then checked these claims against the text of the pages.

- Claude Code: [memory](https://code.claude.com/docs/en/memory), [what fills the context window](https://code.claude.com/docs/en/context-window), [plugin components](https://code.claude.com/docs/en/plugins/components), [how plugins load](https://code.claude.com/docs/en/plugins/loading), [plugins in an organisation](https://code.claude.com/docs/en/plugins/org), [hooks](https://code.claude.com/docs/en/hooks), [subagents](https://code.claude.com/docs/en/sub-agents), [tools](https://code.claude.com/docs/en/tools-reference), [permission modes](https://code.claude.com/docs/en/permission-modes), [cloud environments](https://code.claude.com/docs/en/cloud-environments), [customising Code Review](https://code.claude.com/docs/en/code-review-customize), [`/code-review`](https://code.claude.com/docs/en/code-review-local) and the [changelog](https://code.claude.com/docs/en/changelog)

## Used by

- [ADR-0009](../../decisions/0009-keep-the-rules-in-the-project.md)
- [docs/project-contents.md](../../project-contents.md)
- The note for step 5.4 in [ROADMAP.md](../../../ROADMAP.md)
