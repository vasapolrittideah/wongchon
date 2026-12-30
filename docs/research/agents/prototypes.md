# Prototypes

When it is worth building a prototype before the design of a piece of work is settled, whether a coding agent asks a person first, what is known about prototyping against specifying, where the code is kept while it is being tried, what happens to it afterwards, and where the result is written down. A prototype here is code that is built quickly to find out whether an idea works, before the real build.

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

**Where the code is kept while it is being tried**

| Source | Place | Reason |
|---|---|---|
| pstack | A scratch folder apart from the source of the product. It does not say whether that is outside the repository | The code is thrown away |
| Matt Pocock's skills | In the project, next to the part that it is about, with a name that says prototype | The context is clear, and a design for a screen is judged on the real page |
| BMAD-METHOD | The plan for the prototype names the folder or repository and the branch | Other changes must not get mixed in |
| A team that builds insurance software | A separate repository | The code cannot reach the product by accident |

superpowers and OpenAI's execution plans name no place for a prototype.

**Facts that separate the places**

- Claude Code can give a session a scratchpad, a folder outside the project that it writes to without a prompt. It lasts as long as the transcript of the session, but the operating system can clear it earlier, such as on a restart. It is missing in some setups, such as with an API key.
- A cloud session loses files that exist only on its machine when that machine is reclaimed.
- Node.js looks for packages in the folder of the file and in the folders above it, so a script outside the project does not find the packages of the project.
- A squash merge leaves the single commits of a branch out of the history of `main`. GitHub still keeps the commits of a pull request, so in a public repository everyone can read code that was deleted before the merge.
- GitHub's secret scanning reads the whole history of every branch. It does not see files that were never pushed.

**What happens to the code afterwards**

| Source | The real build | Condition or reason |
|---|---|---|
| superpowers | Written anew | Keeping the code of a spike is a new request that needs its own yes. Its rule for tests says not to keep code as a reference, because the agent will adapt it |
| pstack | Written anew | The result of a prototype is the decision, not code to ship |
| Matt Pocock's skills | Mixed | The logic is written from the start as a small module that can move into the real code. The page around it does not move. The chosen design of a screen is rewritten, because the prototype has no tests and little error handling. The rest goes to a branch that is never merged |
| BMAD-METHOD | Thrown away, kept, or the idea is dropped | Kept code is treated like an existing codebase, with a plan and recorded decisions |
| OpenAI's execution plans | May be kept | The plan says beforehand when the prototype is promoted or discarded |
| The team that builds insurance software | Written anew | What lasts is the specification, not one version of the code |

**Where the result is written down**

- BMAD-METHOD writes the question, and the result that would end the idea, before anything is built, because a bar that is set after the results makes them look better. A section called Outcome then holds the verdict, what was learned, what was faked, and what happens to the code.
- Matt Pocock's skills put the answer and the question in a permanent place: a commit message, a decision record or the issue. The issue also links to the branch with the prototype.
- OpenAI's execution plans have a section for surprises, with short evidence such as the output of a test, and a log of decisions.

**What is known about the code afterwards**

- Thariq Shihipar of Anthropic may give both the spec and the prototype to a new session that builds the real thing.
- In a test of 15 coding agents that kept extending their own code, its structure got worse in 77% of the runs. Better instructions improved the start, but not the rate at which the code got worse.
- In 660 trials, Claude Code solved as many tasks in messy code as in clean code. Clean code took 7 to 8% fewer tokens.
- In interviews with 13 startups, building on an early prototype was fast at first and led to rewriting and large refactoring later.

**Risks**

- superpowers, BMAD-METHOD and agent-skills all warn that the code of a prototype can slip into the real product.
- At least 5.2% of the packages that commercial models suggested in a study from 2024 did not exist. Attackers can register such names.
- Matt Pocock's documents say that a prototype wastes tokens if talking could settle the question, or if it grows into a whole feature.

## Limits of the evidence

- We found no controlled study in which agents prototype before a spec instead of specifying first, and none on whether the agent should ask before it does.
- We found no measured cost in tokens for a prototype, no tested limit on its time or size, and no study of how often its code reaches the real product.
- We found no measurement of whether the place of the code affects how often it ends up in the product. What the insurance team says about it comes from a single case without a comparison.
- We did not look for studies on where the result of a prototype should be written down. The three examples show only what their authors advise.
- We found no study that compares agents that continue a prototype with agents that start anew from a spec, no measured cost of writing the code twice, and none on whether an agent copies a prototype that it can still see or whether deleting it first helps.
- The test of agents that extend their own code has no comparison with starting again. The interviews with startups are about whole products and measured nothing.
- GitHub's pages that we read do not say how long it keeps the commits of a pull request.
- The files of the tools show what their authors advise, not results.
- The experiment from 1984 is small and older than coding agents. We read only its abstract.
- The study of agents that design software used one model, which also graded the results. It measured how many trade-offs were considered, not the quality of the design. Its code came from another team, not from a prototype by the same agent.

