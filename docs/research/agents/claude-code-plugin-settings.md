# Claude Code plugin settings

How a Claude Code plugin can ask for a setting, where Claude Code stores the value, whether a project can share it through its repository, and how a skill or a hook can read a value that belongs to a project.

## What the sources say

**Settings that a plugin declares**

- A plugin can list settings under `userConfig` in its `plugin.json`. Claude Code asks for them when the plugin is enabled. A setting can be a text, a number, a yes or no, a folder or a file, with a default and limits for a number.
- Skills and agents read a value as `${user_config.KEY}`. Hooks also get it as the environment variable `CLAUDE_PLUGIN_OPTION_<KEY>`.
- The values are saved in the settings of the person, under `pluginConfigs`. Secret ones go to a separate credential store.
- **A repository cannot supply these values.** Claude Code ignores them in the settings of a project, because they end up in the configuration of hooks and servers, and a cloned repository must not control that.
- A user reported this as a bug for a plugin installed for one project. A maintainer answered that it is intended, for security, but agreed that it is limiting when each project needs its own value, and kept the issue open as a possible improvement. A bot closed it later because nobody had written in it.
- The same answer names a way around it: a settings file passed with `--settings` when Claude Code starts can give a project its own values. Each person then has to start it that way.

**Other ways to a value that belongs to a project**

- A plugin can refer to the root of the project with `${CLAUDE_PROJECT_DIR}`. The documentation names scripts and settings files in the project as its use, so a hook can read a file that is in the repository.
- A `CLAUDE.md` in the plugin itself is not loaded.

**When a skill and `CLAUDE.md` disagree**

- We found no rule for this in the documentation. It says that when two instructions contradict each other, Claude may follow either one.

## Limits of the evidence

- This is documentation. We tested none of it.
- We looked for an order between a plugin's skill and `CLAUDE.md` only on the pages below, so another page may have it.

## Sources

Found on 2026-12-28 by a research subagent. We then checked these claims against the text of the pages on the same day.

- Claude Code: [the plugin manifest](https://code.claude.com/docs/en/plugins/manifest-reference), [`pluginConfigs`](https://code.claude.com/docs/en/settings-reference#pluginconfigs), [memory](https://code.claude.com/docs/en/memory), [skills](https://code.claude.com/docs/en/skills) and [an overview of features](https://code.claude.com/docs/en/features-overview)
- [Issue 77739](https://github.com/anthropics/claude-code/issues/77739) of Claude Code

## Used by

- The note for step 4.5 in [ROADMAP.md](../../../ROADMAP.md)
