# ADR-0049: Check Markdown with markdownlint-cli2

Status: `Accepted`

Spec: [`docs/specs/plugin-skeleton-and-setup.md`](../specs/plugin-skeleton-and-setup.md)

## Context

The phase 5 row of the [Phases](../../ROADMAP.md#phases) part of the roadmap adds markdownlint to the checks of this repository. [ADR-0046](0046-run-the-checks-of-this-repository-as-protected-jobs.md) runs it only in CI, where the runner has Node, Ruby, and Python 3.12. The scripts of this project support Python 3.9.

## Decision

The `Markdown` job runs `markdownlint-cli2` through its action at a pinned commit, with a configuration that follows the Markdown conventions.

## Rejected options

| Option | Reason |
| --- | --- |
| `mdl` | It needs Ruby, and it has fewer rules. |
| `pymarkdown` | It needs Python 3.11 or later. |

## Consequences

- Node runs only in CI, so the reason against Node in [ADR-0007](0007-check-prose-with-skills-vale-and-a-reviewer.md), which is about prose tools, does not apply.
- An update of the linter changes the pinned commit of the action.

## Confirmation

The `Markdown` job fails on a test file that breaks a rule of the configuration, and the ruleset of `main` requires the job.
