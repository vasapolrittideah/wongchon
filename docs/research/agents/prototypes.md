# Prototypes

When it is worth building a prototype before the design of a piece of work is settled, whether a coding agent asks a person first, and what is known about prototyping against specifying. A prototype here is code that is built quickly to find out whether an idea works, before the real build.

## What the sources say

**Before agents**

- Extreme Programming calls such code a spike. It answers a difficult technical or design question, covers only that question, and will probably be thrown away.
- In an interview, the authors of The Pragmatic Programmer say that a prototype looks at one specific aspect, such as an interface or performance, and is thrown away. They keep it apart from a tracer bullet, a thin version of the whole product that grows into the real one.
- In Boehm's spiral model, the largest remaining risk decides. A risk about performance or the user interface points to a prototype. Once such risks are solved, specifying comes next. Each cycle ends with a review in which the people concerned agree to the next one.
- Shape Up has a mode for new products in which a team tries out the key pieces for one fixed cycle, because it has to build something to learn what it wants. Nothing is expected to ship.
- A former Google engineer writes that prototyping can be a part of writing a design document there, which then links to the prototype.

**Tools and teams that work with coding agents**

| Source | A prototype before the design is approved? | Does the agent ask first? | For which questions |
|---|---|---|---|
| superpowers | Yes, as a named exception to its approval gate | Yes. It offers a spike and builds it only after a yes. Keeping the result is a new request | What the person wants, or whether something works |
| pstack | Yes | We found no separate question | Layout, interaction, behaviour, timing or approach. Without a decision to make, there is no prototype |
| Matt Pocock's skills | Yes | The agent may start by itself. The skill for planning settles prototypes only with a person | Whether logic feels right, and what a screen should look like |
| BMAD-METHOD | Yes | It asks before a structured prototype. The person starts a quick one | Feasibility and value for the user. What documents or code can answer goes to research |
| OpenAI's execution plans | As a labelled step inside the plan | No separate question | Feasibility and unfamiliar libraries |
| agent-skills | No. A person reviews the spec first, and calling the work a prototype is listed as an excuse | Does not apply | After the approval, the riskiest part is built first |
| spec-kit | No step for it. What is unknown becomes research | Does not apply | Does not apply |

- Anthropic's article on where to start with an AI-native SDLC describes a team that plans more in pull requests and prototypes and less in design documents. This is its most advanced level. The level before it keeps `spec.md`.
- Thariq Shihipar of Anthropic describes using prototypes when he can judge a result only by seeing it, and once to find out whether something was possible. In his examples, the person asks for the prototype. He still has a plan written for review.

**Studies in favour of prototypes**

- In an experiment from 1984, seven teams built the same small product. The three that prototyped needed about 45% less effort and wrote about 40% less code, with roughly the same performance. Their products were easier to use.
- In a study with 33 people who designed web advertisements, those who made several prototypes before they got feedback did better than those who made one at a time.
- In a study with small tasks that tests can check, a coding agent that tried first and planned only after a failure cost about 69% less than a large model, with similar results.

**Studies against, or with mixed results**

- In the same experiment from 1984, the four teams that specified had more coherent designs, software that was easier to integrate, and somewhat better functionality and robustness.
- In a study of agents that design software, showing them existing code made them consider fewer trade-offs on 4 of 10 tasks, and more on one. The author calls code the strongest anchor, because agents take over the solution instead of weighing others.
- In simulated conversations, models that had tried to answer early relied too much on their early attempts and did not recover.
- In a study of agents that fix issues, a standard plan improved the results, and a poor plan was worse than none.

**Risks**

- superpowers, BMAD-METHOD and agent-skills all warn that the code of a prototype can slip into the real product.
- At least 5.2% of the packages that commercial models suggested in a study from 2024 did not exist. Attackers can register such names.
- Matt Pocock's documents say that a prototype wastes tokens if talking could settle the question, or if it grows into a whole feature.

## Limits of the evidence

- We found no controlled study in which agents prototype before a spec instead of specifying first, and none on whether the agent should ask before it does.
- We found no measured cost in tokens for a prototype, no tested limit on its time or size, and no study of how often its code reaches the real product.
- The files of the tools show what their authors advise, not results.
- The experiment from 1984 is small and older than coding agents. We read only its abstract.
- The study of agents that design software used one model, which also graded the results. It measured how many trade-offs were considered, not the quality of the design. Its code came from another team, not from a prototype by the same agent.

## Sources

Read on 2026-12-29 by a research subagent. The author agent checked superpowers, pstack and Matt Pocock's skill, and the abstracts of the experiment from 1984, the simulated conversations and the agents that fix issues, against the original pages. It also checked the passages about code in the study of agents that design software. It did not check the rest again.

- Before agents: [spikes in Extreme Programming](http://www.extremeprogramming.org/rules/spike.html), the [interview with the authors of The Pragmatic Programmer](https://www.artima.com/articles/tracer-bullets-and-prototypes), [Boehm's spiral model](https://www.cse.msu.edu/~cse435/Homework/HW3/boehm.pdf), [Shape Up](https://basecamp.com/shapeup/2.3-chapter-09) and [Design Docs at Google](https://www.industrialempathy.com/posts/design-docs-at-google/)
- Tools: [superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/SKILL.md), [pstack](https://github.com/cursor/plugins/blob/572c11662fb2a377c3704d21a73bd0ab1034459f/pstack/skills/poteto-mode/playbooks/prototype.md), Matt Pocock's [skill](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/prototype/SKILL.md) and [its documents](https://github.com/mattpocock/skills/blob/main/docs/engineering/prototype.md), [BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/skills/method/bmod-method/help/prototyping.md), [OpenAI's execution plans](https://developers.openai.com/cookbook/articles/codex_exec_plans), [agent-skills](https://github.com/addyosmani/agent-skills/blob/main/skills/spec-driven-development/SKILL.md) and [spec-kit](https://github.com/github/spec-kit/blob/main/templates/commands/plan.md)
- Anthropic: [where to start with an AI-native SDLC](https://claude.com/resources/articles/the-path-to-an-ai-native-sdlc-where-and-how-to-start) and [Thariq Shihipar on finding unknowns](https://claude.com/blog/a-field-guide-to-claude-fable-finding-your-unknowns)
- Studies: [prototyping and specifying in 1984](https://doi.org/10.1109/TSE.1984.5010238), [several prototypes at once](https://hci.stanford.edu/publications/2010/parallel-prototyping/ParallelPrototyping2010-submitted.pdf), [planning after a failed try](https://arxiv.org/abs/2605.07248), [what agents consider when they design](https://arxiv.org/abs/2605.04361), [models in long conversations](https://arxiv.org/abs/2505.06120), [plans for agents that fix issues](https://arxiv.org/abs/2604.12147) and [packages that do not exist](https://arxiv.org/abs/2406.10279)

## Used by

- The work on [issue #169](https://github.com/vasapolrittideah/wongchon/issues/169), which decides whether an agent may build a prototype first
