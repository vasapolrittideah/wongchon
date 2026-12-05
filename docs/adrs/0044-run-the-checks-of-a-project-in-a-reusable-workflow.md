# ADR-0044: Run the checks of a project in a reusable workflow

Status: Superseded by [ADR-0050](0050-run-the-checks-of-a-project-in-a-reusable-workflow-after-setup.md)

Spec: [`docs/specs/plugin-skeleton-and-setup.md`](../specs/plugin-skeleton-and-setup.md)

## Context

The `PR metadata`, `Stage gate`, and code comment checks must run in each project from its default branch, as [ADR-0026](0026-run-pr-data-checks-from-main-with-pull-request-target.md) states for this repository. Their scripts live in the plugin, which the CI of a project does not have.

## Decision

This repository has a reusable workflow with the jobs `PR metadata`, `Stage gate`, and `Code comments`. The workflow of each project calls it with `pull_request_target` at the commit of the installed plugin. Each job checks out the repository of the caller at its default branch, fetches the head of the PR as data, and checks out this repository at `job.workflow_sha`. The protected checks of this repository call the same workflow with `./`.

## Rejected options

| Option | Reason |
| --- | --- |
| A full workflow that the setup command writes into each project | Each project then holds a copy of each job, and a change of a job needs a new setup. |
| A composite action | An action runs as a step, so the job names and the permissions stay in each project. |

## Consequences

- An update of the checks in a project changes 1 commit in its workflow.
- The use of `pull_request_target` with a reusable workflow is not documented, so its first PR proves it, and the full workflow is the fallback.

## Confirmation

R3 of the spec proves the jobs on the PR of the setup in the TypeScript repository.
