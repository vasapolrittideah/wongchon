# Claude Code plugin dependencies and updates

How a Claude Code plugin can depend on another plugin and fix its version, what it can turn off in that plugin, what a plugin costs in context, how its releases are tagged, how a new version of a plugin is published and reaches the people who installed it, and which files an update replaces.

## What the sources say

**Depending on another plugin**

- A plugin lists the plugins that it needs under `dependencies` in its `plugin.json`, with a range of versions if it wants one, such as `~2.1.0`.
- Installing a plugin also installs what it depends on. There are exceptions, such as a dependency whose source is a command.
- For a plugin that comes from Git, a range is matched against tags named `<plugin>--v<version>` in the repository that hosts it. If that plugin has a repository of its own and no tag fits, the installation fails.
- A marketplace can fix a plugin to one commit, with `sha` in its entry. A dependency that names no marketplace is looked up in the marketplace of the plugin that declares it. So a marketplace can list someone else's plugin at a fixed commit and let its own plugin depend on that entry, without a range. This is our conclusion from the two rules, not a documented example.
- By default, Claude Code does not install a dependency from another marketplace. The marketplace of the plugin that the person installs must name the other one in `allowCrossMarketplaceDependenciesOn`. This is not needed if the person has already installed and enabled the dependency at the same scope.
- Claude Code refuses to disable a plugin while another enabled plugin needs it.
- `optionalDependencies` install together with a plugin, and can be disabled or uninstalled on their own. We found them only in the changelog.

**Tagging a release**