## What we observed

We tested this on 2026-12-29, on macOS with Node.js 24.2.

- A script in a folder inside a project could import a package from the `node_modules` folder of that project. The same script outside the project failed with `ERR_MODULE_NOT_FOUND`.
- `refs/pull/173/head` of this repository could still be fetched after the pull request was merged and its branch deleted.

## Sources

Read on 2026-12-29 by a research subagent. The author agent checked superpowers, pstack and Matt Pocock's skill, and the abstracts of the experiment from 1984, the simulated conversations and the agents that fix issues, against the original pages. It also checked Claude Code's page on the scratchpad, the sentence of the insurance team on its repository, and the passages about code in the study of agents that design software. For what happens to the code afterwards, it checked superpowers, Matt Pocock's files, BMAD-METHOD, OpenAI's page, and the abstracts on extended code and on clean and messy code. It read the three sources on where the result is written down itself. It did not check the rest again.

- Before agents: [spikes in Extreme Programming](http://www.extremeprogramming.org/rules/spike.html), the [interview with the authors of The Pragmatic Programmer](https://www.artima.com/articles/tracer-bullets-and-prototypes), [Boehm's spiral model](https://www.cse.msu.edu/~cse435/Homework/HW3/boehm.pdf), [Shape Up](https://basecamp.com/shapeup/2.3-chapter-09) and [Design Docs at Google](https://www.industrialempathy.com/posts/design-docs-at-google/)
- Tools: [superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/SKILL.md), [pstack](https://github.com/cursor/plugins/blob/572c11662fb2a377c3704d21a73bd0ab1034459f/pstack/skills/poteto-mode/playbooks/prototype.md), Matt Pocock's [skill](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/prototype/SKILL.md) and [its documents](https://github.com/mattpocock/skills/blob/main/docs/engineering/prototype.md), [BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/skills/method/bmod-method/help/prototyping.md), [OpenAI's execution plans](https://developers.openai.com/cookbook/articles/codex_exec_plans), [agent-skills](https://github.com/addyosmani/agent-skills/blob/main/skills/spec-driven-development/SKILL.md) and [spec-kit](https://github.com/github/spec-kit/blob/main/templates/commands/plan.md)
- Places: the [team that builds insurance software](https://arxiv.org/abs/2612.15607), Claude Code's [scratchpad](https://code.claude.com/docs/en/claude-directory#session-scratchpad-directory) and [cloud sessions](https://code.claude.com/docs/en/claude-code-on-the-web#environment-expired), [how Node.js finds packages](https://nodejs.org/api/modules.html), GitHub on [merging](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/about-pull-request-merges), on [the commits of a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/checking-out-pull-requests-locally) and on [secret scanning](https://docs.github.com/en/code-security/concepts/secret-security/about-secret-scanning), and the [plan for a prototype in BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/skills/method/bmod-method/doc-templates/template-prototype-plan.md)
- Afterwards: the superpowers skill for [tests](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/test-driven-development/SKILL.md), Matt Pocock's files on [logic](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/prototype/LOGIC.md) and [screens](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/prototype/UI.md), [agents that extend their own code](https://arxiv.org/abs/2603.24755), [clean and messy code](https://arxiv.org/abs/2605.20049) and [prototypes in startups](https://arxiv.org/abs/2308.09438)
- Anthropic: [where to start with an AI-native SDLC](https://claude.com/resources/articles/the-path-to-an-ai-native-sdlc-where-and-how-to-start) and [Thariq Shihipar on finding unknowns](https://claude.com/blog/a-field-guide-to-claude-fable-finding-your-unknowns)
- Studies: [prototyping and specifying in 1984](https://doi.org/10.1109/TSE.1984.5010238), [several prototypes at once](https://hci.stanford.edu/publications/2010/parallel-prototyping/ParallelPrototyping2010-submitted.pdf), [planning after a failed try](https://arxiv.org/abs/2605.07248), [what agents consider when they design](https://arxiv.org/abs/2605.04361), [models in long conversations](https://arxiv.org/abs/2505.06120), [plans for agents that fix issues](https://arxiv.org/abs/2604.12147) and [packages that do not exist](https://arxiv.org/abs/2406.10279)

## Used by

- The rules in [conventions/prototypes.md](../../../conventions/prototypes.md)
- The note on prototypes for Step 6.2 in [ROADMAP.md](../../../ROADMAP.md)
