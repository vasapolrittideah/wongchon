# ADR-0006: Use Semantic Versioning and tags that start with `v`

[@vasapolrittideah](https://github.com/vasapolrittideah) decided this on 2026-12-30, one topic at a time, in [issue #230](https://github.com/vasapolrittideah/wongchon/issues/230).

## Context and problem statement

Every version that a project releases has a number and a Git tag, and its milestone has the title of the tag. Projects that use Wongchon can be apps, command-line tools, libraries or Claude Code plugins. What does the number mean in all of them, and how is the tag named? A number or a tag that others use cannot be taken back. A move from `2026.12.0` to `1.0.0` would also look like an older version to every tool that sorts them.

## Considered options

The option in bold was chosen.

| Question | Options |
|---|---|
| Which scheme? | **Semantic Versioning in every project** · A version made from the date · Each project chooses |
| How is the tag named? | **`v1.2.0`, and a Claude Code plugin always gets `<plugin>--v1.2.0` too** · The second tag only when another plugin needs it · Only `<plugin>--v1.2.0` for a plugin · `1.2.0` |

## Decision outcome

The rules are in [conventions/version-numbers.md](../../conventions/version-numbers.md), with the reasons for the parts that can change for the next version. The reasons for these two choices:

- **Semantic Versioning,** because the number then says whether an update can break something. A version made from the date [deliberately does not](../research/version-control/version-numbers-and-tags.md#what-the-sources-say). Our commit types already separate features, fixes and breaking changes.
- **Not a choice for each project,** because [one rule applies to every project](../principles.md#1-one-rule-for-every-project).
- **With `v`,** because Go modules need it, and npm, semantic-release and release-please write it by default.
- **A second tag for a plugin,** because Claude Code [finds a version only by a tag of that form](../research/agents/claude-code-plugin-dependencies-and-updates.md#what-the-sources-say). The first tag stays, so that tags and milestones look the same in every project.
- **The second tag at every release,** because the author may not know who depends on the plugin or which version of Claude Code they have. Without it, installing a plugin that asks for a range of versions can fail. The tags also let people with an older Claude Code get [an earlier release that supports it](../research/agents/claude-code-plugin-dependencies-and-updates.md#what-the-sources-say).

### Consequences

- Good, because the title of a milestone, the tag and the version say the same in every project.
- Good, because a plugin can be used by others from its first release.
- Bad, because Semantic Versioning is made for software with an API. For other products, someone has to [judge what breaks](../../conventions/version-numbers.md#breaking-changes).
- Bad, because the number is a promise and not a proof. In a study of Java libraries, [14.6% of the updates that promised only fixes](../research/version-control/version-numbers-and-tags.md#what-the-sources-say) had a breaking change.
- Bad, because every release of a plugin needs one more command, also when nobody needs the second tag.
- Bad, because several packages in one repository cannot have numbers of their own.
