# Tech stack and structure proposals

When published processes and tools for coding agents settle the tech stack and the folder structure of a project, which document holds them, what must be settled, who approves, and what changes for small work and for a project that already has code.

## What the sources say

**When, where and who approves**

| Source | When the stack is settled | Document | Approval |
|---|---|---|---|
| spec-kit | After the spec. The spec must not name a stack or a code structure | `plan.md` of each feature | Its bundled workflow has one gate for the spec and one for the plan |
| BMAD-METHOD | After the work is split into epics, or before that if there is code to keep | A short architecture document for several epics | The person decides each major choice from options with a recommendation |
| Kiro | In the design, after the requirements | `design.md` of each feature. `tech.md` and `structure.md` describe the whole project | The person confirms the requirements, then the design. Quick Spec has no approval in between |
| Agent OS | Before any feature | `tech-stack.md` | The person names the stack, and is asked to review the files afterwards |
| agent-skills | In the spec | `SPEC.md` | One approval for the whole spec, before any plan or code |
| superpowers | Before the design document | The design document | The person picks one of two or three approaches, then approves the document |
| Matt Pocock's skills | In a conversation before the spec | A section of the spec, and a decision record for a technology that is hard to leave | We found none for the stack alone |

- We found no source with a separate document and a separate approval only for the stack of a new project.
- Google's design documents, as Malte Ubl describes them, treat a new project as the case with the most freedom. The document should quickly narrow the options.

**What must be settled**

| Source | Settled at the start | Left for later |
|---|---|---|
| spec-kit | Language and version, main dependencies, storage, testing, platform, kind of project, performance, constraints, size, and the real folders. Anything unknown is marked | – |
| BMAD-METHOD | Kind of design, boundaries, stack with versions checked on the web, hosting and environments, and a minimal set of folders | Tables, fields and the content of each endpoint. The document lists what it leaves open |
| agent-skills | Framework, language, main dependencies with versions, commands, and where code, tests and documents go | New dependencies during the build are an example of what to ask about first |
| Agent OS | Frontend, backend, database, and other tools such as hosting | Versions and folders |
| Matt Pocock's skills | Modules, interfaces, architecture and schema | File paths, because they go out of date quickly |

- BMAD-METHOD has a test for what belongs in the document. It is all three: two people who build separately could choose differently in a way that does not fit together, the choice is not obvious, and it is a real trade-off.
- Pocock writes a decision record for a database, a message bus, a sign-in provider or a deployment target, and not for every library. His limit is a technology that would take a quarter of a year to replace.
- Michael Nygard, who made decision records popular, calls a decision significant if it affects the structure, qualities such as speed, dependencies, interfaces or the way of building.
- In an experiment by Anthropic, the planning agent stayed at a high level of technical design. The concern was that a detail that is wrong early spreads to everything built on it.

**Small work and trying things out**

- superpowers builds a new script or tool that fits in one file at once, if everything left open has an obvious default, and says which defaults it chose. For everything else, building starts only after the approval, and setting up the project and installing packages count as building.
- BMAD-METHOD's tutorial starts in an empty project with a small program. The agent asks which language to use, writes a short spec and waits for a yes. There is no architecture document.
- agent-skills says that a simple task can have a spec of two lines.
- superpowers lets an agreed trial go ahead without a design, but the code is thrown away. Keeping it is a new request.
- Alistair Cockburn's walking skeleton is a tiny version of the system that does one small thing from end to end and links the main parts. Unlike a trial, it is permanent code with tests.

**A project that already has code**

- BMAD-METHOD reads the code first, confirms the conventions that work, and decides only what the new work adds or changes. It skips the architecture document for a small change that follows a known pattern.
- superpowers does not ask what the project already answers.
- spec-kit records only principles that are already true for the project.
- OpenSpec writes a design document only if a condition applies, such as a new outside dependency or a migration.
- agent-skills writes a small new spec for a later change. One of its examples is another storage engine.

**A lasting copy**

- Kiro and Agent OS keep a file about the stack. BMAD-METHOD keeps lists of the stack and folder trees out of `AGENTS.md`.

## Limits of the evidence

- These sources show what their authors advise, not what works. We found no comparison of the ways.
- A small first task in a new project is hardly ever named. The tutorial of BMAD-METHOD and the rule for one file in superpowers are the closest.
- Nothing was installed or run. For the larger repositories, the subagent read the relevant files and searched the rest.
- The pages of Kiro have no fixed version.
- pstack, Claude Code's documentation, the front page of the twelve-factor app and GitLab's page on design documents said nothing useful on this question. GitLab's page was only searched for keywords.

## Sources

Read on 2026-12-29 by a research subagent. The author agent checked the statements above against the original pages. For spec-kit's page on existing projects, OpenSpec and Agent OS, it searched the files for keywords and did not read them in full.

- spec-kit: [plan template](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/templates/plan-template.md), [the command for a spec](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/templates/commands/specify.md), [workflow](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/workflows/speckit/workflow.yml) and [existing projects](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/docs/how-to/existing-projects.md)
- BMAD-METHOD: [template of the architecture document](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/method/bmod-method/doc-templates/template-arch-spine.md), [design and architecture](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/docs/plan/design-ux-and-architecture.md), [new and existing projects](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/method/bmod-method/help/greenfield-vs-brownfield.md), [tutorial](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/docs/start/build-your-first-change.md) and [what goes in `AGENTS.md`](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/method/bmad-project-context/help/project-context.md)
- Kiro: [steering files](https://kiro.dev/docs/steering/), [requirements first](https://kiro.dev/docs/specs/feature-specs/requirements-first/) and [Quick Spec](https://kiro.dev/docs/specs/quick-spec/)
- [Agent OS: `plan-product`](https://github.com/buildermethods/agent-os/blob/e892e61d322759165e7d9173e92c1010406c9f4d/commands/agent-os/plan-product.md)
- [agent-skills: `spec-driven-development`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/spec-driven-development/SKILL.md)
- [superpowers: `brainstorming`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/SKILL.md)
- Matt Pocock: [`to-spec`](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/to-spec/SKILL.md) and [format of decision records](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/domain-modeling/ADR-FORMAT.md)
- [OpenSpec's schema](https://github.com/Fission-AI/OpenSpec/blob/7c853de78c51fc31a2728296f38eae754b9798d5/schemas/spec-driven/schema.yaml)
- [Design Docs at Google](https://www.industrialempathy.com/posts/design-docs-at-google/), 2020, [Nygard on decision records](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions), 2011, and [Cockburn's walking skeleton](https://web.archive.org/web/2014/http://alistair.cockburn.us/Walking+skeleton), from a copy of 2014
- [Anthropic: harness design for long-running apps](https://www.anthropic.com/engineering/harness-design-long-running-apps)

How agents choose a technology by themselves, and what a later change costs, is in [agents/technology-choices-and-later-changes.md](../agents/technology-choices-and-later-changes.md). The sections of specs are in [documents/intent-and-spec-formats.md](intent-and-spec-formats.md).

## Used by

- [conventions/tech-stack.md](../../../conventions/tech-stack.md): how a project proposes its tech stack and code structure
