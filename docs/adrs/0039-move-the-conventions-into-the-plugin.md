# ADR-0039: Move the conventions into the plugin

Status: `Accepted`

Spec: [`docs/specs/plugin-skeleton-and-setup.md`](../specs/plugin-skeleton-and-setup.md)

## Context

[ADR-0017](0017-keep-the-plugin-in-a-plugin-folder.md) moves the skills, hooks, scripts, and conventions into `plugin/`. Claude Code copies only the plugin folder into its cache, so a skill in another project cannot read a file outside `plugin/`. Accepted ADRs and the intents, specs, and plans of merged changes link the conventions in `docs/conventions/`, and their conventions forbid an edit after they merge.

## Decision

Each convention moves into `plugin/conventions/`, together with the skills, subagents, hooks, scripts, and review roles under `plugin/`. Each skill and subagent links a convention as `${CLAUDE_PLUGIN_ROOT}/conventions/<file>.md`.

The PR that moves a file updates each link to it in accepted ADRs and in the intents, specs, and plans of merged changes. The PR that moves the conventions changes the ADR, intent, spec, and plan conventions to allow this edit and no other edit of these artifacts.

## Rejected options

| Option | Reason |
| --- | --- |
| Old links that stay broken | A reader of an old artifact then cannot open the convention that it names. |
| A symbolic link from `docs/conventions/` to `plugin/conventions/` | GitHub does not follow a symbolic link in a rendered link, and the folder then has 2 names. |
| The conventions that only this repository uses, such as the convention of convention files, stay in `docs/conventions/` | The conventions then live in 2 folders, and 1 extra file in the plugin costs nothing. |

## Consequences

- A project gets the conventions only through the skills that link them.
- An accepted artifact can change in a link to a moved file.

## Confirmation

The plugin check fails on a relative link under `plugin/` whose target is missing or outside `plugin/`.
