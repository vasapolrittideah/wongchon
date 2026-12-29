# Comparing screens with designs

How an agent compares a screen that it built with the design, how well models see the differences, which differences matter, and what others do when there is no design. What counts as evidence for other work is in [agents/evidence-that-a-change-works.md](evidence-that-a-change-works.md).

## What the sources say

**With a design**

- Anthropic's playbook and the best practices of Claude Code tell the agent to compare a screenshot with the design. The playbook calls two or three rounds normal.
- Figma's guide for agents fetches the values of the design and a screenshot of it. The agent then checks layout, type, colours, states, behaviour at other sizes, images and accessibility. If a value of the design conflicts with the design system of the project, the guide prefers the design system. A deliberate difference is written down.
- agent-skills compares screenshots from before and after the change, and the styles that the browser computed with the expected ones.
- pstack's playbook for visual parity compares two images with a tool and accepts no difference. It is for moving a screen that exists to new code, not for building from a design.

**Without a design**

- agent-skills writes down the purpose of the screen, its main action, its states and how it behaves at other sizes. It then checks against the design system that exists, and records what it assumed.
- Anthropic's skill for frontend design makes a small plan of colours, type and layout, and compares the plan with the request. It is for new and distinctive designs.
- Anthropic found that an agent can grade a screen against written criteria, but not against a question such as whether it is beautiful.

**How well models see differences**

- DiffSpot showed 13 models 3,900 pairs of pictures in which one style had changed. The best model found 40.7% of the changes, and Claude Opus 4.7 found 31.2%. For identical pictures, Opus 4.7 named a change in only 0.4% of the cases. A difference that a model names is therefore probably real, but "no difference" shows little.
- The kind of change mattered more than its size. Changed text and position were found often. Half of the models found at most 4.0% of the changes in line height and 13.3% of those in corner radius.
- In ScreenProof, models looked for faults on phone screens without a design. The best general model had an F1 score of 0.37 out of 1. Claude Opus 5.5 reported faults on 62% of the real screens that had none.
- GVT, a tool from 2018, read positions and text from the design file and from the running app, and compared the images too. It found 96.5% of 200 faults that had been put in on purpose. Ten developers who compared by eye found about half.
- Anthropic's documentation says that coordinates that Claude reads from a picture are approximate, and advises cutting out a small part to look at it.

**Which differences matter**

- Designers at Huawei marked 82 real differences on 71 screens. About 40% were in the layout, 36% in missing or extra parts, colours and images, and 24% in the text. They did not mind a shift of up to 5 pixels.
- Playwright's documentation says that the same page can look different on another system, version, computer or setting, and advises comparing in the same environment.
- WCAG 2.2, the standard for accessibility, asks at level AA that a page works at a width of 320 pixels, shows the keyboard focus and has enough contrast in its text.
- agent-skills lists loading, empty, error, success and missing permission as states to check, and four widths.

**Whether agents do the comparison**

- VISTA had 14 agent systems build apps from Figma designs, with instructions to look at the design and to check each page. In 44.5% of the runs the agent never opened the pictures of the design, and in 73.0% it left out the check. In 8.3% it reported success after a check that had failed.
- Anthropic says that agents judge their own work too kindly, most of all in design, but gives no number.

## Limits of the evidence

- We found no study that compares looking at two pictures with reading the values of the same screen and design. That reading values finds more is our conclusion from separate results.
- None of the results covers Opus 5.6, Sonnet 5.6 or Fable 5.2.
- DiffSpot and ScreenProof use faults that were made on purpose. DiffSpot compares two rendered pages, not a design with a page, and the models could not enlarge a part or read values.
- GVT was built together with the company that uses it, and its study is from 2018.
- We found nothing about desktop programs or terminals, and no agreed list of differences that are acceptable.
- The papers are on arXiv, and we read them only in part. We ran none of the tools and skills.

## Sources

Read on 2026-12-29 by a research subagent. The author agent checked the numbers of DiffSpot, ScreenProof and VISTA and the guide of Figma against the originals.

- Anthropic: [playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook), [best practices](https://code.claude.com/docs/en/best-practices), [harness design for long-running apps](https://www.anthropic.com/engineering/harness-design-long-running-apps), [frontend design skill](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md), [vision](https://platform.claude.com/docs/en/build-with-claude/vision) and [coordinates](https://platform.claude.com/docs/en/build-with-claude/vision-coordinates)
- Figma: [implementing a design](https://github.com/figma/mcp-server-guide/blob/main/figma-power/steering/implement-design.md)
- agent-skills: [browser testing](https://github.com/addyosmani/agent-skills/blob/main/skills/browser-testing-with-devtools/SKILL.md) and [frontend engineering](https://github.com/addyosmani/agent-skills/blob/main/skills/frontend-ui-engineering/SKILL.md)
- pstack: [visual parity](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/visual-parity.md)
- Standards and tools: [WCAG 2.2](https://www.w3.org/TR/WCAG22/) and [Playwright](https://playwright.dev/docs/test-snapshots)
- Research: [DiffSpot](https://arxiv.org/abs/2605.29615), [ScreenProof](https://arxiv.org/abs/2611.10234), [GVT](https://arxiv.org/abs/1802.04732) and [VISTA](https://arxiv.org/abs/2605.26144)

## Used by

- [Issue #188](https://github.com/vasapolrittideah/wongchon/issues/188), on what evidence shows that a finished change works
