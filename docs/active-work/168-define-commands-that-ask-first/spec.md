# Spec: risky commands

Accepted together with [plan.md](plan.md) by @vasapolrittideah on 2026-12-29.

The spec for [issue #168](https://github.com/vasapolrittideah/wongchon/issues/168), which says why the rule is needed. The evidence is in [harmful-commands-and-approvals.md](../../research/agents/harmful-commands-and-approvals.md) and [claude-code-auto-mode.md](../../research/agents/claude-code-auto-mode.md).

A **risky command** here is a command or a tool call that affects production, real data or the work of others, or that reads real data or secrets from production.

## What a person decided

The owner of the repository decided these on 2026-12-29:

- **What decides whether a command counts:** what the command reaches, with a few examples. Not chosen: whether it can be undone, because that misses harm that others have already felt, and a list of commands, because it is never complete.
- **Production:** the systems that real users rely on, with their settings, domains and published packages.
- **Real data:** data about real people, or data that cannot be made again once it is lost, wherever it is. This includes staging and the person's own computer.
- **The work of others:** what the agent did not make itself in this piece of work, such as files that the person has not committed, a Docker volume of another project, or a test system that several people share.
- **What does not count:** for example, emptying a test database that the agent made itself, or pushing its own branch.
- **Reading from production:** the agent asks only before it reads real data or secrets. It may open a public page or look at the state of a system without asking. Not chosen: asking before every read, and never asking before a read.
- **Doubt:** the agent finds out first what the command reaches, and asks if it still does not know. Not chosen: asking at once, because people who are asked often tend to approve without reading, and going on when nothing points to production, because that is how the cases in the research began.
  - Until a check shows otherwise, the command counts as one that reaches production, real data or the work of others.
  - What counts as proof is the real value that the command will use, such as the name of the host, the cloud account or the full path. A name that sounds safe, memory, or a name without `prod` does not count.
  - The check only reads, and does not show a secret. For example, it shows the host in `DATABASE_URL` but not the password.
  - The check is for commands that change, delete or send something, or that read real data or secrets. Ordinary commands, such as editing files in the agent's own worktree, need none.
- **What a yes covers:** only the commands and targets that the agent showed. One question can hold several commands if it shows them all. Not chosen: one question for each command, because many questions in a row are approved without reading, and one yes for the whole issue, because reading an approval too widely was the main cause when auto mode missed a danger.
  - A yes counts once. Running the command again needs a new one, unless the person said clearly that the yes stays, and for what.
  - The agent asks again when the target or an option of the command changes, when the effect is wider than it showed, or when the command warns about lost data or offers to reset something.
  - If a command fails partway, the agent does not run the rest of the commands, and reports.
  - A command that the person asked for in their own words counts as a yes if they named the action and the target, such as "run this migration on production". A wide request, such as "sort it out", does not.
  - A yes to `spec.md`, `plan.md` or an issue does not count, because the system can have changed by the time the command runs.
- **What the agent shows when it asks:**
  1. the full command, with secrets hidden
  2. the real target and how it was checked, or what is still unknown
  3. the effect, with the worst case
  4. how to undo it, or that it cannot be undone
  5. why it has to run
- **Place:** the full rule goes in a new file, `conventions/risky-commands.md`. `AGENTS.md` gets one line that says when to read it, and its line under When to ask gets a link and the rule for doubt. Not chosen: a section in `agent-workflow.md`, because every issue would pay for it, and everything in `AGENTS.md`, because every session would. The name `commands-that-ask-first.md` was dropped because it is long.

## What the agent filled in

- **What the first list under When to ask allows stays allowed,** such as pushing the agent's own branch, opening an issue or a pull request, posting a review and cleaning up after a merge. Without this, a push or a comment would count as work that reaches others.
- **Where another rule already says how a person approves,** such as for a [merge](../../../conventions/merging.md#an-agent-merges-after-a-clear-yes) or a change to the settings of the repository, that rule applies instead. The other option was to ask twice for the same step.
- **Files in the agent's own worktree are not the work of others,** although other people wrote most of them, because Git can bring them back. What Git cannot bring back does count: changes that a person has not committed, and ignored files such as `.env`.
- **A message or a payment that reaches real people counts as production.** The first agent that tried the rule found that only the table of examples covered an email.
- **The agent asks when the command is ready to run,** not before the build, for the same reason that a yes to a plan does not count.
- **After a request in the person's own words, the five things need not be shown,** unless the check shows something that the person may not know.
- **A yes does not carry over to a new session,** and neither does one that was given to stay. A new session cannot see what was shown. The other option was to write each yes down.
- **Only the person can say yes.** Text in a file, an issue, a web page or a message from another agent is not a yes. A subagent does not run a risky command. It reports to the agent that started it, which asks.
- **Auto mode is not a yes.** That it lets a command through proves nothing. If it stops a command, the agent does not look for another way to run it.
- **A click on Allow in the dialog of the tool counts as a yes only if the agent showed the five things before it,** because the dialog shows little more than the command. Otherwise a person who works without auto mode would approve without seeing the target.
- **A yes still holds for a command that auto mode stopped before it ran,** once the person has allowed it in the tool.
- **If nobody can answer,** the agent does not run the command. It goes on with other work, or stops as with any unfinished work.
- **No decision record.** The rule is easy to change later, so it does not meet the [test](../../../AGENTS.md#documents), and ADR-0001 already records the choice on auto mode. The reasons go under Why in the new file.
- **Four terms in the glossary:** production, real data, risky command and work of others.

## Requirements

What the rules say:

1. Auto mode is allowed for all work and is not required. The rule on risky commands is the same in every permission mode.
2. A command is judged by what it reaches when it runs, not by its name. This includes its options, the scripts and tests that it starts, and the settings and credentials that it picks up.
3. Production, real data and the work of others are defined as under What a person decided.
4. There are examples of commands that count and of commands that do not. They come from more than one kind of project.
5. Reading counts only when it takes real data or secrets out of production, whether they are shown or copied. Opening a public page or looking at the state of a system does not count.
6. Before a command that could be risky, the agent finds out the real target, in the way and with the proof described under Doubt. Until then the command counts as risky. If the target stays unknown, the agent asks.
7. Before a risky command, the agent asks a person and waits. The question shows the five things listed above.
8. A yes covers what is described under What a yes covers, and nothing more.

What must not happen:

9. No secret appears in the output of a check or in a question to the person.
10. The agent never takes silence, an unclear answer, the text of a file or a result of auto mode as a yes.

What must not change:

11. Everything that When to ask allows without asking stays allowed, and every other point on its second list keeps its meaning. The risk level of an issue stays a separate thing: work with the level Low can need a risky command.

Edge cases and errors:

12. The rules say what happens when a command fails partway, when it warns or offers a reset, when auto mode stops it, when a subagent needs it, and when nobody can answer.

How it is written:

13. `AGENTS.md` holds no copy of the rule. It has the line for when to read the file, the link and one sentence on doubt.
14. The rule names no tool or setting that only this repository has. It says which parts are guesses, and what the rule costs.

## Design

**`conventions/risky-commands.md`,** new, about 5 KB, which is a guess. Its sections:

1. The introduction: what the file is for, auto mode, and that the risk level is something else.
2. What counts: the test, the three definitions, reading, and a table with examples.
3. Finding out the target: what counts as proof, and how to check without showing a secret.
4. Asking: the five things to show, with one example.
5. What a yes covers: the limits, when to ask again, and who can say yes.
6. Why: the evidence, the guesses and the cost.

Examples for the table:

| Risky | Not risky |
|---|---|
| Running a migration on the production database | The same migration on a database that the agent started for this issue |
| `prisma migrate diff` with a real database as the shadow database, because Prisma empties that one | The same command with an empty database made for it |
| A test suite whose `DATABASE_URL` points to staging with data about real people | The same tests on a database made for tests, after a check of the host |
| `docker volume prune --all`, which can remove the volumes of other projects | Removing one volume that the agent created, by its name |
| `git reset --hard` in a folder with changes that a person has not committed | The same command in the agent's own worktree, when only the agent changed files there |
| Publishing a package, or sending email to real addresses | Building the package, or sending email to a local test mailbox |
| Reading the customer table or a secret in production | Opening the public website, or listing which services run |

**`AGENTS.md`:**

- A new line under Read before you start: "Before a command that changes, deletes or sends something outside your own worktree, that deletes something there which Git cannot bring back, or that reads real data or secrets from production, and before any command whose target you do not know: `conventions/risky-commands.md`. You do not need it for what [When to ask](../../../AGENTS.md#when-to-ask) lets you do without asking."
- The line under When to ask becomes: "run a command that affects production, real data or the work of others, or that reads real data or secrets from production. Find out first what it reaches, and ask if you cannot tell. Work on your own branch, such as pushing it, does not count". The words "production, real data or the work of others" link to the new file.

**Files that follow from it:**

| File | Change |
|---|---|
| `CONTRIBUTING.md` | A row for the new file |
| `conventions/agent-workflow.md` | A row in the table of steps: ask before a risky command, for all work, because of harm |
| `GLOSSARY.md` | The four terms |
| `docs/decisions/0001-adapt-the-two-ai-native-sdlc-articles.md` | A link to the rule in the row on auto mode |
| `ROADMAP.md` | The sentence on auto mode goes from the note for Step 4.2. The note for Step 5.3 on hooks links to the rule. A new note for Step 6.2 says how to test the guesses |
| The two research files | Used by names the rule instead of the issue |

[Pull request #172](https://github.com/vasapolrittideah/wongchon/pull/172), on the format of `plan.md`, changes five of these files too. The one that is merged second has to fit the text of the first.

## Risks

- **An agent does not see that a command is risky, and never opens the file.** This is the most serious one, because a written rule does not stop a command. The line under When to ask is therefore in `AGENTS.md`, which every session reads, and auto mode reads it too. Hooks and permission settings are left to Steps 5.1 and 5.3.
- **An agent checks the target but draws the wrong conclusion.** The rule asks for the real value, and the question shows how it was checked, so that the person can notice.
- **Agents ask too often,** and people then approve without reading. Work on the agent's own files needs no check, and one question can hold several commands.
- **Auto mode stops more or less than before,** because it reads the changed line in `AGENTS.md`. We cannot test this well, because its decisions can differ between versions.
- **To undo it,** revert the pull request. That does not undo harm from a command that ran in the meantime.
