# Intent and spec formats

Which sections published formats give to a document that says what is wanted and why, and to one that holds requirements and design, how they split content between files, how they mark open questions, and which sections the earlier specs in this repository had.

## What the sources say

**Sections**

| Source | Sections | Required |
|---|---|---|
| Playbook, `intent.md` | Problem, proposed outcome, affected users and systems, constraints, open questions | None. A template "can cover" them |
| Playbook, `spec.md` | No list and no sample. It holds requirements and design, with areas of concern flagged | – |
| spec-kit, `spec.md` | User scenarios with tests and edge cases, requirements, success criteria, assumptions | The first three |
| OpenSpec | `proposal.md`: why, what changes, capabilities, impact. `spec.md`: requirements with scenarios. `design.md`: context, goals and non-goals, decisions, risks, migration plan, open questions | `design.md` only if a condition applies, such as a new dependency or a migration |
| Kiro | `requirements.md`: user stories and criteria in a fixed sentence form. `design.md`: architecture, data, interfaces, errors, tests | Not said |
| BMAD-METHOD, spec for one story | Intent with invariants, out of scope and what must not change. Requirements. Verification, which says how each requirement is proven | All three |
| BMAD-METHOD, solution design | Problem, options, proposed solution, data flows, operation and security, rollout and risks, cost, open questions | All but open questions |
| agent-skills, spec for a change to an existing feature | Objective, current behaviour, new behaviour, success criteria with what must not change, boundaries | Objective, success criteria and changed boundaries |
| agent-skills, `interview-me` | Outcome, user, why now, success, constraint, out of scope, with one line for each | Out of scope is not negotiable |
| agent-skills, `idea-refine` | Problem, recommended direction, assumptions to validate, first scope, what will not be done and why, open questions | Not said |
| superpowers | Points to cover, not headings: intent and why, goals and non-goals, constraints, approaches, what the person decided about the how, what is left to the builder | All, in a line or two each for a small change |
| Matt Pocock's `to-spec` | Problem, solution, user stories, implementation decisions, testing decisions, out of scope, notes | Not said |
| Google, described by Malte Ubl | Context and scope, goals and non-goals, design, alternatives, concerns such as security | None. It is informal |
| Rust RFC | Summary, motivation, two explanations, drawbacks, alternatives, prior art, unresolved questions, future possibilities | Prior art and future possibilities may say "none" |
| Kubernetes and GitLab | Summary, motivation with goals and non-goals, proposal, design details, alternatives. Kubernetes adds risks, drawbacks and a long part on production | At least summary and motivation |
| Shape Up pitch | Problem, how much time it is worth, solution, risks to avoid, what will not be done | All |

**What goes in which file**

- spec-kit keeps implementation out of the spec. BMAD-METHOD keeps plans for single files out of it, so that it stays true whichever way the code is written. Pocock leaves out file paths and most code, because they go out of date quickly.
- The playbook, superpowers, Pocock, Kubernetes, GitLab and Rust put requirements and design in one file.
- OpenSpec says it most clearly: a section that would only repeat an earlier file points to it instead. GitLab allows a copy of the issue in the summary.
- We found nothing in the playbook on how an intent and a ticket divide the content.

**Open questions and concerns**

| Source | How they are marked | Where the answer goes |
|---|---|---|
| Playbook | Open questions in the intent, and flagged concerns in the spec without a fixed form | The product owner settles them before engineers see the spec. The two files record what was asked for and decided, but no place is named for each answer |
| spec-kit | A marker in the text, `[NEEDS CLARIFICATION: …]`, at most three. Other guesses go under assumptions | The answer replaces the marker. A later command also logs question and answer with the date, and corrects text that is no longer true |
| OpenSpec | A section for questions that can safely wait | Every other question is asked at once |
| superpowers | The agent sorts them: already answered, small enough to settle itself, or for the person | The document marks what the agent settled as its own call, and the person gets a list of those |
| Kubernetes | A marked block around the text that is still argued about | The block is edited |
| Rust | A section, split by when each question must be settled | The RFC |

**Options, risks and limits**

- Options that were not chosen have a place in Rust, Kubernetes, GitLab, Google's design documents, superpowers and BMAD-METHOD's solution design. OpenSpec puts them under each decision. The playbook tells people to ask for them, but not where to write them.
- The playbook's sample puts risks in `plan.md`. OpenSpec and Kubernetes put them beside the design, each with what reduces it.
- What must not change has a place of its own in BMAD-METHOD and in the agent-skills spec for a change. Most of the others have none.
- What will not be done has a place in nearly every format. In the playbook, it is only a topic for the conversation.

