# Tests and regressions

Whether telling an agent to write tests first, or which tests to run, keeps it from breaking code that worked before. A regression is something that worked before a change and does not work after it.

## What the sources say

- One study gave agents real problems to solve and counted the tests that passed before and failed after. Without help, 6.08% did. Telling the agent which tests a change affects lowered this to 1.82%. General instructions to write tests first, without naming the tests, raised it to 9.94%.
- A second study looked at 2,750 runs of four large models, Claude and GPT-5 among them. Telling GPT-5 to write a failing test first and run it changed neither how many problems it solved nor how many regressions it caused.
- The same study ran a few tests before accepting a change by an agent. Tests chosen for the problem cut the accepted changes that hide a regression from 18.8% to 4.8%. The same number of tests chosen at random left 10.0%.
- The AI-native SDLC playbook advises a failing test first for a bug, committed before the fix. See [agents/ai-native-sdlc.md](ai-native-sdlc.md#test).

## Limits of the evidence

- The first study used two open models small enough for a personal computer, on 100 and 25 problems. In the second study, only GPT-5 was told to write a test first. We found no such test with Claude.
- Both measured solved problems and old tests that break, not whether the new tests are good or the design is better.
- The chosen tests of the second study came with the benchmark. The agent did not write them, and a real project does not have them ready.
- We read only the abstracts of both studies.

## Sources

Read on 2026-12-27 by a research subagent. The author agent checked the numbers against the abstracts.

- [Test-driven agentic development](https://arxiv.org/abs/2603.17973), the study of telling an agent which tests to run
- [Silent regressions](https://neurips.cc/virtual/2026/171452), the second study, a poster in a workshop at the conference NeurIPS 2026

## Used by

- The choice on tests in [ADR-0001](../../decisions/0001-adapt-the-two-ai-native-sdlc-articles.md)
- The advice on writing tests first in [conventions/tests.md](../../../conventions/tests.md#tests-for-the-criteria)
