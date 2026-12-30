# AI-native software development lifecycle

What Anthropic's two articles on building software with agents advise for each of the six stages, and on prerequisites, goals, risk levels, evals, roles, measuring and rollout. It also covers their images, the PDF of the first article, where the two disagree, and which advice needs a large organisation, a Team or Enterprise plan or a beta feature.

## What the sources say

Wongchon is founded on two articles from Anthropic:

- **The playbook**, dated 21 August 2026, describes the finished state: what each stage looks like when agents do most of the work.
- **The second article**, dated 17 December 2026, says where and how to start. It sends the reader to the playbook for the details of each stage.

Three marks show advice that a solo developer or a small team may not be able to follow. [What needs more than one person or an individual plan](#what-needs-more-than-one-person-or-an-individual-plan) gives the details.

- **(organisation)**: assumes several people in separate roles.
- **(plan)**: needs a Claude Team or Enterprise plan.
- **(beta)**: uses a feature that is still in beta.

### The cycle

- The playbook has six stages: Plan, Design, Build, Test, Deploy and Maintain. Pull request review belongs to Deploy.
- Each stage ends by committing a file or a change that the next stage reads first. The early stages hand over Markdown files. From Build onward, it is the code and its records. The commits together show who asked for what, what the agent made and who approved it.
- Agents also review. The playbook keeps human review of the code for regulated and critical parts, but people stay responsible for every decision that takes judgement.
- Both articles advise running each step by hand first. The playbook's end state is a loop in which each accepted file starts the next stage. The second article automates the steps that work reliably.

This is how the playbook hands over from one stage to the next. The last column names separate roles **(organisation)**:

| Stage | Starts from | Result | Who decides |
|---|---|---|---|
| Plan | An idea, a ticket or an alert | `intent.md` | The product owner accepts or closes it |
| Design | The accepted intent | `spec.md`, with concerns marked | The product owner decides whether to build it, and asks a technical lead when the risk is higher |
| Build | The spec | `plan.md`, then the change and its tests | An engineer accepts the plan. Higher risk goes to a tech lead or an architect |
| Test | The change | Output of the tests and the build | The code owner, who reads the evidence in the pull request |
| Deploy | The pull request | Review findings, the merge and the release | The code owner approves, and a release manager authorises production |
| Maintain | An alert, a ticket, a message in a channel or a schedule | A new `intent.md`, a small pull request or a runbook approved in advance | The service owner or the engineer on call fixes it now, plans it or dismisses it. Findings about the product go to the product owner |

The second article describes three levels for each stage. In Crawl, people prompt. In Walk, people approve. In Run, people set limits or policies.

| Stage | Crawl | Walk | Run |
|---|---|---|---|
| Plan | The product owner drafts a requirements document with Claude | Claude drafts `intent.md` with a shared skill, and the product owner accepts or closes it | The organisation defines the format in a plugin. Claude drafts the intent automatically from the context and requirements that the product owner brings, and it is merged into the feature branch **(organisation)** |
| Design | An engineer and Claude write a design document. Security and privacy are assessed separately | The accepted intent starts one `spec.md`, written under the policies of the security, compliance and privacy teams **(organisation)** | Anthropic's own team plans more in pull requests and prototypes and less in design documents. A team may approve its own security review if Claude rates the launch as low risk |
| Build | An engineer agrees the approach, files and tests first, then reviews each edit and command | Claude builds from `spec.md` in auto mode, with shared skills, hooks and `CLAUDE.md` | Engineers run several sessions, each in its own environment, within set limits and with a clear definition of done |
| Test | Some checks run before a pull request, but not every time | `CLAUDE.md` tells Claude to run the build, tests and lint, fix problems and show the results. An engineer helps when it is stuck | Claude also runs `/code-review` and `/verify` before the pull request opens. Evals test changes to Claude's setup |
| Deploy | The same tests run on every pull request, and a colleague reviews by hand and with Claude **(organisation)** | Claude reviews every pull request with `REVIEW.md` and helps with failed checks. A code owner approves each one. A hook blocks deploy commands until a release manager approves **(organisation)** | CI runs only the tests that a change affects. PR Steward works on comments and failed checks. Claude Approvals decides who must approve, and when Claude can **(plan)** **(beta)** |
| Maintain | People respond to alerts. Security scans run before a release or an audit | A script starts Claude, with read-only access, when a metric leaves its normal range. Claude writes an intent, and a person decides. Claude Security scans regularly **(plan)** **(beta)** | For serious problems, Claude can open a pull request or start a runbook approved in advance. Claude Tag responds first in Slack, and people authorise its actions **(plan)**. Each fixed incident gets an eval |

### Plan

From the playbook:

- `intent.md` records what is wanted, why, and under which constraints. A template can have the problem, proposed outcome, affected users and systems, constraints and open questions.
- The person with the idea talks it through with Claude, which asks about scope, users, constraints and what success looks like. That person corrects the result.
- The simplest place for it is an `intent/` folder in the product's repository. A repository of its own pays off only when an intent covers several.
- It counts as accepted when it is merged. The playbook does not agree with itself on the order: one passage has the product owner correct an intent that an agent wrote before it is committed, while the steps commit it first.
- Not every change needs one. In Maintain, a security finding that fits one pull request and small work that Claude Tag picks up go straight to review. In Build, plan mode starts from an intent or a spec "if one exists". The playbook gives no rule for which other changes can go without.
- When work is also tracked in another tool, choose one source of truth for each kind of file. Linking both records is an acceptable start, even though there are then two sources of truth. The second article gives the same advice.

### Design

From the playbook:

- One session turns the accepted intent into `spec.md`, which holds both the requirements and the design. Skills hold the policies for brand, security, compliance and user experience.
- The prompt asks Claude to mark its concerns, above all where policies contradict each other. The product owner settles each one with the owner of that policy before engineers see the spec **(organisation)**.
- Run this by hand first, then as a slash command, then as a job that starts when the intent is merged and opens the spec as a pull request.
- For screens, mock up the design in Claude Design and export it to Claude Code.

The second article adds that a spec that covers several teams needs one owner. Each team writes a smaller spec that links to it, and the parts are compared before the build starts **(organisation)**.

### Build

From the playbook:

- **Plan mode is the default start.** The plan names the files that change, the order of work and the tests that prove it. Ask what could break, what is riskiest and which options were left out. The plan is ready when an engineer who never saw the conversation could follow it. Commit it as `plan.md`, and update it in the same commit when the work departs from it.
- **Auto mode** comes later, for routine work: a tight spec, little that can go wrong, and code that tests already cover.
- **`CLAUDE.md`** holds what a new colleague needs on the first day, in less than a page. When Claude makes the same mistake twice, the correction goes in.
- **Skills** are for knowledge that must be applied the same way every time. Start with one policy that has an owner, and test that the skill starts when it should. A skill only advises, so a rule without exceptions also needs a hook or a check on the pull request.
- **Hooks** during Build block protected files, format and lint, and keep credentials out. Keep them fast by checking only the changed file, and leave the full tests to the commit or the pull request. Hooks that ask a person belong in Deploy, because they would stop sessions that run in parallel.
- **Parallel sessions** each get a worktree of their own. Split work by files, and run tasks that share files one after another. Start with two or three sessions, and add more only while review keeps up.
- **Subagents** are for jobs that come back, such as simplifying code, checking the result or doing research.

### Test

From the playbook:

- Always give Claude a way to check its own work. The tests and the build should each run with one command that fails when something is wrong.
- State a goal that can be measured, such as which tests must pass.
- For a bug, first write a test that fails and commit it. Then fix the code without changing the test. Protect the tests with a hook, or reject changes to them in review.
- For screens, compare a screenshot with the design. Two or three rounds are normal.
- Work is done only when the checks have run and their output is shown.
- A separate subagent with a fresh context can do the last check, so that the assumptions of the author do not colour it.

The second article adds that tests that take more than about two minutes need a faster subset.

### Deploy

From the playbook:

- Claude reviews every pull request. The managed Code Review service is the fastest start **(plan)**. A GitHub action gives more control.
- A tech lead writes `REVIEW.md`: what each pass looks for, what counts as important and what to skip. The example allows at most five small remarks.
- Findings do not approve or block by themselves. A code owner still approves, and the agent that wrote the code cannot **(organisation)**. A team may choose to block on the number of serious findings.
- A mistake that review finds twice goes into `CLAUDE.md`. The tech lead adjusts the setup once a month.
- List the approvals that must stay, and write each one as a hook that allows, asks or blocks. A hook that blocks says why, and how to get approval. Hooks that nobody may switch off go in managed settings **(organisation)**.
- In CI, start with jobs that only read, such as explaining a failed build. Then add jobs that write. Everything an agent writes arrives as a pull request, and it has no way to push to `main`.
- Agent jobs run in a sandbox with short-lived access and, by default, no production credentials.
- An agent deploys freely in development. In production, it prepares the release and a release manager authorises it **(organisation)**. Rolling back is a single command that is practised often.

### Maintain

From the playbook:

- A script without a model watches one metric that has a stable baseline. At one standard deviation it only logs. At two, Claude looks for the cause with read-only access. At three, Claude may open a pull request or start a runbook that was approved in advance.
- Claude writes what it finds as an `intent.md`. Each incident that is fixed adds an eval.
- Scan for security problems on a schedule, weekly for code that changes often. The scans add to the existing checks and do not replace them. The hosted service for this is Claude Security **(plan)** **(beta)**.
- Claude Tag joins the channel for an incident, checks that the metric has recovered and writes down the lessons in version control **(plan)**.

### Prerequisites

- **The playbook** lists them for each practice. Capturing the intent, `CLAUDE.md`, skills, a way for Claude to check its work, and hooks for approval need nothing first. Requirements and design need the intent, and the policies for brand, security, compliance and user experience written as skills. Plan mode uses the intent or the spec if there is one, and `CLAUDE.md` helps. Parallel sessions and subagents need `CLAUDE.md`, and a way for Claude to check its work helps. Evals need `CLAUDE.md` and that way to check. Review needs `CLAUDE.md`, defined subagents and, if it enforces policies, skills. CI/CD needs review and hooks. The automatic loop in Maintain needs the intent, review, hooks and a way to roll back. Scheduled security scans need review, hooks for approval and the format of the intent.
- **The second article** wants six things to be true for at least one team:
  1. The team uses Claude Code on real work every week.
  2. Agents can read and check the code and the tickets, with a short shared `CLAUDE.md`. Sessions are recorded, so that they can become evals.
  3. Usage, cost and failures are exported to a monitoring system.
  4. Limits on what agents can reach are in place before they get more freedom.
  5. The tests and the build run with one command, checks that are repeated by hand are a skill, and Claude can query at least one internal system.
  6. One person or team owns the change, and a senior leader supports it **(organisation)**.

### Goals and measuring

- **The playbook** gives an early and a late signal for each practice, most of them from Git, pull requests and CI. Examples are the time from the first conversation to a committed intent, changes to the spec after the plan was committed, how often CI passes the first time, and problems found before and after the merge. It sets no overall goal.
- **The second article** wants one number for speed and one for quality. Its example is to go from 20 to 15 days between ticket and deploy in 30 days, without a rise in the share of merged pull requests that are reverted.
- The goal of the Claude Code team was that at most one person, including the author, is involved in most pull requests, without more reverts or incidents. The second article reports that merged pull requests more than doubled from June to September, and that the share reverted fell by more than 40%.
- It calls the number of pull requests easy to get but imperfect. Some organisations now try to measure the value of the code instead, such as its quality, complexity and effort.

### Risk levels

The playbook has no levels of its own. It sends whatever the organisation calls higher risk to a more senior person. The second article asks a senior engineer and the person responsible for controls to sort recent changes into three lists, with reasons **(organisation)**. They use regulations, how far a change reaches, and past incidents and reverts. Only an image and its description say what belongs in each list:

| Level | Examples | What people review |
|---|---|---|
| Exploration | Prototypes and scripts that will be thrown away | The output |
| Routine | Small changes with good tests | Test results and findings |
| Critical | Payments and authentication | Every step, from the spec to the release |

- The stated goal is that more changes need fewer human approvals, because the queue stays otherwise. Stronger safeguards come first.
- A person can still approve every change. The level then says how closely to look.
- The same migration can be low risk in one codebase and high risk in another.

### Evals

An eval is a test case that says what a correct result is.

| | The playbook | The second article |
|---|---|---|
| Purpose | Shows whether a change to the setup of the agent makes its work worse | Shows whether a new agent, such as a reviewer, can be trusted. In Run, it also tests changes to the setup |
| Size | 20 to 50 real tasks | A small sample, without a number |
| Content | A prompt and the checks that its result must pass | Incidents, reverts and later fixes, bugs that review missed, useful review comments, and corrections that people gave in saved sessions |
| When it runs | On a schedule and whenever `CLAUDE.md`, a skill or a hook changes. Some teams run it only at set times | Before an agent is trusted, and again when a rule, a skill or the model changes |
| Result | A lower score is reviewed before the merge | The agent moves on, or not |

Both add cases for incidents. The playbook also adds new cases when old ones no longer show a difference, because models improve. Evals in CI need an API key with a budget. The second article names `/eval-builder`, which makes evals from a team's own pull requests **(beta)**.

### Roles

- **The playbook** uses a product owner, owners of policies, engineers, a tech lead or architect, a platform engineer, a code owner, a release manager, a security lead and a service owner or engineer on call **(organisation)**.
- **The second article** says that most organisations need an executive sponsor, a product owner, a tech lead who writes the review policy, a security lead, and a platform engineer with a release or change manager **(organisation)**.
- Neither says how one person could hold several of these roles.

### Finding the slowest stage

Only the second article covers this:

1. Collect one to three months of data on how long each stage takes, from the tracker, the pull requests, CI and the deploy logs.
2. Pick the stage with the longest wait, if someone is willing to own it and has time for it each week.
3. Find its level, Crawl, Walk or Run, and the level to reach.

In its example, a change takes 20 days and waits for 15 of them, 7 in review. When one stage is fixed, another becomes the slowest, so the search starts again.

### Trying it out and expanding

Only the second article covers this in detail:

1. **By hand.** Apply the change to one real piece of work, up to production. Write a policy as a skill before enforcing it, and use a hook for each rule without exceptions.
2. **In shadow.** The agent judges live changes without acting on them. Its answers are compared with an eval set and with what the team decided. This can go on after the first change ships.
3. **Automated.** Claude reviews before a person approves.

An image gives an example of when to move on: from the first step when the agent catches past bugs, and from the second when it misses nothing serious that the reviewers catch. If reverts rise, pause. Another image shows what to do after 30 days, using the goal of 15 days from the example:

| | Reverts did not rise | Reverts rose |
|---|---|---|
| **Goal for speed met** | Expand to more teams | Add tests for the bugs that were missed |
| **Goal for speed not met** | Look for the slowest stage again | Go back to shadow |

- A workshop is one way to start, with a group of four to six people, one core feature and at least 10 cases with expected results **(organisation)**.
- When it works, all teams use the same intent format, review policy and approval points, and choose the rest themselves **(organisation)**.

### Answers to frequent questions

From the end of the second article:

- **Must all work move to Markdown files in Git?** No. Keep the current tools, choose one source of truth for each kind of file and link the copies.
- **Will people stop reading code?** For some code, probably. Each team decides.
- **What makes a codebase easy for agents?** Context and checks that always give the same answer. Claude drafts a map of the code, and its owner corrects it.
- **Where to start in very old code?** With a small task, such as test coverage or one migration, and not in the most fragile system.
- **What about one very large repository?** Start with one part of it. Give each area its own test and lint commands, and stop Claude from reading generated code.
- **What if information is spread over many tools?** Follow one real change, let Claude query each place, and test it with questions that senior engineers can answer.

### What the images show

We looked at all 12 images. The playbook has four, without a description for screen readers. The second article has eight, two of them animated, all with one.

| Image | What it shows that the text does not say |
|---|---|
| Playbook 1: the stages before and after agents | Build shrinks and the rest of the time is saved. It puts review under Test, while the text puts pull request review in Deploy |
| Playbook 2: a line and a loop | A caption that people stand above the loop to start, direct and govern it, and that a cycle takes hours instead of weeks |
| Playbook 3: the order of adoption | The order of 12 practices in one picture. The text gives it only one practice at a time. See below |
| Playbook 4: a chat about an incident | An example in which Claude asks before it rolls back and a person answers after a minute |
| Second article 1: work waiting in a pipe | What each queue waits for: a reviewer, a committee or a time slot |
| Second article 2: the three steps | After a change ships, the loop goes back to finding the slowest stage, not to setting goals |
| Second article 3: Claude Ship | Two rounds of findings and fixes. It ends when the pull request is ready to merge, not merged, and warns that it can miss problems |
| Second article 4: risk levels | The definitions of the levels, which are also in its description but not in the text |
| Second article 5: which stage to fix first | The level of each stage in the example. Review moves up by one level only |
| Second article 6: who does what | Nothing beyond its description. A person approves every pull request and release, which fits Walk and not Run |
| Second article 7: testing an agent | That its conditions are examples for code review, and that each team sets its own before it starts |
| Second article 8: the check after 30 days | Nothing beyond its description |

Playbook 3 starts with five practices in any order: capturing the intent, `CLAUDE.md`, a way for Claude to check its work, hooks, and plan mode. Then come skills, subagents and evals. Next are requirements and design, and pull request review. CI/CD follows, and closing the loop is last. Its arrows do not match the playbook's own text everywhere:

- It draws an arrow from `CLAUDE.md` to skills, but the text says that skills do not depend on it.
- It draws an arrow from evals to review, but the text does not list evals among the prerequisites of review.
- It leaves out the need of review for `CLAUDE.md` and subagents.
- It does not include scheduled security scans, auto mode, the hooks of Build or Claude Tag.

### The PDF of the playbook

The page says that the PDF has the same stages, practices and examples. The stages are the same, but the rest is not quite. The file was made on 23 September 2026, and the page seems to be the newer text, although it shows no date of change.

- **Missing from the PDF:** the whole practice of scheduled security scans, a warning about the limits of the sample hook that guards production, and every link to Anthropic's other articles, such as the guide on securing coding agents. The PDF links only to documentation.
- **The sample hook is weaker in the PDF.** It lets a deploy through in two cases that the version on the page blocks. See [what we observed](#what-we-observed).
- **A setting is explained wrongly in the PDF.** It says that `allowManagedHooksOnly` leaves the approval hooks of the example running. The page says that the setting blocks them, because they are in the settings of the project, and that they must move to the managed file.
- **The order of adoption differs.** The PDF has an arrow from `CLAUDE.md` to review and none from evals to review, which fits the text better. It also explains that dotted arrows mean "helps, not required".
- **Only in the PDF:** labels for the status of products, such as Claude Tag in public beta, and boxes that repeat the text.

The roles, the numbers and the other examples are the same.

### Where the two articles disagree

**They really disagree on two points:**

- **Human approval.** The playbook says that approval of a pull request comes from a human, through a code owner. The second article makes fewer human approvals the goal. In Run, Claude Approvals decides when Claude can approve. They agree again in Walk, where a code owner approves every pull request, and for teams that keep a person on every change.
- **Design documents.** In the playbook, every stage commits a file, and nothing is built without an accepted plan. In Run, the second article describes how Anthropic's own team plans more in pull requests and prototypes and less in design documents. Its Walk level keeps `spec.md`.

**They stress different things on four:**

- **Where to start.** The playbook starts with any practice that needs nothing first and follows the dependencies. The second article starts at the stage with the longest wait, but its prerequisites already include some of the same practices.
- **How to introduce an agent.** The second article tests an agent in shadow first. The playbook does not mention this, but its review findings do not block anything by themselves either.
- **Evals.** The playbook checks changes to the setup with 20 to 50 tasks. The second article starts with a small set of past bugs to test a reviewer.
- **Where an accepted intent goes.** In the playbook, it is merged into a shared place. In Run, the second article merges it into the feature branch.

**They only seem to disagree on two:**

- **Approval of the plan.** The second article has an engineer agree the approach with Claude in Crawl, but its text does not mention this for Walk or Run. Its image of who does what still has a person approve the plan.
- **Production releases.** Both have a release manager approve them. The second article does not say what happens to this in Run.

### What needs more than one person or an individual plan

**Several people.** The playbook says that it considers the needs of large enterprises. The second article draws on teams with different experience and budgets, but still names five kinds of owner. Neither marks which advice needs an organisation, so the **(organisation)** marks are our own judgement. A code owner's approval also needs a second person, because GitHub does not let people approve their own pull requests.

**A plan or a beta feature.** The articles give the status of some products only. We checked the rest in Anthropic's documentation:

| Feature | Plan | Status |
|---|---|---|
| Code Review, the managed service | Team or Enterprise | Generally available. The PDF still calls it a research preview |
| PR Steward and Claude Approvals | Team or Enterprise | Public beta |
| Claude Security, the hosted service | Enterprise | Beta |
| Claude Tag | Team or Enterprise | The PDF says public beta. The documentation has no such label |
| Managed settings from Anthropic's admin console | Team or Enterprise | No beta label |
| `/eval-builder` | Any Claude subscription, but not an API key | Public beta |
| Auto mode | All plans | No beta label |
| Claude Design | All plans, including Free | No beta label. The PDF calls it a beta |
| `/code-review` in a session | Any plan | No beta label |

- Code Review, PR Steward and Claude Approvals together are Claude Ship. It needs GitHub, is paid by use on top of the plan, and is not available with some privacy settings.
- Claude Approvals can let a pull request merge without a human review. Its example policies need two people with write access.
- The playbook lists more conditions for Claude Security than the support page does now, such as a premium seat and a repository on github.com.
- For teams without the managed products, the second article suggests `/security-review` and an open source GitHub Action for security reviews.

## What we observed

We ran both versions of the sample hook that guards production, `production-gate.sh`, on a Mac on 2026-12-27. The hook gets the command that Claude wants to run. It should stop a production deploy that has no authorisation.

| Command in the test | Version in the PDF | Version on the page |
|---|---|---|
| `deploy production` | Blocked | Blocked |
| `Deploy Production`, with capitals | Let through | Blocked |
| `deploy production`, without `jq` installed | Let through | Blocked |

We started the scripts by hand, not from Claude Code. The page itself warns that its version sees only Bash commands, and that a hook in the settings of a project does not run if Claude starts in a subfolder.

## Limits of the evidence

- This is a vendor's advice, not a measured comparison. Both articles recommend products that Anthropic sells, and the second says that new products were one reason for writing it.
- The results of the Claude Code team compare one team before and after, without a control group or absolute numbers in the article.
- Neither article gives a source for its starting values, such as two or three sessions, 20 to 50 tasks, weekly scans, or two minutes for the tests.
- Some examples are illustrations, not data: the change that takes 20 days, the chat about an incident, and the sample files of the playbook, such as an `intent.md` for a page that shows the status of a claim.
- We did not read every article that the two link to, or check the results that they report from other companies.
- The page and the PDF were compared by script, and each difference was then checked by eye. Differences in indentation or text style inside the examples may have been missed.
- Plans and the status of beta features change often. The table shows what the documentation said on 2026-12-27.

What Wongchon takes from the articles is in [ADR-0001](../../decisions/0001-adapt-the-two-ai-native-sdlc-articles.md).

## Sources

Both articles were read on 2026-12-24, 2026-12-25 and 2026-12-27 by research subagents. On 2026-12-27, a subagent also looked at the images, another compared the PDF, and the author agent checked the main statements against both articles.

- [The AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook) and [its PDF](https://assets.claude.com/5f640b0ae71b855ddd9989d43952da707f62866f.pdf)
- [The path to an AI-native SDLC: where and how to start](https://claude.com/resources/articles/the-path-to-an-ai-native-sdlc-where-and-how-to-start)

For plans and beta features, read in part on 2026-12-27:

- Claude Code documentation: [Claude Ship](https://code.claude.com/docs/en/claude-ship), [Code Review](https://code.claude.com/docs/en/code-review), [`/code-review`](https://code.claude.com/docs/en/code-review-local), [PR Steward](https://code.claude.com/docs/en/pr-steward), [Claude Approvals](https://code.claude.com/docs/en/approvals) and [its setup](https://code.claude.com/docs/en/approvals-setup), [`/eval-builder`](https://code.claude.com/docs/en/eval-builder), [permission modes](https://code.claude.com/docs/en/permission-modes) and [settings from the admin console](https://code.claude.com/docs/en/server-managed-settings)
- Other pages from Anthropic: [Claude Tag](https://claude.com/docs/claude-tag/overview), [Claude Security](https://support.claude.com/en/articles/14661296-use-claude-security) and [Claude Design](https://support.claude.com/en/articles/14604416-get-started-with-claude-design)

## Used by

- [ADR-0001](../../decisions/0001-adapt-the-two-ai-native-sdlc-articles.md), on what Wongchon takes from both articles
- The purpose and structure in [README.md](../../../README.md)
- The rules for large work in [conventions/issues.md](../../../conventions/issues.md)
- The handoffs between stages in [conventions/handoffs.md](../../../conventions/handoffs.md)
- The rows for steps 2.1 and 3.1, and the note for Step 5.4 on very old code, in [ROADMAP.md](../../../ROADMAP.md)
- The definition of the six stages in [GLOSSARY.md](../../../GLOSSARY.md)
