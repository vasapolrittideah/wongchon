# Claude Code plugin dependencies and updates

How a Claude Code plugin can depend on another plugin, how a new version of a plugin reaches the people who installed it, and which files an update replaces.

## What the sources say

**Depending on another plugin**

- A plugin lists the plugins that it needs under `dependencies` in its `plugin.json`, with a range of versions if it wants one, such as `~2.1.0`.
- Installing a plugin also installs what it depends on. There are exceptions, such as a dependency whose source is a command.
- For a plugin that comes from Git, a range is matched against tags named `<plugin>--v<version>` in the repository that hosts it. If that plugin has a repository of its own and no tag fits, the installation fails.
- By default, Claude Code does not install a dependency from another marketplace. The marketplace of the plugin that the person installs must name the other one in `allowCrossMarketplaceDependenciesOn`. This is not needed if the person has already installed and enabled the dependency at the same scope.

**Updates**

- Claude Code copies most plugins from a marketplace into a folder of its own, `~/.claude/plugins/cache/`, with one folder for each version. A new version gets a new folder.
- A plugin also has a folder for its own data, in `~/.claude/plugins/data/`, which is kept when the plugin is updated. By default, Claude Code deletes it when the last installation of the plugin is removed.
- If a plugin states a `version`, people stay on their copy until that text changes. If neither the plugin nor its marketplace entry states one, a plugin from Git takes its version from the commit.
- Automatic updates are on by default for Anthropic's official marketplaces and for those added from claude.ai, and off for most others. A person or a settings file can change this for each marketplace.
- The pages that we read do not say what happens to files that a plugin has written into a person's project.

## Limits of the evidence

- This is documentation. We tested none of it.
- We searched only the three pages below for files written into a project, so another page may cover them.

## Sources

Read on 2026-12-27 by a research subagent. We then checked these claims against the text of the pages.

- Claude Code: [plugin dependencies](https://code.claude.com/docs/en/plugins/dependencies), [how plugins load](https://code.claude.com/docs/en/plugins/loading) and [the plugin manifest](https://code.claude.com/docs/en/plugins/manifest-reference)

## Used by

- The notes for steps 2.3 and 5.4 in [ROADMAP.md](../../../ROADMAP.md)
