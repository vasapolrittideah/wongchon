# Secret scanners

A secret scanner looks for passwords, keys and tokens that were added to the code by mistake.

## What the sources say

- The options compared were betterleaks and gitleaks.
- gitleaks now receives security patches only.
- betterleaks has a new version 2. Its `-v` option tests the secrets it finds against the live service, so do not use that option.

## Limits of the evidence

- Nothing was installed or tested.
- betterleaks version 2 is new. Check its state and options again in step 1.6.

## Sources

Read on 2026-12-24 by a research subagent.

- [betterleaks](https://github.com/betterleaks/betterleaks)
- [gitleaks](https://github.com/gitleaks/gitleaks)

## Used by

- Step 1.6 in [ROADMAP.md](../../ROADMAP.md), which sets up betterleaks
