# Risk levels for changes

How projects and tools sort changes by risk: how many levels they use, what decides the level, what it changes, and what is known about criteria that predict harm. How the Claude Code team does it is in [pull-requests/code-review.md](code-review.md).

## What the sources say

**Levels in use**

| Source | Levels | What decides the level | What the level changes |
|---|---|---|---|
| GitLab's MR Risk Labeler | Low, medium, high | The cost of a mistake, see below | Low is approved without a person. The others need one |
| WooCommerce | High impact or not | A list | High impact always needs an independent person. For the clearest cases of the rest, such as documents and tests, people with permission may merge without an approval |
| Codex Auto-review, for the actions of an agent and not for changes | Low, medium, high, critical | How far the damage reaches, how hard it is to undo, credentials and data loss | Whether the action needs the user |
| Ship / Show / Ask | Three | Whether the author wants feedback, not the harm | Merge at once, merge and show, or wait for a review |
| Meta's risk score | A number, with a limit that can be moved | A model trained on past incidents | Which changes wait during a sensitive period |

**GitLab's three levels**

These come from the rules for the application code of `gitlab-org/gitlab`:

- **Low:** nothing can behave differently.
- **Medium:** behaviour changes in a contained place, and a revert or turning off a flag puts everything back.
- **High:** any one of three. Being right depends on something that a pipeline does not have, such as the data in production. A revert does not put everything back. Or the change reaches past the feature that it belongs to.

The size of a change is left out on purpose: a thousand moved lines can be low and one changed default high. The highest level of any part counts for the whole change.

**Differences between projects**

- GitLab lets each project divide its files into areas, with a text on how to rate each one and sometimes a lowest level. A project's rules can only make a rating stricter, and a change cannot alter the rules that judge it.
- The same file can differ. In the project `auth/iam`, a named list of instruction files for agents is rated with the documents. Other instruction files there are always high.
- Anthropic found that a description of the product and its risks worked better than a decision tree. See [pull-requests/code-review.md](code-review.md).

**What predicts harm**

These studies look at how likely a change is to cause a problem. Most levels above rate how much a mistake would cost, which is a different question.

- At Meta, a list of risky paths made by experts would have held back 27% of changes and caught 38% of serious incidents. A model that looks at each change would have caught 61% while holding back as many. The strongest signs were earlier incidents, the number of reviewers and the number of files.
- In a study of 11 projects, a model that used facts about a change found 64% of the changes that caused a defect.
- At Amazon Prime Video, a model that used only the size and similar facts about a change did much worse than one that used the complexity of the code.
- We found no study of whether the ease of undoing a change predicts anything. The sources that use it give a reason, not a measurement.

**How well raters agree**

- At Rootly, the agent that wrote a change and the one that reviewed it both gave a level to 1,865 pull requests. They agreed on 77%. The reviewer chose a higher level in 22% and a lower one in 2%. Pull requests that the reviewer raised from low to medium needed a later fix more often. Rootly proposes to keep the higher level.
- In a study of CVSS, a score for how severe a vulnerability is, 59 people rated the same vulnerabilities again after nine months. For 68% of them, a severity changed. For any one vulnerability, that was 35% to 55% of the people who rated it.

## Limits of the evidence

- We found no study of how many levels work best for changes in code.
- GitLab, Meta, Rootly, OpenAI and Amazon describe their own systems. GitLab gives no results.
- None of the studies is about people who work alone, or about repositories that hold mostly documents.
- CVSS rates vulnerabilities, not changes.

## Sources

Read on 2026-12-28. Research subagents found the pages, and the agent that wrote this file checked each claim against the text of the original pages.

- GitLab: [handbook page](https://handbook.gitlab.com/handbook/engineering/architecture/non-linear-productivity/mr-risk-labeler/), [levels for application code](https://gitlab.com/components/agents-and-flows/gitlab-merge-request/-/blob/main/instructions/278964/code.md), [specification](https://gitlab.com/components/agents-and-flows/gitlab-merge-request/-/blob/main/docs/specs/mr-risk.md) and [the rules of `auth/iam`](https://gitlab.com/components/agents-and-flows/gitlab-merge-request/-/blob/main/instructions/74293132/mr-risk-rules.yml)
- Other levels: [WooCommerce](https://developer.woocommerce.com/docs/contribution/contributing/deciding-pr-high-impact/), [Codex's policy](https://github.com/openai/codex/blob/main/codex-rs/prompts/templates/guardian/policy_template.md) and [Ship / Show / Ask](https://martinfowler.com/articles/ship-show-ask.html)
- Meta: [holding back risky changes](https://mockus.us/papers/UnfreezeMeta.pdf) and [the risk score](https://arxiv.org/html/2410.06351v1)
- Other studies: [11 projects](https://sail.cs.queensu.ca/data/pdfs/TSE_ALarge-ScaleEmpiricalStudyOfJust-in-TimeQualityAssurance.pdf), [Prime Video](https://arxiv.org/html/2607.06766) and [CVSS](https://arxiv.org/html/2308.15259v2)
- [Rootly on approvals by AI](https://rootly.com/blog/when-should-ai-be-allowed-to-approve-a-pull-request)

## Used by

- [ADR-0005](../../decisions/0005-let-a-person-decide-from-a-brief.md)
- The [risk levels](../../../conventions/issues.md#risk-level) in `conventions/issues.md`
- The notes for steps 5.3 and 6.2 in [ROADMAP.md](../../../ROADMAP.md)
