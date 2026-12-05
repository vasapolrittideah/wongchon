# ADR-0041: Load the plugin files of this repository in place

Status: `Accepted`

Spec: [`docs/specs/plugin-skeleton-and-setup.md`](../specs/plugin-skeleton-and-setup.md)

## Context

This repository builds the plugin and also runs its stages with it. An installed plugin is a copy in the cache, so an edit on a branch takes effect only after a new install. The hooks of a plugin and the hooks of `.claude/settings.json` both run.

## Decision

This repository does not install its own plugin. `.claude/skills/` and `.claude/agents/` link to the folders under `plugin/`, and `.claude/settings.json` runs the hooks under `plugin/hooks/`. The skills keep their names without the `wongchon:` namespace in this repository.

## Rejected options

| Option | Reason |
| --- | --- |
| An install of the plugin from the marketplace of this repository | An edit on a branch then needs a new install, and the hooks run twice unless the settings drop them. |
| `claude --plugin-dir plugin` in each session | The desktop app does not start a session with this flag. |

## Consequences

- The TypeScript repository and the `Plugin` job prove the install, because this repository does not use it.
- The hooks of this repository still run from the working tree.

## Confirmation

The plugin check fails when a link of `.claude/skills/` or `.claude/agents/`, or a hook command of `.claude/settings.json`, points outside `plugin/`.
