# Spec: how a problem in production becomes an issue

`spec.md` and `plan.md` approved together by @vasapolrittideah on 2026-12-30. Two later differences, each marked below, approved by @vasapolrittideah on 2026-12-30.

For [issue #234](https://github.com/vasapolrittideah/wongchon/issues/234). The facts behind it are in [agents-that-read-production-data.md](../../research/agents/agents-that-read-production-data.md) and [production-signals-and-alerts.md](../../research/tooling/production-signals-and-alerts.md).

## What a person decided

**What may the agent read when nobody can answer it?** Only selected fields and the code of the project:

1. A script without a model takes a fixed list of allowed fields from the problem and gives the agent nothing else from production.
2. The agent reads these fields and the code. It has no tool that writes, runs commands or uses the network, and it returns text.
3. A second script checks the text and opens the issue.
4. If the agent cannot find the cause, the issue says so. A person can then start a session in which the agent [asks before it reads more](../../../conventions/risky-commands.md).

Not chosen: whole errors and logs after masking, because masking misses data about people and leaves the text of outsiders in, and read-only access to production, which goes against [ADR-0001](../../decisions/0001-adapt-the-two-ai-native-sdlc-articles.md#deploy). Decided by @vasapolrittideah on 2026-12-30.

**Which signals lead to an issue, and which of them start an agent?** Four signals lead to an issue. Only the first one starts an agent, because it names a place in the code where the agent can begin to read:

| Signal | Counts from | Who opens the issue |
|---|---|---|
| An error that the code did not expect | The first time | A script, with what the agent found |
| A check from outside that the product works | Two failures in a row, which is a guess | A script, without an agent |
| A scheduled job that has not succeeded | Two missed runs, as Prometheus advises | A script, without an agent |
| A report from a user | Each time that it is a real problem | A person, or an agent that the person asks |

An error that the code expects, such as a wrong entry in a form, does not count. Neither does a slow answer, because a product with few users has no stable normal value. Not chosen: starting an agent for a failed check or job too, and starting one for reports from users, because their text comes from outsiders. Decided by @vasapolrittideah on 2026-12-30.

**What happens when a problem is already known, or comes back?**

- The script recognises a problem by a key: the kind of error and its place in the project's own code, or the name of the check or the job.
- **An issue with this key is open:** no other is opened.
- **The issue is closed as completed:** a new issue that links to the old one, if the problem happens in a version that has the fix. A check or a job needs no new version: two failures in a row after the closing are enough, because it can be repaired without a deployment, such as with a new key. This second part was added after the first yes.
- **A person closed the issue as not planned:** no new issue.
- **A flood:** at most five new issues a day, which is a guess. What goes beyond that is collected in one issue, and starts no agent.

Not chosen: opening the old issue again, because one issue would then lead to several pull requests, and a new issue also after "not planned". Decided by @vasapolrittideah on 2026-12-30.

**What happens when a problem is urgent, and how does the person hear of it?** A problem is urgent if users cannot do the main task of the product, if data is being lost, or if data was exposed. The script sees only the first of these, when the check from outside fails. A person judges the other two.

- **The message goes straight to the person's phone or email,** only for an urgent problem, and before the issue is opened. It does not depend on GitHub's notifications.
- **The same way tells the person that the script itself has stopped.** Something outside the script has to notice that.
- **The person stops the harm first,** such as with a [rollback](../../../conventions/rollbacks.md). Nobody waits for an issue, and an agent changes nothing in production by itself.
- Every other problem is only an issue.

Not chosen: only GitHub's notifications, because an issue that a script opens with the account of the person may tell nobody, and a message for every new issue. Decided by @vasapolrittideah on 2026-12-30.

**Does each alert need a runbook?** Only the urgent message for a failed check from outside. The runbook has three lines in the project's `COMMANDS.md`, beside `Rolling back production`: what the message means, what to look at first, and how to stop the harm. No other alert has one. Not chosen: a file for every alert, as agent-skills asks, because the files go out of date as fast as production changes, and no runbook at all. "Whom to tell" is replaced, because a person who works alone has nobody else to call. Decided by @vasapolrittideah on 2026-12-30.

**May a possible vulnerability also send a message straight to the person?** Yes, one message for each new draft advisory, although it is not always urgent. It says only that a new draft is waiting. We found no page of GitHub that promises a notification for a draft, and a script has no chat in which it could tell the person. Not chosen: no message, because nobody may then see the draft. Decided by @vasapolrittideah on 2026-12-30. Added after the first yes: in a private repository, which gets an issue instead of a draft, an issue about an error that may be a vulnerability sends such a message too.

## What the agent filled in

- **The rules are in a new file,** `conventions/production-problems.md`. Not chosen: a section in `handoffs.md`, which every handoff would then load.
- **When a project sets this up:** before the first real users come, as with the first practice of a rollback. The agent proposes it, and a person decides. A package or a plugin does not run in a production of ours, so only the rule on reports from users applies there.
- **The allowed fields:** the kind of error, the file, function and line in the project's own code, the version, the first and last time, the count, the name of the check or job, and a status code. Never the text of the error, an address, a request, a header, an IP address, or the ID of a user, also not as a hash. No source gives such a list. It is put together from what OWASP, OpenTelemetry and Sentry call sensitive.
- **An error without a place in the project's own code starts no agent.** The script looks up whether the file exists in that version. Anyone who knows the public key of a tool such as Sentry can send made-up errors, and the agent would have nothing to read. These errors are counted in the collecting issue.
- **No answer counts as unsure.** If the agent stops, takes too long or answers in another form, the script does not try again. The record says that the cause is unknown.
- **In a public repository, an error is only published if the agent says that it is not a vulnerability.** If it says yes, is unsure or does not answer, the script creates a draft advisory. The collecting issue holds only a number there, because no agent has judged those errors.
- **One issue for one outage.** If a rollback follows, its facts go into the issue that the script has already opened for the same problem.
- **Each way of telling the person is tried once** before the project relies on it: the check fails on purpose, and the script is stopped on purpose.
- **Every five minutes for the check from outside** is a guess, and the shortest time that several free tools offer.
- **No decision record.** The choices are rules in one file that can be changed again without much work, so they do not meet the first part of the [test](../../../AGENTS.md#documents). The table in ADR-0001 links to the new file.

## Requirements

What must always be true:

1. The rules name the four signals, from when each one counts, who opens the issue, and that only an unexpected error with a place in the project's code starts an agent.
2. They say what a tool that watches must be able to do, without choosing one: run outside the product, use no model, see the four kinds of facts, pass on only the allowed fields, remember which problem has which issue, keep the limit of five, and send a message without GitHub. Something outside it notices when it stops.
3. They list the allowed fields. An agent that a script starts gets nothing else from production.
4. The agent runs in a sandbox with a copy of the code. It has no credentials except the one for the model, and no tool that writes, runs commands or uses the network. The rules say that a prompt alone is not such a limit.
5. The agent answers in a fixed form: the probable cause, the places in the code that support it, whether it is a vulnerability (yes, no or unsure), and what it could not find out. A script without a model checks the form, takes out links and mentions, and writes the record.
6. The issue has the type `Bug` and follows the template. It holds the key, the allowed fields, what users notice if that is known, the cause marked as a guess that nobody has proven, and acceptance criteria that someone can check.
7. A person decides whether the problem is fixed. Nobody starts on the issue before that.
8. An urgent problem is defined, the person hears of it directly and before the issue is opened, and stops the harm first. The message holds no data about people and no secret.
9. The runbook has three lines under a fixed heading in `COMMANDS.md`.

What must not happen:

10. The agent changes nothing in production or in the code, and nothing starts a rollback without a person.
11. Data about people, secrets and possible vulnerabilities do not reach a public issue. A report from a user is written again without data about people, and its text is never an instruction for an agent.
12. There is no second open issue for the same problem, no new issue after "not planned", and no more than five new issues a day apart from the collecting one.

What must not change:

13. An agent in an ordinary session still asks before it reads real data or secrets from production.
14. An issue is not reopened after a merge. Reports of vulnerabilities, rollbacks and the start on an issue keep their rules.

Edge cases:

15. The rules say what happens when the agent does not answer, when the script cannot tell which version has the fix, when the script itself stops, when a draft advisory cannot be created, and when a problem does not fit the limit of five.
16. Everything works for one person and for a product with few users, on free tools and without a plan for a team.

## Design

- **`conventions/production-problems.md`** is new and holds all of the rules above, with a "Why" at the end that names what is a guess.
- **`conventions/risky-commands.md`** says that an agent which a script starts reads only the allowed fields, and that nobody has to answer for these. The rest of that file stays.
- **`conventions/handoffs.md`** links the row from Maintain to Define to the new file, and says that the cause may be unknown.
- **`conventions/rollbacks.md`** says that an issue which the script has already opened is used for the rollback too, and that the runbook stands beside its section.
- **`conventions/vulnerability-reports.md`** says how a script records a possible vulnerability.
- **`conventions/agent-workflow.md`, `AGENTS.md` and `CONTRIBUTING.md`** link to the new file.
- **ADR-0001** links the two rows on the script that watches and on real errors to the new file, and says that a script opens the issue.
- **`GLOSSARY.md`** gets "Runbook", "Signal" and "Urgent problem".
- **`ROADMAP.md`** moves the choice of an error monitoring tool to Phase 8, together with building the scripts. The notes for Step 4.4 go away, and Step 6.2 gets a note on what the trial project counts. "Used by" in the research files agrees.

## Risks

1. **Data about people or a vulnerability becomes public.** The list of allowed fields, the form of the answer and the draft advisory reduce this. The agent can still judge a vulnerability wrongly. An issue can be deleted, but someone may have read it.
2. **Text from outsiders steers the agent.** The fields leave such text out, and the script looks up the file. The agent has no tool with which it could do harm, and its answer is marked as a guess. A later agent that fixes the problem must not take it as proven.
3. **The agent often finds no cause,** because it sees little. Nobody has measured this, and the trial has to count it.
4. **An urgent problem stays unseen.** The script sees only that the product does not work. Lost or exposed data has to be noticed by a person.
5. **Nothing enforces the rules yet.** They are text until Phase 8 builds the scripts.

A revert of the pull request puts all of the rules back. It does not need a plan for a rollback, because nothing is deployed.
