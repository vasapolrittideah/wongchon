# ADR-0050: Run the checks of a project in a reusable workflow after its setup

Status: `Accepted`

Spec: [`docs/specs/plugin-skeleton-and-setup.md`](../specs/plugin-skeleton-and-setup.md)

## Context

[ADR-0044](0044-run-the-checks-of-a-project-in-a-reusable-workflow.md) runs the `PR metadata`, `Stage gate`, and `Code comments` checks of a project in a reusable workflow, and proves them on the PR of the setup. A `pull_request_target` workflow runs only from the default branch, so the jobs do not run on the PR that adds the workflow. GitHub also puts the name of the calling job before the name of each called job in the check name.

## Decision

This repository has a reusable workflow with the jobs `PR metadata`, `Stage gate`, and `Code comments`. The workflow of each project calls it with `pull_request_target` at the commit of the installed plugin. Each job checks out the repository of the caller at its default branch, fetches the head of the PR as data, and checks out this repository at `job.workflow_sha`.

The protected checks of this repository call the same workflow with `./` from the job `Project checks`. Their check names become `Project checks / PR metadata`, `Project checks / Stage gate`, and `Project checks / Code comments`, and the maintainer changes the required checks of the ruleset to these names.

## Rejected options

| Option | Reason |
| --- | --- |
| A full workflow that the setup command writes into each project | Each project then holds a copy of each job, and a change of a job needs a new setup. |
| A composite action | An action runs as a step, so the job names and the permissions stay in each project. |
| Jobs of their own in the protected checks of this repository | The check names stay the same, but the jobs of this repository and of the reusable workflow are 2 copies, and only a project proves the reusable workflow. |
| A setup that opens 2 PRs, first the workflow and then the other files | The jobs then run on a PR of the setup, but the maintainer reviews and merges 2 PRs for 1 setup. |

## Consequences

- An update of the checks in a project changes 1 commit in its workflow.
- The jobs first run in a project on the first PR after the PR of the setup merges.
- The use of `pull_request_target` with a reusable workflow is not documented, so the first PR of this repository that calls it proves it, and the full workflow is the fallback.

## Confirmation

R3 of the spec proves the jobs on the first PR after the PR of the setup merges in the TypeScript repository. The maintainer checks the new check names in the ruleset, as R15 states.