- `claude plugin tag` makes the tag `<plugin>--v<version>` on the current commit. It first checks the plugin, that `plugin.json` and the entry in the marketplace name the same version, that there are no changes that are not committed, and that the tag does not exist yet. It pushes the tag only with `--push`.
- The documentation asks for such a tag when other plugins set a range of versions on this one.
- The tags have a second use. If the newest release does not support a person's version of Claude Code, Claude Code looks for an earlier one that does among the five highest tags. This needs Claude Code 2.1.323 or later, a source from Git, and no fixed `ref` or `sha`.
- The repository that hosts the plugin gets the tags. For a plugin that a marketplace lists by a relative path, that is the repository of the marketplace.
- A past release can be tagged later, by checking out its commit first.
- For a plugin whose source is `npm`, `archive` or `command`, a range does not use tags.
- A `version` in `plugin.json` is not checked against Semantic Versioning, but `claude plugin tag` [refuses one that does not fit it](../version-control/version-numbers-and-tags.md#what-we-observed).

**Turning off parts of another plugin**

- The setting `skillOverrides`, which hides single skills, does not affect skills from a plugin that was installed from a marketplace. An [open issue](https://github.com/anthropics/claude-code/issues/98220) asks for this.
- A deny rule such as `Skill(name)` blocks a skill. According to a [user's report](https://github.com/anthropics/claude-code/issues/108920), a blocked skill of a plugin stays in the list that the model reads.
- A `PreToolUse` hook can match the `Skill` tool and block a call that Claude makes. A skill that a person types does not pass through it, but a `UserPromptExpansion` hook can block that. A plugin can bring hooks, so one plugin could block skills of another. This is our conclusion, not a documented example.
- A mod, which is code that changes Claude Code and can come with a plugin, could probably hide or replace single skills of another plugin. This is our conclusion from three facts, not a documented example:
  - The event `prompt.attachment` lets a mod rewrite or leave out a message that Claude Code adds for the model. The type declarations name the list of skills, `skill_listing`, as one of these messages, and warn that the names can change between versions.
  - The event `skill.prompt` lets a mod change the text of a skill, and says which plugin the skill came from.
  - By default, neither works in a mod that a user installed if the computer has managed settings or a `managed-mcp.json` file, or if the person signs in with a Team or Enterprise plan.

**Two texts on the same topic**

- Claude chooses a skill by its description. When descriptions overlap, it may load the wrong one.
- An instruction in `CLAUDE.md` or a skill is "a request, not a guarantee". A rule that must always hold belongs in a hook.
- We found no statement about which one wins when a skill and a project's own rules disagree.

**Cost in context**

- The names and descriptions of a plugin's skills, agents and commands are in the context of every session. The text of a skill is loaded only when it is used.
- The list of skills may use 1% of the context window, unless a setting changes it. Beyond that, every name stays, but Claude Code drops the descriptions of the skills that are used least. Claude is then less likely to choose them.

**Updates**

- Claude Code copies most plugins from a marketplace into a folder of its own, `~/.claude/plugins/cache/`, with one folder for each version. A new version gets a new folder.
- A plugin also has a folder for its own data, in `~/.claude/plugins/data/`, which is kept when the plugin is updated. By default, Claude Code deletes it when the last installation of the plugin is removed.
- If a plugin states a `version`, people stay on their copy until that text changes. If neither the plugin nor its marketplace entry states one, a plugin from Git takes its version from the commit. A new commit with the same `version` therefore does not reach people who already have the plugin.
- Automatic updates are on by default for most of Anthropic's official marketplaces and for those added from claude.ai, and off for most others. A person or a settings file can change this for each marketplace.
- The pages that we read do not say what happens to files that a plugin has written into a person's project.

**Publishing a version**

- A plugin is published as soon as the file `marketplace.json` that lists it is in a Git repository. For a later version, the documentation says to raise `version` and push. It asks for a tag only when other plugins set a range of versions.
- If the entry in the marketplace has no `ref` or `sha`, or names the plugin by a relative path, people get the newest commit of the default branch.
- An entry can name a branch or a tag in `ref`, or a commit in `sha`. People then get a new version only when the entry, or the branch that it names, moves to a commit with another `version`. The documentation describes this for channels such as `stable` and `latest`, and shows a tag as an example.
- An earlier release for people with an older Claude Code is found only if the entry has neither `ref` nor `sha`.
- There is no way to mark a plugin as deprecated. The documentation offers only to remove the whole plugin.
- Anthropic's directory follows a branch or a tag that the author sets in the developer portal, called the tracked branch or tag. If the field is empty, it follows the default branch of the repository. After a merge to that branch, it takes the new commit and checks it. After the first version, a version that passes goes live by itself, unless the author turns this off or the plugin waits for a reviewer.
- In Anthropic's directory on claude.ai, each new version goes through an automatic check. Some also wait for a person, for a time that is not fixed. Until then, people get the version before.

## What we observed

On 2026-12-30, a subagent tried this with Claude Code 2.1.358 on macOS. It used local Git repositories in place of GitHub, and a settings folder made for the test. Each case ran once.

| Case | Result |
|---|---|
| `version` raised and pushed to `main`, without a tag, and no `ref` in the entry | `claude plugin update` installed the new version |
| A new commit on `main` with the same `version` | A new person got the new commit. Someone who already had the plugin kept the old one. Both saw the same number |
| `ref: v1.0.0` in the entry, then 1.1.0 merged and its tag pushed | Nothing changed for people until the entry named `v1.1.0` |
| `claude plugin tag --push` | Pushed only the tag of the plugin, and not the branch or the tag `v1.1.0`. It also accepted a commit that was not on `main` |
| `claude plugin install demo@market@1.0.0` when 2.0.0 was the newest | Installed 2.0.0 without a warning |
| `version` set back from 1.1.0 to 1.0.0, with new content | The person got the old copy of 1.0.0, without the new content |

On the same day, we tried four more cases with the same version, also once each. The plugin was in a subfolder of the repository that holds the marketplace, and its entry was of the type `git-subdir`.

| Case | Result |
|---|---|
| `ref: stable` in the entry, a branch that stays on the commit of the last release | New commits on `main`, a raised `version` and pushed tags changed nothing for people. After the branch moved to the commit of `v1.1.0`, an update and a new installation both gave 1.1.0 |
| `ref: v1.1.0` merged to `main` before that tag exists | A new installation failed, and so did an update, which left the old version in place. After the tag was pushed, the update worked. We did not repeat the installation |
| `stable` moved to a commit of a release branch that is not on `main`, and then to a newer version on `main` | Git refused a plain push for the second move. With `--force-with-lease` and the old commit it worked, and people got each version by an update |
| Another plugin asks for `~1.0.0`, while `stable` is at 2.0.0 | It got 1.0.0 through the tag `demo--v1.0.0`, although the entry has a `ref` |

Later that day, we tried four more cases, also with an entry that names `ref: stable`, once each. The last one was tried in the [review of pull request #237](https://github.com/vasapolrittideah/wongchon/pull/237#discussion_r5098289778).

| Case | Result |
|---|---|
| 1.0.1 tagged on a release branch while `stable` is at 2.0.0. A plugin in another marketplace asks for `~1.0.1`, and its marketplace names the first one in `allowCrossMarketplaceDependenciesOn` | It got 1.0.1. `list --json` showed the version as `1.0.1-c4d8f35c6c21` |
| The same, but a new person adds the marketplace at the tag `v1.0.1`, with `#v1.0.1` after its address | The person got 2.0.0, because the entry at that tag names `stable` too |
| `stable` moved back from 1.1.0 to 1.0.0 | A person who had 1.1.0 got 1.0.0 with the next update, and so did a new person |
| `stable` at 2.0.0, and both tags of 2.1.0 pushed. A plugin asks for `^2.0.0` | It got 2.1.0 before `stable` moved. A normal installation gave 2.0.0 |

The commands `claude plugin marketplace add`, `install` and `list --json` ran in an empty settings folder, set with `CLAUDE_CONFIG_DIR`, without a sign-in. They can therefore show what a new person gets.

## Limits of the evidence

- This is documentation, with two reports from users. We tested `claude plugin tag`, and how a version reaches people, but not with a repository on GitHub or with automatic updates.
- We found nothing in the documentation on release branches, on withdrawing one version, or on where the tag belongs among the steps of a release.
- We searched only the pages on dependencies, loading and the manifest for files written into a project, so another page may cover them.

## Sources

Read on 2026-12-27 and 2026-12-28 by two research subagents, and the pages on tagging and publishing a release on 2026-12-30. We then checked these claims against the text of the pages.

- Claude Code: [plugin dependencies](https://code.claude.com/docs/en/plugins/dependencies), [publishing a plugin](https://code.claude.com/docs/en/plugins/publish), [the commands for plugins](https://code.claude.com/docs/en/plugins/cli-reference), [how plugins load](https://code.claude.com/docs/en/plugins/loading), [the plugin manifest](https://code.claude.com/docs/en/plugins/manifest-reference), [marketplaces](https://code.claude.com/docs/en/plugins/marketplace-reference), [hosting a marketplace](https://code.claude.com/docs/en/plugins/host-marketplace), [installing plugins](https://code.claude.com/docs/en/plugins/install), [measuring a plugin](https://code.claude.com/docs/en/plugins/measure), [skills](https://code.claude.com/docs/en/skills), [features](https://code.claude.com/docs/en/features-overview), [hooks](https://code.claude.com/docs/en/hooks), [events for mods](https://code.claude.com/docs/en/plugins/mods/events), [managing mods](https://code.claude.com/docs/en/plugins/mods/admin), the [type declarations for mods](https://github.com/anthropics/claude-code/blob/main/mods/types/claude-code.d.ts) and the [changelog](https://code.claude.com/docs/en/changelog)
- Anthropic's directory: [submitting a plugin](https://claude.com/docs/plugins/submit#submit-a-plugin), [updating it](https://claude.com/docs/plugins/submit#update-a-published-plugin) and [its review](https://claude.com/docs/directory/publish#prepare-for-review)
- Claude Code issues: [98220](https://github.com/anthropics/claude-code/issues/98220) on hiding single skills of a plugin, and [108920](https://github.com/anthropics/claude-code/issues/108920) on deny rules

## Used by

- [ADR-0003](../../decisions/0003-adapt-parts-of-agent-skills.md)
- [ADR-0006](../../decisions/0006-use-semantic-versioning-and-v-tags.md)
- [ADR-0007](../../decisions/0007-one-yes-for-a-release-and-a-branch-stable.md)
- The rules for publishing a plugin in [conventions/releases.md](../../../conventions/releases.md)
- The rule for the tag of a plugin in [conventions/version-numbers.md](../../../conventions/version-numbers.md)
- The note for step 5.4 in [ROADMAP.md](../../../ROADMAP.md)
