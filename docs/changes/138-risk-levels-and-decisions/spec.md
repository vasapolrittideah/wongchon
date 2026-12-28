# Where a person must decide, based on risk

The requirements and the design for [issue #138](https://github.com/vasapolrittideah/wongchon/issues/138), which belongs to Step 3.2 of the [roadmap](../../../ROADMAP.md). [@vasapolrittideah](https://github.com/vasapolrittideah) settled the four topics below on 2026-12-28, one at a time. [Points to confirm](#points-to-confirm) lists what the agent added while writing them down.

## Requirements

The acceptance criteria are in the issue. While settling the second topic, @vasapolrittideah added a goal: **a person should read less and not become the bottleneck.** The agent analyses the change and says what the person has to decide. The person does not read the whole diff to find that out.

A person still decides every merge.

## Design

### 1. Risk levels

The level says how much harm a change could do if it is wrong. It does not depend on the size of the work or the number of changed lines.

| Level | A change belongs here when | Examples |
|---|---|---|
| **Low** | Nothing behaves differently | A clearer explanation in a document, a comment in the code |
| **Medium** | Behaviour changes in a contained place, and a revert puts everything back | A new filter on a list |
| **High** | At least one is true: a revert does not put everything back, CI cannot show that it is right, such as when that depends on real data, or it reaches beyond the part it was meant for | Moving data, changing what a user is allowed to do |

- **Always High, in every project:** a change to how these work: sign-in or permissions, secrets, money, deleting or moving data, and CI. A corrected comment in such a file changes nothing about how it works, so it stays Low.
- **Rules and instructions that agents follow** are High when their meaning changes, because they reach all later work. New wording with the same meaning is Low.
- **Differences between projects:** a project can name sensitive areas of its own. They can only raise a level, never lower it. They are facts about the project, like its commit scopes, so the rule stays the same for everyone.
- **When in doubt,** choose the higher level.

**Who sets it:**

1. The agent that does the work proposes the level. A person can change it.
2. The reviewing agent rates the change again from the real diff. If the two differ, the higher level counts until a person decides.
3. If the risk turns out higher during the work, the agent corrects the issue and tells the person. If it becomes High before the build is finished, the agent stops and waits for a yes to the plan for the rest.
4. An agent can propose a lower level, but only a person can agree to it.

**Where it is written:** every issue ends its Context section with two lines in a fixed form. In work with sub-issues, the parent has the first line and each sub-issue has the second.

```markdown
Work size: medium, because there are several reasonable ways to do it.
Risk: high, because a revert does not bring back the deleted data.
```

There is no label for the size or the risk. Step 5.3 considers a `risk/` label again, once a tool would read it.

### 2. What each level changes

| | Low | Medium | High |
|---|---|---|---|
| **Before Build** | The agent goes on | The agent tells the person the plan and goes on | A person approves the plan |
| **What a person reads before the merge** | The decision brief | The decision brief, and the code only where a decision needs it | The decision brief, and the lines that make the change High, which the brief points to |
| **Another look by an agent when commits arrive after the person has started reviewing** | Only if they go beyond what was asked | Only if they go beyond what was asked | Always |
| **Who decides the merge** | A person | A person | A person |

- Work that needs design still waits for a yes to `spec.md`, whatever the risk.
- **In a team,** High needs no extra approval. Another person already reviews every pull request, so two people are involved: the one who directs the agent and the one who reviews. A person who works alone does both.
- **For a change to a rule,** a yes to what the rule will say also counts as the yes to the plan.

#### The decision brief

The brief is a short text that a person can decide from without opening the diff. It should take about a minute to read. It has four parts, in this order:

1. **What to decide.** Only what a person has to settle. Each item gives the options, the evidence, the risk and, last, the agent's recommendation. If there is nothing besides the merge itself, it says so and never makes something up. Below that, one line for each choice that the agent made by itself and that the person may want to change.
2. **What changes** for the people who use the product, and the risk level with its reason.
3. **Warnings,** only those that apply: data that is moved or deleted, permissions, a new dependency, an API that no longer works with older code, a default value that changes.
4. **What was not checked,** and what the checks could have missed.

To keep a brief from misleading the person who reads it:

- **The reviewing agent writes it,** not the agent that wrote the change. It compares the description of the pull request with the diff. The author agent passes the brief on unchanged, and can add a note below it.
- Every claim links to a line or to the result of a run.
- If the agent cannot say what the checks could have missed, the person reads that part of the code.
- When a problem appears after the merge, its issue says what the brief said about it, or that it said nothing. Phase 8 uses this to decide whether Low work can merge without a person.

The rule that a person forms a view from the diff before reading the agent's review goes away.

**What it costs:** a problem that the agents and CI all miss is now more likely to reach `main`, because no person reads the rest of the diff.

### 3. When an agent stops and asks

There are two normal moments for questions: **before Build,** when the work needs design or is High, and **before the merge.** In between, the agent stops only for something on this list.

| Now | From now on |
|---|---|
| After writing `intent.md` or `spec.md` | Stays |
| Before building high-risk work | Stays. Medium work that is High sends `spec.md` and `plan.md` together and asks once. In large work, each sub-issue has its own plan |
| When the work differs from an accepted `spec.md`, or from the approved plan of high-risk work | Narrower: only if the difference changes a requirement, something that users notice, a choice that a person made, or how a risk is controlled. Otherwise the agent corrects the document, goes on and lists it in the brief |
| Settling an open choice | Narrower: only if users notice the result, later work will follow it as an example, or it is hard to undo. Otherwise the agent chooses and lists it in the brief |
| What is left after the last round of review, and a disagreement between the two agents about something that blocks the merge | Moves into the brief. A person still decides it |
| Adding or changing a rule | Stays |
| Starting work that nobody asked for, or changing what the work covers or what an acceptance criterion means | Stays |
| A command that affects production, real data or the work of others | Stays |
| Merging, or releasing a version | Stays |
| Deleting work that is not merged, changing a repository setting, closing an issue without doing the work | Stays |
| Resolving a person's comment, dismissing "Request changes" | Stays |
| Treating a found secret as a false alarm, bypassing push protection, and the steps for vulnerabilities | Stays |

The cases in the other files of `conventions/`, such as asking before deleting a file that Git ignores, stay as they are.

**How to ask:**

- **One topic at a time** for anything large, anything with options to compare, or anything whose answer affects another question. Wait for the answer before the next topic.
- **Together, at most three,** for small questions that do not depend on each other and need only a short answer. When unsure, ask one at a time.
- Ask everything that is already known before Build starts, even if it takes several messages.
- Give the options, the evidence and the risk first, and the recommendation last.
- While waiting, go on with work that does not depend on the answer.

### 4. When an agent may start on an issue

Nothing marks an issue as ready. An agent may start when all three are true:

1. **A person asked for it in chat,** by naming the issue or by agreeing when the agent proposed it. One message can name several issues. Each still gets a session of its own.
2. **It is free:** the status is `Backlog` or `Todo`, and nothing that blocks it is still open.
3. **It is complete:** the acceptance criteria can be checked, and the lines with the size and the risk are there. The agent adds a missing line itself. If the goal or a criterion is unclear, it asks before it starts.

Agents still never set `Draft` or `Todo`. Phase 8 compares these statuses with a label again, when agents may pick work without a person watching.

## Why, and what was not chosen

| Choice | Why | Not chosen |
|---|---|---|
| Three levels, by the harm of a mistake | Low is needed as a group of its own for the goal in [ADR-0001](../../decisions/0001-adapt-the-two-ai-native-sdlc-articles.md#the-goal-for-low-risk-work). GitLab [sorts changes in one of its projects](https://gitlab.com/components/agents-and-flows/gitlab-merge-request/-/blob/main/instructions/278964/code.md) in nearly the same way. We found no study of how many levels work best | Two levels, because they would have to be split later. Levels from a list of areas alone, because a corrected comment in a sensitive file would count as risky |
| Two lines in the issue | The reason has to be there anyway, and a label would be a second copy | Labels for the size and the risk. GitHub does not limit a group of labels to one, and does not copy them to the pull request |
| A person reads a brief | It follows [`ketchup`](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/ketchup/SKILL.md) in pstack, which lists only what waits for the person, with enough to decide. The [Claude Code team](https://claude.dev/blog/solving-code-review-at-anthropic/) also moved most reading to machines, but people still review risky code | Reading every line of high-risk work and the main code of the rest, which is the rule now. Reading only the brief at every level, because Dex Horthy's team [stopped reading code and later rewrote it](https://github.com/humanlayer/advanced-context-engineering-for-coding-agents/blob/main/wsff.md) |
| The reviewing agent writes the brief | In [a study](https://arxiv.org/abs/2601.04886), 406 of 974 pull requests by agents that were checked by hand had a description that clearly disagreed with the code. Its abstract does not say how the 974 were chosen | The author agent |
| No extra approval in a team | A team of two could not follow it | Two reviewers for High |
| Fewer stops, from a list of named actions | Anthropic [reports](https://claude.com/blog/auto-mode-default-in-claude-code) that people approve 97% of permission prompts but reject 39% of plans. In [another study](https://arxiv.org/abs/2607.02294), agents acted almost as often when the possible damage was large as when it was small, so a rule cannot rely on them sensing danger | Asking at each difference from `spec.md`, as now. Letting the agent judge by itself what is dangerous |
| One topic at a time | An answer often changes the next question. The skills we compared disagree about asking in groups, but all of them keep dependent questions apart. We found no study that compares the two | Asking everything at once |
| No mark for a ready issue | Agents use the person's account, so GitHub cannot show who set a mark | `Draft`, which says only that an issue is not ready. `Todo`, which GitHub also sets when a person is assigned. A `ready-for-agent` label, which helps only agents that pick work by themselves |

**Guesses:** one minute for the brief and three questions together. The trial project will test both. We found no study that compares deciding from a brief with reading the diff.

## Points to confirm

@vasapolrittideah has not seen these yet. The agent added them because the agreed text left a gap.

1. **A new decision record, ADR-0005,** for the levels, the brief and the narrower stops. ADR-0001 says that an agent always stops when the plan differs from the spec, and that a person reads every line of high-risk work. Both change, so those parts of ADR-0001 become links to the new record, as [AGENTS.md](../../../AGENTS.md#documents) asks. The alternative is to correct ADR-0001 itself with a note.
2. **Which reviewing agent writes the brief.** Each round has a new agent, and later rounds read only what changed. The agent of the first round writes the brief, and the agent of each later round updates it. If the agent's review is skipped, the author agent writes it.
3. **Where the brief is.** For a person who works alone, in chat only. In a team, the reviewer cannot see that chat, so the agent also posts the brief as a comment on the pull request.
4. **The brief replaces the summary** that an agent gives before it asks to merge. The link, the full ID of the commit and every `FAILED` and `NOT TESTED` line stay in it, because the rules for merging need them.
5. **Work without an issue,** such as an update from Renovate, has its risk only in the brief.

## Files that change

| File | Change |
|---|---|
| `conventions/issues.md` | The levels, who sets them and the two lines replace the temporary definition of high risk. The three conditions for starting |
| `conventions/pull-requests.md` | What a person reads at each level, the decision brief, and the new rule for commits after a review |
| `REVIEW.md` | The list under Read every line goes away. The reviewing agent rates the risk and writes the brief |
| `AGENTS.md` | The shorter list under When to ask, and how to ask |
| `conventions/merging.md` | The brief replaces the summary before a merge |
| `conventions/handoffs.md` and `conventions/work-documents.md` | When a difference from `spec.md` or the plan needs a yes, and sending both together |
| `conventions/vulnerability-reports.md` | The new names of the levels, and the same change for a spec and a plan in comments |
| `conventions/labels.md` | Why the size and the risk have no label |
| Both issue templates | The two lines at the end of Context |
| `docs/decisions/` | ADR-0005, and links to it in the parts of ADR-0001 that it replaces |
| `docs/principles.md` | Sensitive areas are facts about a project |
| `docs/research/` | What the outside sources say about levels, what people read, and when agents ask. Each figure is checked against its source first |
| `GLOSSARY.md` | Decision brief is new, and Risk level changes |
| `ROADMAP.md` | The settled notes go away. New notes: a `risk/` label for Step 5.3, where a project names its sensitive areas for Step 4.5, the two guesses for Step 6.2, and marks for ready issues for Phase 8 |

The files that agents read in every session or for every issue should not grow much. The pull request will say how many words each one gained or lost.

## Out of scope

- Which findings block a merge, which belongs to [issue #139](https://github.com/vasapolrittideah/wongchon/issues/139). Step 3.2 is done when both issues are closed.
- Merging Low work without a person, which Phase 8 decides.
- Hooks that enforce an approval, which belong to Step 5.3.
