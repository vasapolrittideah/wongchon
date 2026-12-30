# Quality limits and baselines

Which limits published quality gates set, whether a limit on a number such as test coverage improves the code, and how tools keep a value from getting worse than it is today. How agent-skills writes down such limits is in [agents/quality-bar.md](../agents/quality-bar.md), and exceptions to them are in [tooling/exceptions-to-checks.md](exceptions-to-checks.md).

## What the sources say

**Limits that others publish**

| Source | Limit | Basis |
|---|---|---|
| SonarQube Server, "Sonar way", the built-in gate | On new code only: no new issues, all new security hotspots reviewed, coverage of at least 80%, at most 3% duplicated code | We found none on the page |
| Google, coverage of a whole project | 60% acceptable, 75% commendable, 90% exemplary | Experience. The same text says that no coverage number fits every product |
| Google, coverage of a commit | 99% is reasonable, 90% a good lower limit | Experience |
| Core Web Vitals | The largest part of a page appears within 2.5 seconds | Research on perception, and field data on what sites can reach. The authors still say that there is often no single correct limit |
| Chromium | A change adds at most 16 KB to the app on arm32. More needs a reason | The page gives the purpose, which is that larger growth is understood and wanted |

- Google does not enforce a coverage limit over its whole codebase. Teams choose their own.
- Of 265 projects on SonarQube Cloud, 55% use the built-in gate. This shows how common it is, not whether it helps.

**Whether coverage says something about faults**

- In 31,000 generated test suites for five large Java programs, coverage and the faults found had a low to moderate correlation once the number of tests was the same. The authors advise against coverage as a quality target.
- In 100 open source Java projects, coverage had no significant correlation with the bugs found after a release.
- Coverage counts lines that ran, not results that were checked. In 86,156 changes to test files by coding agents, 80.2% had weak checks or no explicit ones.
- In a survey of 279 people whose projects use Codecov, more than 80% said that they ignore a failing coverage check at least sometimes.

**How tools keep a value from getting worse**

| Tool | What is recorded | When it gets better | When it gets worse |
|---|---|---|---|
| Betterer | Any value, in a results file | In CI, any difference from the file fails, also an improvement that nobody recorded | Fails |
| ESLint | The violations for each file and rule | Fails until the entries that are no longer needed are removed with `--prune-suppressions` | Reports all violations of that rule in the file |
| PHPStan | Each error with its count and file | Reports the entries that no longer match | Reports the new errors |
| RuboCop | Files and limits in a to-do file | Silent, unless `--report-unused-todo-entries` is on | Fails |
| Notion's own rules for ESLint | The violations for each file and rule | The count goes down by itself | Raising a count needs approval |

- **Recording again hides new problems.** RuboCop warns that doing this in CI would make every new violation legitimate, and tells AI agents not to edit the to-do file or make it again. PHPStan advises against it for new errors too, because the file cannot hold a reason.
- **An improvement that is not recorded can be lost.** In an open issue, Betterer drops the value once the goal is reached, and the value can then get worse again.
- **Some values change by themselves.** The score of Lighthouse changes without a change to the code, and its documentation advises the median of five runs. Codecov lets a project allow a small drop.
- **A percentage can fall although nothing got worse.** Codecov gives the example of 9 covered lines out of 10. After three covered lines are removed and one is added, 7 of 8 are covered, which is less. A count of uncovered lines stays at 1. Vitest accepts such a count as its limit.
- **Merge conflicts:** Notion changed its file to one line for each file and rule, because several people who fixed problems at the same time got conflicts.

## Limits of the evidence

- We found no study of what a coverage limit or a baseline does to the quality of a project later, neither with people nor with agents.
- We found no measurement of people or agents who meet a required number without improving the code. Google and others warn of it from experience.
- The study of 100 Java projects and the one of tests by agents were read only as abstracts. The second does not show that the agents wanted to pass a limit.
- SonarSource, Codecov and the makers of the other tools describe their own products.

## Sources

Read on 2026-12-30 by a research subagent. The author agent checked the numbers and the statements about the tools against the pages and the text of the papers, except that PHPStan compares counts and that RuboCop fails for a worse value.

- Limits: [Sonar way](https://docs.sonarsource.com/sonarqube-server/quality-standards-administration/managing-quality-gates/introduction-to-quality-gates), [Google on code coverage](https://testing.googleblog.com/2020/08/code-coverage-best-practices.html), [Google's paper on coverage](https://homes.cs.washington.edu/~rjust/publ/google_coverage_fse_2019.pdf), [how the limits of Core Web Vitals were set](https://web.dev/articles/defining-core-web-vitals-thresholds), [Chromium's check of the size](https://chromium.googlesource.com/chromium/src/+/HEAD/docs/speed/binary_size/android_binary_size_trybot.md)
- Studies: [use of quality gates](https://arxiv.org/html/2508.18816v1), [coverage and faults found](https://cs.ubc.ca/~rtholmes/papers/icse_2014_inozemtseva.pdf), [coverage and later bugs](https://www.microsoft.com/en-us/research/publication/code-coverage-and-post-release-defects-a-large-scale-study-on-open-source-projects/), [tests by agents](https://arxiv.org/abs/2606.18168), [ignored coverage checks](https://repository.tudelft.nl/file/File_a7da55d7-f73d-412d-91f0-27a7ea40313f)
- Baselines: Betterer's [workflow](https://phenomnomnominal.github.io/betterer/docs/workflow), [commands](https://phenomnomnominal.github.io/betterer/docs/running-betterer) and [open issue](https://github.com/phenomnomnominal/betterer/issues/1181), [ESLint](https://github.com/eslint/eslint/blob/main/docs/src/use/suppressions.md), [PHPStan](https://phpstan.org/user-guide/baseline), RuboCop's [to-do file](https://github.com/rubocop/rubocop/blob/master/docs/modules/ROOT/pages/usage/auto_gen_config.adoc) and [page for AI agents](https://github.com/rubocop/rubocop/blob/master/docs/modules/ROOT/pages/usage/ai_agents.adoc), [Notion](https://www.notion.com/blog/how-we-evolved-our-code-notions-ratcheting-system-using-custom-eslint-rules)
- Values that vary: [Lighthouse](https://github.com/GoogleChrome/lighthouse/blob/main/docs/variability.md), Codecov on [allowed drops](https://docs.codecov.com/docs/commit-status) and on [removed code](https://docs.codecov.com/docs/removed-code-behavior), [Vitest](https://github.com/vitest-dev/vitest/blob/main/docs/config/coverage.md)

## Used by

- The rules for [what the quality bar contains](../../../conventions/quality-bar.md#what-it-contains) and for [a value that must not get worse](../../../conventions/quality-bar.md#a-value-that-must-not-get-worse)
