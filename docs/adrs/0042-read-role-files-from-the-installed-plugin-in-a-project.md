# ADR-0042: Read role files from the installed plugin in a project

Status: `Accepted`

Spec: [`docs/specs/plugin-skeleton-and-setup.md`](../specs/plugin-skeleton-and-setup.md)

## Context

[ADR-0021](0021-isolate-each-review-role-with-safe-mode.md) runs each role with safe mode and read-only tools, and reads the role file from the default branch, so that a change cannot edit its own reviewer. In a project that installs the plugin, the role files are in the plugin cache and not in the Git repository of the project.

## Decision

The review script runs each role with `claude -p --safe-mode`, the tools `Read`, `Grep`, and `Glob` only, and the permission mode `dontAsk`. It gives the diff or the PR text on standard input. Safe mode turns off hooks, plugins, skills, MCP servers, and `CLAUDE.md`, and it keeps the normal login. It finds the role folder next to the script. If that folder is inside the Git repository under review, the script reads the role file from the default branch on `origin`. Otherwise it reads the file on disk, because a change of the project cannot edit the installed plugin.

## Rejected options

| Option | Reason |
| --- | --- |
| Role files that the setup command copies into each project | A project then keeps old roles and can edit them, but the framework needs the same roles in each project. |
| The role file from the working tree in each repository | A change of this repository could then edit its own reviewer. |
| `--bare` or `disableAllHooks` alone | As ADR-0021 states, the first needs an API key, and the second still loads the plugins and `CLAUDE.md` of the project. |

## Consequences

- An update of the roles in a project comes with an update of the plugin.
- The review guard and the skills name the absolute path of the review script.

## Confirmation

Unit tests of the review script cover both locations of the role folder, and the integration test of ADR-0021 still runs.
