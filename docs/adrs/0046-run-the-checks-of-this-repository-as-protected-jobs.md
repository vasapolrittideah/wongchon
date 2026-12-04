# ADR-0046: Run the checks of this repository as protected jobs

Status: `Accepted`

Spec: [`docs/specs/plugin-skeleton-and-setup.md`](../specs/plugin-skeleton-and-setup.md)

## Context

[ADR-0007](0007-check-prose-with-skills-vale-and-a-reviewer.md) waits for Vale, and the phase 5 row of the roadmap adds markdownlint and the checks of the plugin. A check must not change in the PR that it checks. Vale is not on the machine of the agent, and an agent needs permission for each download.

## Decision

The protected checks workflow of this repository runs `Prose`, `Markdown`, and `Plugin` from `main` and reads the head of the PR as data. `Prose` runs Vale with the style of this repository, as [ADR-0007](0007-check-prose-with-skills-vale-and-a-reviewer.md) states. `Markdown` runs the Markdown linter of [ADR-0049](0049-check-markdown-with-markdownlint-cli2.md). `Plugin` runs `claude plugin validate` and the plugin check. Vale and markdownlint run only in CI and only in this repository.

## Rejected options

| Option | Reason |
| --- | --- |
| The jobs in the `pull_request` workflow | A PR could then change the check that it runs. |
| Vale and markdownlint on the machine of the agent | The agent needs permission for each download, and CI enforces the result anyway. |

## Consequences

- A problem of prose or Markdown shows only in CI, before the PR becomes ready.

## Confirmation

Each job fails on a test file that breaks one of its rules, and the ruleset of `main` requires each job.
