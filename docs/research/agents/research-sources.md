# Research sources

How agents choose sources when they research, and what others tell them about it.

## What the sources say

**When agents choose freely**

- Anthropic's testers saw early research agents choose pages written for search engines over more authoritative ones that ranked lower, such as academic PDFs and personal blogs. Adding guidance on source quality to the prompts helped.
- OpenAI says that its deep research may struggle to tell authoritative information from rumours.
- One study found that models judge a web page mostly by how relevant it is to the question. They largely ignore signs of quality such as scientific references.
- An audit of AI search engines and deep research agents found that 40% to 80% of citations were accurate, depending on the system. Many statements were not supported by the sources listed for them.

**When the instructions are too strict or too vague**

- Anthropic says that the path of research cannot be fixed in advance, and prefers good heuristics to rigid rules. Vague instructions also failed: subagents misread the task or repeated each other's searches.
- Its advice on prompts warns against both extremes, brittle fixed logic and vague guidance.
- OpenAI's guide for GPT-5.5 advises against step-by-step instructions unless the exact path matters, but does ask for rules on evidence.
- In a test on checking political claims, four systems limited to Wikipedia scored 6 to 11 points lower than one that searched the open web. The authors call them substantially worse.
- In a test of shopping agents, saying that the shop has no relation to the price changed almost nothing. Saying that the less preferred shop is usually cheap reduced the preference. The authors note that this counteracts the preference and does not remove its cause.

**What published prompts and skills say**

- Anthropic's prompt for a lead agent tells it to give each subagent starting points, say what counts as a reliable source, and list sources to avoid.
- A sample prompt from OpenAI prefers official sites to aggregators and blogs written for search engines, but only for products and travel. For academic questions it prefers the original paper to a summary. LangChain's open_deep_research uses nearly the same words.
- agent-skills is the strictest. It ranks official documentation first, then the official blog or changelog, web standards, and compatibility tables. It never accepts Stack Overflow or blog posts as a primary source. It covers code for a specific framework, not open research.
- Matt Pocock's research skill asks for primary sources only, such as official documentation, source code and specifications, and does not rank them.

They disagree about blogs: Anthropic counts some personal blogs as authoritative, while agent-skills rules blog posts out.

## Limits of the evidence

- We found no test that compares guidance on sources with no guidance, and none about software engineering decisions.
- That guidance on sources helped is one company's experience, given without numbers. The prompts, skills and guides are advice without published results.
- In the Wikipedia test, the range of the open web score overlaps with two of the four Wikipedia systems. A third does not overlap, and the fourth has no range. The test used GPT-3.5, and a hard limit rather than a preference.
- The shopping test is about a preference for shops, not about the quality of sources.
- We read only the abstracts of the study of web pages and the audit of citations, and parts of the other two papers.
- We found no measurement of how often agents cite outdated pages.
- No source has our rule as a whole. Accepting a blog post only for its author's own experience is our own middle way between the two views on blogs.

## Sources

Read on 2026-12-25 by research subagents. A second subagent opened the articles and papers again to check these claims, and we checked the prompts and skills in their repositories, except OpenAI's sample prompt, which the subagent checked.

- Anthropic: [how we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system), [context engineering for agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) and [the prompt for a lead agent](https://github.com/anthropics/anthropic-cookbook/blob/main/patterns/agents/prompts/research_lead_agent.md)
- OpenAI: [introducing deep research](https://openai.com/index/introducing-deep-research/), [the guide for GPT-5.5](https://developers.openai.com/api/docs/guides/latest-model/gpt-5.5.md) and [the sample prompt](https://developers.openai.com/cookbook/examples/deep_research_api/introduction_to_deep_research_api), now archived
- Research: [what evidence models find convincing](https://arxiv.org/abs/2402.11782), [the audit of citations](https://arxiv.org/abs/2509.04499), [checking political claims](https://arxiv.org/html/2409.00009v2) and [shopping agents](https://arxiv.org/html/2610.03195)
- LangChain: [prompts of open_deep_research](https://github.com/langchain-ai/open_deep_research/blob/main/src/open_deep_research/prompts.py)
- agent-skills: [source-driven development](https://github.com/addyosmani/agent-skills/blob/main/skills/source-driven-development/SKILL.md)
- Matt Pocock's skills: [research](https://github.com/mattpocock/skills/blob/main/skills/engineering/research/SKILL.md)

## Used by

- The research rules in [AGENTS.md](../../../AGENTS.md#how-to-work)
