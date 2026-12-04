# ADR-0040: List ponytail in the marketplace of wongchon

Status: `Accepted`

Spec: [`docs/specs/plugin-skeleton-and-setup.md`](../specs/plugin-skeleton-and-setup.md)

## Context

[ADR-0006](0006-copy-agent-skills-and-depend-on-ponytail.md) copies the skills of agent-skills and makes the plugin depend on `ponytail` from the marketplace of `ponytail` through `allowCrossMarketplaceDependenciesOn`. Claude Code does not add the marketplace of a dependency by itself. When that marketplace is missing, the plugin that depends on it does not load, so the user cannot run `/wongchon:setup` to fix it.

## Decision

The project copies the needed skills of agent-skills into `plugin/skills/` and rewrites them for the stages, as the `THIRD_PARTY.md` file of the skills states. The plugin bundles the `simple-english` and `humanizer` skills and does not depend on the agent-skills plugin.

The marketplace of this repository lists `ponytail` with a GitHub source of `DietrichGebert/ponytail` at a pinned commit. `plugin.json` names `ponytail` in `dependencies`, and Claude Code resolves the bare name in the same marketplace, so the install of `wongchon` installs `ponytail`.

## Rejected options

| Option | Reason |
| --- | --- |
| A dependency on `ponytail@ponytail` with `allowCrossMarketplaceDependenciesOn` | The plugin does not load until the user adds the marketplace of `ponytail` by hand. |
| The setup command writes `extraKnownMarketplaces` and `enabledPlugins` for `ponytail` | The plugin then cannot declare the dependency, and the install depends on the trust of the workspace. |
| A dependency on the agent-skills plugin | Its own lifecycle competes with the stages in the context of the agent, and its updates change behavior without the evals of this project. |

## Consequences

- An update of `ponytail` is a change of its commit in the marketplace.
- A user who also adds the marketplace of `ponytail` can install it twice under 2 marketplaces.

## Confirmation

R1 of the spec proves the install in the TypeScript repository, and the `Plugin` job validates the marketplace.
