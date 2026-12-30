# ADR-0001: Adapt the two AI-native SDLC articles to one person

[@vasapolrittideah](https://github.com/vasapolrittideah) decided this on 2026-12-27, one topic at a time, in [issue #115](https://github.com/vasapolrittideah/wongchon/issues/115).

## Context and problem statement

Wongchon is founded on two articles from Anthropic about building software with AI agents: **the playbook** and **the second article**. The [research file](../research/agents/ai-native-sdlc.md) says what each one advises and where they disagree.

The articles are written for companies with a product owner, a tech lead, a release manager and other roles. Wongchon is for solo developers and small teams. Which advice does it take, which does it change, and which does it leave out?

## Considered options

The option in bold was chosen.

| Question | Options |
|---|---|
| Which work gets `intent.md` and `spec.md`? | All work, as files · **By the size of the work** · No files, only issues and pull requests |
| What does medium work write? | Only the issue · A design section in the issue · **A short `spec.md`** |
| Where is the `spec.md` of medium work? | **On the work branch** · Merged first, in a pull request of its own |
| What says what a feature must do now? | **Tests** · A spec for each feature that is always updated · Tests and a short file for each feature |
| What happens to `intent.md` and `spec.md` after the work? | Kept with a note that they are old · Moved to an archive folder · **Deleted, after moving what still matters** |
| Where is the plan? | **In `plan.md` on the work branch** · Only in the session · In a comment on the issue |
| Does a person approve each pull request? | Yes, and reads all of them equally closely · **Yes, and reads as closely as the risk asks for** · Not for low risk |
| Does a person approve the plan? | Always · **Only for high risk** · Never |
| Does a person approve each edit and command in Build? | Always · Only for high risk · **No, auto mode is allowed for all work** |
| When is a test written first? | For every change of behaviour · **For bugs** · Never required |
| Which evals come first? | None · **Evals of the review** · Evals of the review and of the agent's setup |
| Who allows a release to production? | **A person, each time** · Nobody, because a merge is enough · Each project chooses |
| What does an agent do when production has a problem? | Nothing, people watch · **Finds the cause and opens an issue** · Opens a pull request with a fix |
| Who starts the next stage? | A person, each time · **The agent, inside one issue** · The merged file, without a person |
| What do we measure? | Nothing · **A few numbers** · Every practice, as in the playbook |

## Decision outcome

Wongchon keeps the six stages of the playbook and people's decisions between them. It leaves out what needs several people or a Team or Enterprise plan. It uses fewer documents than the playbook, and deletes them when the work is done.

Two stages have other names than in the playbook: Plan is **Define**, and Test is **Verify**. @vasapolrittideah changed them on 2026-12-28, in [issue #119](https://github.com/vasapolrittideah/wongchon/issues/119), because the old names were easy to confuse with `plan.md`, with the tests in the code and with the commit type `test`. The new names did not change what happens in each stage.

The agent's review of a pull request belongs to Verify, while the text of the playbook puts it in Deploy. @vasapolrittideah decided this on 2026-12-28, in [issue #134](https://github.com/vasapolrittideah/wongchon/issues/134), and the five rows about review moved to the table for Verify. The reason is in [conventions/handoffs.md](../../conventions/handoffs.md), which says what each stage gives to the next.

In the tables below, **Take** means as the article says, **Change** means in another form, **Leave out** means not at all, and **Later** names the step of the [roadmap](../../ROADMAP.md) that decides.

### Where the two articles disagree

- **Human approval:** Wongchon follows the playbook. A person decides every merge. From the second article it takes risk levels, which say what the person [reads](0005-let-a-person-decide-from-a-brief.md). Its lighter approval stays a [goal](#the-goal-for-low-risk-work).
- **Design documents:** Wongchon follows neither fully. Work that needs design gets a `spec.md`, as in the playbook. Work that does not gets none, and no spec is kept after the work.

They stress different things on four other points:

| Point | What Wongchon does |
|---|---|
| Where to start | Neither. Adopters get all the rules at once |
| How to introduce an agent | The second article: by hand, then in shadow, then automated. In shadow, the agent judges real work, but nothing depends on its answer |
| Evals | The second article: first a small set that tests the review |
| Where an accepted intent goes | The playbook: into `main`, not into a feature branch |

### Sizes of work and their documents

Two questions decide the size:

1. **Does the work need design first?** Yes, if there is more than one reasonable way with real trade-offs, or if it changes something that other parts rely on, such as an API, the structure of the data, a new service or a main dependency.
2. **Does it need several pull requests?**

| Size | Needs design | Pull requests | Issue | `intent.md` | `spec.md` | `plan.md` |
|---|---|---|---|---|---|---|
| **Small** | No | One | Yes | No | No | No |
| **Small, in several pieces**, such as a new name everywhere | No | Several | Parent and sub-issues | No | No | No |
| **Medium** | Yes | One | Yes | No | Yes | Yes |
| **Large** | Yes | Several | Parent and sub-issues | Yes | Yes | One for each sub-issue |

- The agent proposes the size in the issue, with the reason. A person can change it.
- If the agent cannot tell small from medium, it chooses medium.
- If the work turns out to be larger, the agent stops, tells the person and writes the missing document first.

**Why:** the playbook does not ask for an intent for every change, but gives no rule. Other processes mostly look at [uncertainty and breadth](../research/documents/which-work-needs-a-spec.md), which the first question covers. Medium and large work use the same `spec.md`, so that the agent follows the same steps.

### Where each document lives

| Document | Holds | Place | Deleted |
|---|---|---|---|
| `intent.md` | What is wanted and why | Merged into `main` | In the last sub-issue |
| `spec.md` of large work | Requirements and design | Merged into `main`, because every sub-issue needs it | In the last sub-issue |
| `spec.md` of medium work | The same | Only on the work branch | Before the pull request is ready for review |
| `plan.md` | Only what will be done, in which order, and what proves it | Only on the work branch | Before the pull request is ready for review |

- `plan.md` holds only the plan. It never holds a requirement, a design choice or a reason that `spec.md`, `intent.md` or the issue does not have. It links to them instead, so nothing is lost when it is deleted. Something new that comes up during the work goes to its real place at once, such as `spec.md`.
- The pull request of medium work links to the last version of `spec.md` at its commit, so that the person and the reviewing agent can compare it with the code. The parent issue of large work links to both files in the same way.

**After the work, tests say what a feature must do now.** Issues and old specs are history. Before a spec is deleted, what still matters moves:

| What the spec holds | Where it goes |
|---|---|
| Behaviour that must stay true | A test |
| A number for quality that must be kept | The [quality bar](../../conventions/quality-bar.md) |
| The reason for an important choice | A decision record, if it meets the [test](../../AGENTS.md#documents) |
| The reason for a small choice, or something left out on purpose | A comment in the code, and a test if possible |
| The structure of the system | `ARCHITECTURE.md` |
| A word with a special meaning | `GLOSSARY.md` |
| Work that is not done | A new issue |

Most of this moves in the pull request that builds each part. The last one goes through the spec point by point and says where each point went.

**Why:** in a study of specs that were kept, [code and tests changed together while the spec stayed behind](../research/documents/requirements-after-a-merge.md). Agents tend to follow a document that is out of date. The playbook commits these files, and we found nothing in it on what happens to them later, so the deletion is our own design.

### Define and Design

| Practice | Choice | What Wongchon does |
|---|---|---|
| Claude asks questions and drafts the intent, and the person corrects it | Take | |
| Keep the intent in the repository of the product | Take | In [`docs/active-work/`](../../conventions/work-documents.md#where-they-live), with [fixed sections](../../conventions/work-documents.md#intentmd) |
| An intent is accepted when it is merged | Take | |
| One `spec.md` holds requirements and design | Take | |
| Claude marks its concerns in the spec, and the owner of each policy settles them | Change | The person in charge of the work settles all of them before the build |
| Security and privacy of a design are assessed separately | Change | This is part of checking `spec.md`, and closer for high risk |
| One source of truth for each kind of file | Take | Our rule for [issues](../../conventions/issues.md#where-work-is-tracked) is stricter: we never sync them with another tool |
| Plan more in prototypes and less in design documents | Change | An agent may build a [prototype](../../conventions/prototypes.md) within narrow limits before `spec.md` is accepted. It answers one question, does not replace the spec, and is thrown away |
| Mock up screens in Claude Design | Change | Allowed, not required |
| Smaller specs for each team | Leave out | Needs several teams |

### Human approval and risk

| Practice | Choice | What Wongchon does |
|---|---|---|
| Risk levels for changes | Take | The size decides the documents, and the risk decides what a person approves and reads. Names and criteria: [ADR-0005](0005-let-a-person-decide-from-a-brief.md) |
| A senior engineer and the person responsible for controls sort the changes | Change | The agent proposes the level with the reason, and a person can change it |
| The same change can have another risk in another codebase | Take | [ADR-0005](0005-let-a-person-decide-from-a-brief.md) |
| A person accepts the plan | Change | Only for high risk. Otherwise the agent tells the person the plan in chat and goes on |
| The agent that wrote the code cannot approve it | Take | Our rule is stricter: [no agent's review is an approval](../../conventions/pull-requests.md#review) |
| Separate roles, from product owner to release manager | Change | One person can hold all of them |
| Claude Approvals decides who must approve | Leave out | Needs a Team or Enterprise plan and is in beta |

- The agent waits for the person after writing `intent.md` and `spec.md`.
- When it asks again because the work departs from the spec, or from a high-risk plan that the person approved: [ADR-0005](0005-let-a-person-decide-from-a-brief.md).
- High-risk work that is small has no `plan.md`. The agent sums up its approach in chat, waits, and [records the yes](../../conventions/work-documents.md#recording-a-yes) in the issue.

#### The goal for low-risk work

Later, low-risk work should merge without a person's approval, as the second article describes. This must first be shown to be safe:

- The agent's review finds enough of the problems in past pull requests.
- The agent rarely rates high-risk work as low.
- Little of the merged work has to be reverted or fixed later.

Step 6.3 sets the numbers, and Phase 8 decides. Until then a person decides every merge.

### Build

| Practice | Choice | What Wongchon does |
|---|---|---|
| Start in plan mode and commit `plan.md` | Change | Only for medium and large work, and the file never reaches `main` |
| Update `plan.md` in the same commit when the work departs from it | Take | When the agent asks first: [ADR-0005](0005-let-a-person-decide-from-a-brief.md) |
| Ask what could break, what is riskiest and which options were left out. The plan is ready when someone who never saw the conversation could follow it | Change | The answers go in [`spec.md`](../../conventions/work-documents.md#specmd). A plan is ready when that person could build from it together with the issue and `spec.md`, and the agent [checks five points](../../conventions/work-documents.md#planmd) itself. `plan.md` still holds only the plan |
| Auto mode for routine work only | Change | Allowed for all work, but not required. A command that affects production, real data or the work of others [always asks first](../../conventions/risky-commands.md) |
| `CLAUDE.md` of less than a page | Change | Short, with links to the details, and no fixed length, because the [evidence on length conflicts](../research/agents/rules-and-strong-models.md) |
| A mistake that Claude makes twice goes into `CLAUDE.md` | Change | First a check that catches it. A rule only [if no tool can check it](../../REVIEW.md#who-checks-what) |
| Skills for knowledge that is applied the same way each time, tested to start when they should | Take | Which ones: Steps 2.3 and 5.3 |
| Hooks for rules without exceptions, fast and only on the changed file | Take | Step 5.3 |
| Hooks that ask a person belong in Deploy, because they would stop sessions that run in parallel | Change | In Build, only commands that affect production, real data or the work of others ask |
| A check that is repeated by hand becomes a skill | Change | First a command or an automatic check. A skill only when it takes judgement |
| One worktree for each session | Take | [Already a rule](../../conventions/branches.md#one-worktree-for-each-branch) |
| Two or three sessions at the same time | Change | Our limit is [three open branches](../../conventions/branches.md) |
| Split parallel work by files, and run tasks that share files one after another | Take | With Blocked by between the sub-issues |
| Subagents for jobs that come back | Take | For research, for checking, and for a problem that three attempts did not solve. The agent chooses other uses, but [only one agent at a time changes files](../../conventions/agent-workflow.md#working-with-subagents) |

**Why auto mode for all work:** a change on a branch can be undone. High-risk work already has a plan that a person approved and a person who decides the merge. What that person reads is in [ADR-0005](0005-let-a-person-decide-from-a-brief.md). What agents may do [without asking](../../AGENTS.md#when-to-ask), such as pushing their own branch, stays allowed.

### Verify and evals

| Practice | Choice | What Wongchon does |
|---|---|---|
| Tests and the build run with one command | Take | `mise run check` |
| A goal that can be measured | Take | The criteria in the issue and `spec.md` |
| For a bug, commit a failing test first, then fix the code without changing it | Take | Always. The two commits are pushed together, so that the check before a push passes |
| Protect the tests | Change | Covers all tests. [A test may change](../../conventions/tests.md#weakening-a-test) when the wanted behaviour changes, and the pull request says so |
| Compare a screenshot with the design | Change | For work with [screens](../../conventions/evidence.md#screens). The agent also reads the values from the running screen |
| Done means that the checks ran and their output is shown | Take | [Verification](../../conventions/pull-requests.md#verification) in the pull request, without the output of CI |
| A subagent with a fresh context does the last check | Take | [The agent's review](../../conventions/pull-requests.md#the-agents-review) |
| Claude reviews every pull request with `REVIEW.md` | Take | With a subagent, not the managed Code Review, which needs a Team or Enterprise plan |
| `/security-review` and an open source GitHub Action for security reviews, for teams without the managed products | Change | The agent that reviews gets [security instructions](../../REVIEW.md#security), for code and for instructions that agents follow, whatever the risk. A person can still [ask for the command](../../conventions/pull-requests.md#review-commands). The action needs an API key |
| Review findings do not block by themselves | Change | A `(blocking)` one is [settled before the merge](../../REVIEW.md#comments) |
| A limit on small remarks | Leave out | They are marked `(non-blocking)`, and the reviewer is told not to look for something to say |
| Adjust the review once a month | Change | When the same kind of problem comes back |
| A faster set when tests take more than two minutes | Change | The idea without the number, because the article gives no reason for it |
| Run `/code-review` before the pull request | Leave out | Only [when a person asks for it](../../conventions/pull-requests.md#review-commands), because we [found no measurement](../research/pull-requests/code-review.md#limits-of-the-evidence) of what it finds or costs. The trial project will test it |
| Run `/verify` before the pull request | Leave out | The agent [uses the product](../../conventions/evidence.md#using-the-product) itself, because only a person can start `/verify`. See [the research](../research/agents/evidence-that-a-change-works.md) |
| Test the reviewer on a small set of past problems | Take | Collected from the start of the trial, with some changes that have no problem. Runs when the review rules or the model change |
| Make evals from past pull requests with `/eval-builder` | Later | Step 6.4 |
| Test changes to the setup with 20 to 50 tasks | Later | Phase 8, when there is enough work on code |
| Replace cases that no longer show a difference | Take | When the set is large enough |
| Record sessions, so that they can become evals | Change | Keep only the cases where the review missed something |

For a feature, every criterion about behaviour has [a test](../../conventions/tests.md#tests-for-the-criteria) before the pull request opens. The tests are written from the criteria, not from the code, and the reviewing agent compares the two. Writing them first is advice, for work where the right result is clear and has many cases.

**Why:** if tests say what a feature must do, a test written from wrong code would make the mistake permanent. We found [no evidence that telling an agent to write tests first helps in general](../research/agents/tests-and-regressions.md), and one study with small models found the opposite. For a bug, a test that never failed does not show that it catches the bug.

### Deploy

| Practice | Choice | What Wongchon does |
|---|---|---|
| A release manager authorises production | Change | The agent prepares the release, and a person allows each one. This stays when low-risk work can merge by itself |
| An agent deploys freely in development | Take | |
| Rolling back is one command that is practised often | Change | The command must exist and have worked once before the first release to production, unless the product [cannot be rolled back at all](../../conventions/rollbacks.md#the-section-in-commandsmd). The [rules for rollbacks](../../conventions/rollbacks.md#practising) say when it is practised again |
| Write each approval that must stay as a hook that says how to get it | Take | Step 5.3 |
| Hooks that nobody can switch off, in managed settings | Leave out | Needs an organisation |
| Agent jobs run in a sandbox, with short-lived access and no production credentials | Take | For jobs that run without a person |
| Agents in CI only read at first, and write later | Take | Whether there are any: Step 5.2 |
| Everything an agent writes arrives as a pull request | Take | Already a rule |
| CI runs only the tests that a change affects | Later | Step 5.2, if the tests are too slow |
| PR Steward works on comments and failed checks | Leave out | Needs a Team or Enterprise plan and is in beta |

### Maintain

| Practice | Choice | What Wongchon does |
|---|---|---|
| A script without a model watches, and starts Claude with read-only access | Take | It costs no tokens while all is well. The agent looks for the cause of an unexpected error, a script opens the issue, and a person decides whether to fix it. See the [rules for problems in production](../../conventions/production-problems.md) |
| One, two or three standard deviations decide what happens | Change | Start from real errors, and from three [other signals](../../conventions/production-problems.md#the-signals) that need no normal value. A small project may have too few users for a stable one |
| Findings become an `intent.md` | Change | They become an issue, and its size decides the documents |
| Claude opens a pull request with a fix, or starts a runbook that was approved in advance | Later | Phase 8. Until then a person orders a [rollback](../../conventions/rollbacks.md) |
| Every fixed incident adds an eval | Change | Always a test. An eval only if the review should have caught it |
| Scan for security problems on a schedule | Take | The [rules for security scans](../../conventions/security-scans.md) name the tool and the frequency |
| A security finding that fits one pull request goes straight to review | Change | In a public repository, the [rules for vulnerabilities](../../conventions/vulnerability-reports.md) come first |
| Write lessons down in version control | Change | In the issue, a test or a rule, without a file of their own |
| Claude Security | Change | We use its plugin for Claude Code, which works on every paid plan and is in beta. The hosted product needs an Enterprise plan. See [security/scans-of-a-whole-codebase.md](../research/security/scans-of-a-whole-codebase.md) |
| Claude Tag | Leave out | Needs a Team or Enterprise plan |

### Rollout

| Practice | Choice | What Wongchon does |
|---|---|---|
| Each accepted file starts the next stage | Change | The agent goes on by itself inside one issue and stops where a person must decide. A person starts each issue. Starting without a person: Phase 8 |
| The levels Crawl, Walk and Run | Change | One way of working, closest to Walk, with Run as the direction |
| Start with the practices that need nothing first, or with the slowest stage | Change | Adopters get all the rules at once. We build them in the order of the roadmap |
| By hand, then in shadow, then automated | Take | For everything that will later run without a person, such as merging low-risk work |
| Teams share the formats and approval points, and choose the rest | Change | All adopters use the same rules. What they may adjust: [ADR-0002](0002-fix-the-rules-and-free-the-way-of-working.md) |
| The team uses Claude Code on real work every week before it starts | Leave out | Our rules do not depend on it |
| Limit what agents can reach before giving them more freedom | Take | |
| Claude can query at least one internal system | Change | GitHub is enough. Others when they are needed |
| When information is spread over many tools, follow one real change and test what Claude can answer | Leave out | Our work is in one place, GitHub |
| Claude drafts a map of the code, and its owner corrects it | Take | `ARCHITECTURE.md`, once there is a structure to describe |
| Start with a small task in very old code | Later | Step 5.4 |
| Advice for one very large repository | Leave out | Not the projects that Wongchon is for |
| A workshop, and a senior leader who supports the change | Leave out | Needs an organisation |

### Measuring

Wongchon measures four things in the trial. Step 6.3 decides exactly how, and what counts as a pass.

- **Speed:** the time from the start of an issue to its merge.
- **Quality:** the share of merged work that is reverted or fixed later.
- **Review:** the share of past problems that the agent's review finds.
- **Risk:** the number of high-risk changes that the agent rated as low.

| Practice | Choice | What Wongchon does |
|---|---|---|
| One number for speed and one for quality | Take | The last two in the list are for the goal of merging low-risk work |
| Early and late signals for every practice | Leave out | Too much work, and too little data in a small project |
| Set a goal as a number at the start | Change | Measure how things are first. The goal: Step 6.3 |
| Count pull requests | Leave out | The number can grow while the work gets no better |
| Measure the value of the code, such as its complexity | Leave out | We measure only a few things |
| Find the slowest stage from one to three months of data | Change | Only if speed does not improve |
| Check after 30 days whether to expand | Change | At the end of the trial. If quality got worse, fix that first, even if speed improved |
| Pause if more work is reverted | Take | |
| Export usage, cost and failures to a monitoring system | Change | Note the tokens for each issue in the trial, as far as they can be read |

Adopters do not have to measure anything, unless they want low-risk work to merge by itself.

### Consequences

- Good, because small work needs no document besides its issue.
- Good, because no old spec is left on `main` for an agent to follow by mistake.
- Good, because a person decides at the points that matter: the spec, high-risk plans, every merge and every release.
- Bad, because no single document describes a whole feature. The reader needs the tests, the code or an old version in Git.
- Bad, because something left out on purpose can be lost if there is no code to comment on. If agents miss this often in the trial, we add a short file for each feature.
- Bad, because the agent waits for a person more often than the rules ask for now.
- Bad, because the sizes, the deletion of specs and most limits are our own judgement. No study that we found tests them, so the trial project will test them.

### Rules that change

Some choices differed from the rules that this repository had on 2026-12-27. [Issue #117](https://github.com/vasapolrittideah/wongchon/issues/117) changed these:

- [Work that needs several pull requests](../../conventions/issues.md#parent-issues-and-sub-issues) always got an `intent.md`, and there was no step for a spec.
- [When to ask](../../AGENTS.md#when-to-ask) let the agent go from an issue to a finished pull request without waiting for a yes to the spec, or to the plan of high-risk work.
- [Checkpoint commits](../../conventions/commits.md#checkpoint-commits) were made only when nothing was broken. The failing test for a bug became a second exception, besides `wip:` commits.

These rules stay although an article advises something else, for the reasons in the tables: the limit of three branches, `(blocking)` findings, issues as the only tracker, and no output from CI in a pull request.
