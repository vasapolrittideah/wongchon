# Spec: walk one sample task through the six stages

This is the spec for [issue #154](https://github.com/vasapolrittideah/wongchon/issues/154), which says why the work is done, what a person has decided so far, and which criteria it must meet.

@vasapolrittideah accepted this spec on 2026-12-28.

## Requirements

1. Two new agents each take the same sample task from Define to Maintain on paper, and the bug that follows from Maintain back to Define and to its own merge.
2. They work separately. Neither knows about the other, sees the conversation of the author agent (the agent that works on this issue), or is told which problems the author agent expects.
3. They only read. They change no file, and create or post nothing on GitHub.
4. The author agent compares the two results and checks every reported problem against the text of the rules before it counts.
5. Every problem that counts gets a place outside this folder, because the folder is deleted.
6. No file with rules changes in this pull request.

## The two agents

- Both are subagents that use Claude Opus 5.6, the model of the author agent, and a type of agent without tools for editing files. They can still run shell commands, so the author agent runs `git status` and looks at the newest issues, pull requests and comments afterwards.
- They get the same text: the task, the limits and the form of the report, as below.
- They start from `AGENTS.md` and read the rules that it and `CONTRIBUTING.md` point to, as an agent in a real project would.
- They do not open `ROADMAP.md`, `docs/changes/`, or the issues and pull requests of this repository, because those name problems that are already known or expected.
- They open `docs/decisions/` and `docs/research/` only if a rule cannot be followed without them, and then report that as a problem. The rules should be enough by themselves.

### The task they get

> A small web shop follows every rule in this repository as its own. Its code is in a public repository on GitHub. One person, the maintainer, owns it and works with one agent in Claude Code. The shop has customers, makes releases, and its last version is 1.3.0. A rollback to an older version has worked before.
>
> Customers sign in with an email address and a password. That part has tests for signing in, but none for what happens to a customer's other open sessions when the password changes.
>
> **Part 1.** The maintainer writes in chat: "Customers who forget their password have to email me. Let them set a new password from a link that we send them." There is no issue yet. The work fits in one pull request. Take it from this message until the version that contains it is released.
>
> **Part 2.** Three days after the release, a customer writes to the maintainer: "I asked for a reset link and no email came." The logs show that this happens when a customer signed up with capital letters in the email address. It is not a vulnerability. Take it from this message until the fix is merged.
>
> **Part 3.** Suppose that the work in Part 1 had needed three pull requests. Do not walk through it again. List only the points where the way would differ.

### The report they give

For each step, in order:

| Column | Holds |
|---|---|
| Stage | One of the six stages |
| Who | The person, the author agent, a subagent or GitHub |
| What | What is done, and what comes out of it |
| Approval | Who has to say yes before the next step, and how, or nobody |
| Rule | The file and the heading that say so |
| Sure? | Yes, or what had to be guessed |

Then a list of problems. Each one names its kind, the files and headings, a short quote, and what the agent did about it:

- **Gap:** no rule says what to do, and the agent could not choose freely.
- **Contradiction:** two rules cannot both be followed.
- **Two readings:** one rule allows two meanings that lead to different actions.

The agents are told that a short or empty list is a good answer, so that they do not look for something to say. What a rule leaves to the agent on purpose is not a problem.

## Comparing and checking

The author agent writes the result in `docs/changes/154-walk-sample-task/walkthrough.md`:

1. **The walkthrough:** one table for each part of the task, from both reports. A step where the two differ shows both.
2. **Coverage:** every step in the [table of the agent workflow](../../../conventions/agent-workflow.md#the-steps) and every row of the [handoffs](../../../conventions/handoffs.md#the-handoffs), with where the sample reaches it or why it does not.
3. **The problems:** each one with its kind, the rules it concerns, who found it, and its place.
4. **Not counted:** each reported problem and each difference that turned out to be none, with the reason in one line.

For each difference between the two reports, the author agent reads the rule and chooses one:

| What the rule shows | Result |
|---|---|
| It leaves the choice to the agent on purpose | Not counted |
| It is clear, and one agent missed or misread it | Not counted as a problem, but listed with the rule that was missed |
| It is unclear, missing or contradicted by another rule | A problem |

A problem that only one agent reports is checked in the same way. So is one that neither reports but that the author agent notices while filling in the coverage. The list says so, because the author agent knows the rules too well to be a fair reader.

## Where each problem goes

| Problem | Place |
|---|---|
| `ROADMAP.md` already names it | Listed apart, with a link to the note. Nothing new is written |
| It belongs to the subject of a later step | A new note for that step in `ROADMAP.md` |
| A rule from Phases 1 to 3 has to change or become clearer | An issue. Clearer wording that keeps the meaning goes together in one issue |

The author agent shows the whole list in chat first, with a proposed place for each problem. It opens an issue that would add a rule or change what one means only after a person agrees. The person also decides which of these issues have to be closed before Step 3.4 counts as done.

## Changes that reach `main`

Only `ROADMAP.md` changes:

- the new notes for later steps
- a note for Phase 7 to consider an example for adopters, made from real work in the trial
- in the row of Step 3.4, a link to the last version of `walkthrough.md` by its full commit ID, and the new status
- the current step, if Step 3.4 is done

## Left out on purpose

- **A third agent.** In our own [test with reviews](../../research/pull-requests/code-review.md#what-we-observed), two agents found on average 85% of what three found together. That was a review of changes, not a walk through rules, so it is only a hint.
- **Vulnerabilities, cloud sessions, work that stops partway and problems that do not give way.** Each has steps of its own, and putting all of them in one story would make it unreal. The coverage names them as not reached. One part is reached after all: the agent stops with a progress note each time it waits for a yes.

## Concerns

- **The two agents use the same model,** so both can miss the same problem or read an unclear rule in the same way. The walkthrough can show that problems exist, but not that none are left.
- **Paper is not practice.** An agent can describe a step correctly and still skip it in real work. The trial in Phases 6 and 7 tests that.
- **The cost is a guess:** about 170,000 tokens for each agent, taken from the same test with reviews. The pull request names the measured number.
