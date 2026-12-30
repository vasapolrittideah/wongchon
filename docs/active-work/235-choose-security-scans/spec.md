# Spec: security scans of a whole codebase

For [issue #235](https://github.com/vasapolrittideah/wongchon/issues/235). This file is not finished: the requirements and the design follow when the choices under To confirm are settled.

## To confirm

1. Which tool scans the project's own code?
2. How often does a scan run, and does a release or a change also start one?
3. Who checks a finding, and where does it go?

## What a person decided

- **What is scanned:** the project's own code, with its scripts and workflows, and the GitHub Actions that are pinned to a commit ID, which Dependabot alerts leave out. The rules say that the scan does not cover the tools in `mise.toml`, container images, or packages that Dependabot does not support. Not chosen: only the project's own code, or all of these together, which needs one more tool. Decided by @vasapolrittideah on 2026-12-30.