**Small and large work**

- superpowers and Google keep the same points and write less. spec-kit removes a section that does not apply instead of writing "N/A". OpenSpec leaves out a whole file. BMAD-METHOD names a condition for some sections.

**Template or description**

- spec-kit, OpenSpec, BMAD-METHOD, Rust, Kubernetes and GitLab have template files. agent-skills, superpowers and Pocock keep the format in the text of a skill. Google and Shape Up only describe it.

## What we observed

On 2026-12-29 we read the headings of the 13 `spec.md` files that merged pull requests of this repository link to, from [pull request #125](https://github.com/vasapolrittideah/wongchon/pull/125) to [pull request #161](https://github.com/vasapolrittideah/wongchon/pull/161). No format was fixed when agents wrote them. For the sections on open points and on the agent's own choices, we also read the text.

- Twelve have a section for requirements.
- The specs for issues #143, #144, #145 and #152 have nearly the same sections: what a person decided, requirements, details that the agent filled in, design and risks. Three of them add one or two others.
- Eight have a section for open points or for the agent's own choices, under five names. None of them has a section for each. Five have What the agent filled in or Details that the agent filled in, with choices that a yes to the spec accepts. Two have To confirm or Points to confirm, which also list choices that the agent proposes or has made. One has Concerns, with limits of the work and a guessed cost.
- They have 733 to 2,755 words, with a median of 1,436.
- We found no link to an `intent.md`.

## Limits of the evidence

- No source shows that one set of sections works better than another. The formats are their authors' opinions.
- The playbook shows no `spec.md`, so we do not know what its authors expect in one.
- Nothing was installed or run. For Kiro we read the documentation, not files that it made.
- BMAD-METHOD has many more templates. We read those that seemed closest to our documents.
- Rust, Kubernetes and GitLab write for many reviewers and keep their documents. Wongchon has few reviewers and deletes them.
- All 13 specs of this repository are about rules and documents. None is about code.

## Sources

Read on 2026-12-29 by research subagents. The author agent checked spec-kit, OpenSpec, the BMAD-METHOD spec for one story, agent-skills, superpowers, Pocock, Rust, Kubernetes and GitLab against the files at the commits below. It did not check Kiro, Google and Shape Up again. A second subagent checked the playbook, but could read only about the first 40% of the page word for word.

- [The AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook), the stages Plan, Design and Build
- spec-kit: [the template](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/templates/spec-template.md), and the commands [specify](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/templates/commands/specify.md) and [clarify](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/templates/commands/clarify.md)
- [OpenSpec's schema](https://github.com/Fission-AI/OpenSpec/blob/b5f9e26000d9bc2cae471274a7a06eb5e903e44a/schemas/spec-driven/schema.yaml)
- [Kiro's feature specs](https://kiro.dev/docs/specs/feature-specs/)
- BMAD-METHOD: [the spec for one story](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/method/bmad-agent-dev/references/spec.md) and [the solution design](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/method/bmod-method/doc-templates/template-solution-design.md)
- agent-skills: [`spec-driven-development`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/spec-driven-development/SKILL.md), [`interview-me`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/interview-me/SKILL.md) and [`idea-refine`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/idea-refine/SKILL.md)
- [superpowers' `brainstorming`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/SKILL.md)
- [Matt Pocock's `to-spec`](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/to-spec/SKILL.md)
- [Design Docs at Google](https://www.industrialempathy.com/posts/design-docs-at-google/), 2020
- Templates of [Rust](https://github.com/rust-lang/rfcs/blob/8d5464536b47165c6ddc2d51e5667a482b5c164a/0000-template.md), [Kubernetes](https://github.com/kubernetes/enhancements/blob/f14d7a29aef265cbe175e3fc7108366015163004/keps/NNNN-kep-template/README.md) and [GitLab](https://gitlab.com/gitlab-com/content-sites/handbook/-/blob/3648f36ca0cbccf725678428a8d1e6a5fb123053/content/handbook/engineering/architecture/design-documents/_template.md)
- [Shape Up: write the pitch](https://basecamp.com/shapeup/1.5-chapter-06)

Which work gets a spec is in [documents/which-work-needs-a-spec.md](which-work-needs-a-spec.md).

## Used by

- [conventions/work-documents.md](../../../conventions/work-documents.md#what-they-contain): what `intent.md` and `spec.md` contain
