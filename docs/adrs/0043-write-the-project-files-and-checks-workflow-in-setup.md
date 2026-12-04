# ADR-0043: Write the project files and the checks workflow in setup

Status: `Accepted`

Spec: [`docs/specs/plugin-skeleton-and-setup.md`](../specs/plugin-skeleton-and-setup.md)

## Context

[ADR-0015](0015-set-up-a-project-with-wongchon-setup.md) names the setup command and lets it write the configuration, `AGENTS.md`, and the labels. A project also needs the deny rules of the Git guard, a workflow that runs the checks of the plugin, and the PR template, and a greenfield project has no check commands yet.

## Decision

The setup command is the skill `/wongchon:setup` with `disable-model-invocation: true`, so only a person starts it. It asks for the commit scopes, the language, a paragraph about the project, and the GitHub Project. In 1 PR, it writes the configuration, `AGENTS.md` with the `CLAUDE.md` link, the deny rules, the checks workflow, and the PR template. It also creates the labels. The plugin registers its own hooks, and the setup command writes neither `CONSTRAINTS.md` nor `ARCHITECTURE.md`.

## Rejected options

| Option | Reason |
| --- | --- |
| `CONSTRAINTS.md` or `ARCHITECTURE.md` in the setup command | A greenfield project has no check commands and no code yet. |
| A setup command that only writes files | Each change reaches `main` through a PR. |
| The name `init` | Claude Code has a built-in `/init` command. |
| Links to the conventions in the `AGENTS.md` of a project | The path of the plugin cache differs on each machine, so the skills load the conventions instead. |

## Consequences

- The design stage of the first change writes `CONSTRAINTS.md`, and the build of the first change writes `ARCHITECTURE.md`.
- The setup command installs no hooks, and it does not change the GitHub settings or rulesets of the repository.

## Confirmation

Claude Code enforces `disable-model-invocation`. R2 of the spec proves the files and labels in the TypeScript repository.
