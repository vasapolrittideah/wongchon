# Checks that never fail

How a check can report success although it checked nothing or found a problem, and how tools and published rules test that a check really fails.

## What the sources say

**How it happens**

- In a study of CI, a common cause of jobs that wrongly showed success was an exit code that was ignored: 18% of the causes in 92 public issues. The two larger groups were problems with artifacts (28%) and caches (23%).
- In GitHub Actions, `continue-on-error: true` lets a job pass although a step failed.
- agent-skills warns that `semgrep scan` and `axe` can report problems and still exit with 0.
- In formal verification, researchers at IBM saw that about 20% of the specifications passed without testing anything in the first runs of a new hardware design. Each such case pointed to a real problem.

**How others test a check**

- agent-skills runs the command that CI uses on a known violation, which must fail, and on a clean example, which must pass. An error of the tool must fail too. If the check has a level, a finding below it must pass.
- ESLint and Semgrep have tools for testing a rule on code that it must report and on code that it must accept. This shows that the rule works, not that CI stops because of it.
- NIST SP 800-53 asks to verify the affected controls after a change to the system. The pages of the linters that we read do not say when to test a rule again.

## Limits of the evidence

- We found no study that breaks code on purpose to test the checks in CI, and none on how common such silent checks are.
- The number of IBM is from 1997 and about hardware. We read it only as a later paper quotes it.

## Sources

Read on 2026-12-30 by a research subagent. The author agent checked the statements against the pages, except the one on NIST SP 800-53.

- Studies: [jobs that wrongly show success](https://arxiv.org/html/2509.14347v1), [the paper that quotes IBM](https://ar5iv.labs.arxiv.org/html/1002.4616)
- Tools: [GitHub Actions](https://github.com/github/docs/blob/main/content/actions/reference/workflows-and-actions/workflow-syntax.md), [ESLint's `RuleTester`](https://github.com/eslint/eslint/blob/main/docs/src/integrate/nodejs-api.md), [tests for rules in Semgrep](https://semgrep.dev/docs/writing-rules/testing-rules), [agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/constraint-driven-development/SKILL.md) at commit `702dac3`
- Guidance: [NIST SP 800-53](https://github.com/usnistgov/oscal-content/blob/main/nist.gov/SP800-53/rev5/json/NIST_SP-800-53_rev5_catalog-min.json), control CM-4(2)

## Used by

- The rules for [testing a check](../../../conventions/quality-bar.md#testing-a-check)
