# Evidence and pictures in pull requests

Where an agent can put the evidence that a change works, how it can attach a picture on GitHub, what other tools show, and whether shown evidence helps the person who decides. What counts as evidence is in [agents/evidence-that-a-change-works.md](../agents/evidence-that-a-change-works.md), and how to write the rest of a description in [pull-requests/descriptions.md](descriptions.md).

## What the sources say

**Attaching a picture with `gh`**

- Since version 2.99.0 from 2026-09-01, `gh` can attach images and videos when it creates or edits an issue or a pull request, or comments on one. The option is `--attach './after.png#text that describes the picture'`. If the body already names the file, as in `![text](./after.png)`, `gh` puts the uploaded file in its place.
- It needs write access to the repository and does not take logs. An image can have up to 10 MB, and so can a video on the Free plan.
- In a public repository, everyone can open an attachment. In a private one, only people with access can.
- Removing the link does not necessarily delete the file. Only GitHub Support can delete it for certain.
- In a Claude Code cloud session, `gh pr` and `gh issue` do not work, because GraphQL is refused. We found no way to upload a file through the REST API.

**Other places for a picture**

- GitHub's documentation shows how to link to a picture in the repository. It does not promise that a link to a commit of a deleted branch keeps working.
- A file from a workflow run is kept for 90 days by default and has to be downloaded.

**What other tools show**

- pstack asks for the exact commands and their output in the agent's answer, but keeps a pull request under 40 lines.
- OpenHands uses a table with the version, the action, the expected and the actual result, and a link to the evidence. Raw logs stay private.
- The template of `gh` itself asks for pictures when something visible changed, from before and after, and for no output of CI.
- agent-skills asks for pictures of a changed interface. Cursor, Devin, GitHub Copilot and Warp can record pictures or videos of their work.

**Whether it helps the person who decides**

- A study compared 891 pull requests with pictures with 1,782 similar ones without. Those with pictures got 43% more review comments, and 4.7% instead of 1.2% had a fix to what users see. The time until the merge did not differ significantly. Only 6.8% to 15.9% of the pictures showed the state before the change. About a quarter showed text, such as a log, and the authors advise writing that as text.
- In a survey of 239 practitioners, 61.1% asked for more evidence for a pull request by an AI than for one by a person. The authors advise keeping what an agent claims apart from what a person has checked.

**Risks**

- GitHub's push protection does not name the text of a pull request or an attachment among the things that it checks. Its secret scanning reads the text only after it is posted. We found nothing that says it reads pictures.
- betterleaks skips most image files.
- OpenHands warns that a picture shows how something looks, and not that something was saved.

## Limits of the evidence

- The study of pictures covers pull requests by people and shows only what goes together, not a cause. The survey shows opinions, not behaviour.
- We found no study of how much output is too much, and none that tests whether shown evidence leads to better decisions.
- We did not upload a file, and did not try a private repository or a cloud session. That `--attach` fails in a cloud session follows from the documentation.
- What the companies say about their tools is about their own products.

## Sources

Read on 2026-12-29 by a research subagent. The author agent checked the option in `gh` 2.108.0, the limits on size and the abstracts of the two studies.

- `gh`: [announcement](https://github.blog/changelog/2026-09-01-github-cli-media-in-issues-pull-requests-and-comments), [documentation](https://docs.github.com/en/github-cli/github-cli/attaching-files-with-github-cli) and [pull request template](https://github.com/cli/cli/blob/trunk/.github/PULL_REQUEST_TEMPLATE.md)
- GitHub: [attaching files](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/attaching-files), [addresses of attachments](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-anonymized-urls), [images in a repository](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax#images), [files of a workflow run](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/download-workflow-artifacts), [push protection](https://docs.github.com/en/code-security/concepts/secret-security/push-protection) and [secret scanning](https://docs.github.com/en/code-security/concepts/secret-security/secret-scanning)
- Claude Code: [cloud environments](https://code.claude.com/docs/en/cloud-environments#github-proxy)
- betterleaks: [default settings of version 2.0.3](https://github.com/betterleaks/betterleaks/blob/v2.0.3/config/betterleaks.toml)
- Tools: pstack's [pull request playbook](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/opening-a-pr.md) and [guide](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/06-verify-and-ship.md), [OpenHands' report](https://github.com/OpenHands/OpenHands/blob/main/.agents/skills/verify-openhands/references/report.md), [agent-skills](https://github.com/addyosmani/agent-skills/blob/main/skills/code-review-and-quality/SKILL.md), [Copilot](https://github.blog/changelog/2025-07-02-copilot-coding-agent-now-has-its-own-web-browser/), [Cursor](https://cursor.com/docs/cloud-agent/capabilities), [Devin](https://docs.devin.ai/work-with-devin/testing-and-recordings) and [Warp](https://docs.warp.dev/agents/capabilities/computer-use/artifacts-in-prs/)
- Research: [pictures in pull requests](https://arxiv.org/abs/2611.23289) and [the survey of practitioners](https://arxiv.org/abs/2610.21144)

## Used by

- The rules on [what to show](../../../conventions/evidence.md#what-to-show) in `conventions/evidence.md`
- What the scan [can miss](../../../conventions/secrets.md#what-the-scan-can-miss) in `conventions/secrets.md`
- What a cloud session [cannot do](../../../conventions/cloud-sessions.md#what-a-cloud-session-cannot-do) in `conventions/cloud-sessions.md`
