# Spec: the workflow of an agent for one issue

For [issue #142](https://github.com/vasapolrittideah/wongchon/issues/142). It says which steps an agent must follow between starting an issue and the merge, which are left to the agent, and where this is written down.

## What a person has settled

@vasapolrittideah chose these in chat on 2026-12-28, one topic at a time. The option in bold was chosen.

| Question | Options |
|---|---|
| What does an agent read before it changes a feature that exists? | Only the tests · **The tests, and the issue behind the lines that change** · The whole history and every related issue |
| What if the feature has no tests? | Change it and report `NOT TESTED` · **Write a test of the current behaviour first** · Ask a person each time |
| How does an agent check its own work during the build? | Only the existing rules · **The existing rules, and proof before calling a failure old** · Fixed steps, such as running the tests after each change |
| Where is the workflow? | **A new file in `conventions/`** · In `handoffs.md` · In `AGENTS.md` |

## Requirements

### 1. A new file, `conventions/agent-workflow.md`

It starts with one table that takes an issue from the start to the merge. Each row links to the rule that holds the details, and names the exception in [principle 2](../../principles.md#2-strict-about-results-free-in-the-way-of-working) that allows the step to be fixed: **agreement** (a model cannot guess it), **harm** (it prevents harm that is hard to undo or that reaches others) or **evidence** (the step is itself the proof).

| Stage | Step | Which work | Rule | Fixed because |
|---|---|---|---|---|
| Start | Check that you may start, and set the status | All | `issues.md` | Harm |
| Start | Create or enter the worktree, and name the branch | All | `branches.md` | Harm |
| Design | Read why the feature is as it is, before you design or change it | A feature that exists | New, section 2 | Agreement |
| Design | Write `intent.md` or `spec.md`, and wait for a yes | `intent.md`: large. `spec.md`: medium and large | `work-documents.md` | Agreement |
| Build | Write `plan.md`. For High risk, wait for a yes to the plan | `plan.md`: medium and large. The yes: High, whatever the size | `work-documents.md`, `AGENTS.md` | Agreement, and harm for High |
| Build | Test the current behaviour before you change it | A feature without tests | New, section 3 | Evidence |
| Build | Commit a failing test before the fix | Bugs | `commits.md` | Evidence |
| Build | Build, with a commit after each finished piece | All | `commits.md` | Agreement |
| Build | Prove that a failure is old before you say so | Whenever you want to say it | New, section 4 | Evidence |
| Verify | Delete the documents, after moving what still matters | Medium and large | `work-documents.md` | Agreement |
| Verify | Check your own work before asking for review | All | `pull-requests.md` | Evidence |
| Verify | Open the pull request | All | `pull-requests.md` | Agreement |
| Verify | Have a new agent review it | All, unless meaning and behaviour stay the same | `pull-requests.md` | Evidence |
| Verify | Tick the acceptance criteria | All | `issues.md` | Evidence |
| Deploy | Update the branch and pass on the decision brief. A person decides the merge | All | `merging.md` | Harm |
| Deploy | Clean up after the merge, then ask whether to archive the sessions | All | `merging.md` | Harm |

- The rows are in the usual order. An order is fixed only where this file or a linked rule says "before" or "after".
- Small work skips the rows for documents. In large work, each sub-issue goes through the table by itself, and the parent issue does not.
- The file says that what no rule fixes is left to the agent. It also says that the rules in `AGENTS.md` that apply all the time, such as those on research and on when to ask, are not repeated in it.

### 2. Reading before a change

This applies when the work adds to, changes or removes the behaviour of a feature that exists. The order of reading is free.

- Read the tests of the part that will change. They say what it must do now.
- Read the issue and the pull request behind the lines that will change or go away. They say why.
- If the work only adds something, there may be no old line to follow. Search the closed issues once for the name of the feature, including those closed as not planned.
- Old issues are history. Where one disagrees with a test, the test counts.
- If the change would undo something that was done or left out on purpose, and the new issue does not say so, ask before building it.

From a line to its issue. These commands use only `git` and GitHub's REST API, because `gh pr` and `gh issue` do not work in a [cloud session](../../../conventions/cloud-sessions.md):

```bash
git blame -w -C -L 40,60 <file>
gh api 'repos/{owner}/{repo}/commits/<commit>/pulls' --jq '.[] | "#\(.number) \(.title)\n\(.body)"'
gh api 'repos/{owner}/{repo}/issues/42' --jq '.title, .body'
gh search issues '<name of the feature>' --repo <owner>/<repo> --state closed
```

If the commit only moved or formatted the line, continue from the commit before it. If it has no pull request or issue, its message is all there is, so go on.

### 3. A feature without tests

- Before the change, write a test of the current behaviour. Cover only what the change could affect and what must stay the same.
- Run it on the code that has not changed yet. It must pass. Commit it before the change.
- If the current behaviour looks wrong and no old issue explains it, say in a comment in the test that nobody has confirmed it, and open an issue. For a vulnerability, follow `vulnerability-reports.md` instead.
- If no such test can be written, such as because the behaviour depends on a system that the agent cannot reach, go on and write `NOT TESTED` with the reason under Verification.

### 4. A failure that was there before

An agent may say that a failing test or check has nothing to do with its change only after it ran the same one on the code without the change and saw the same failure. Otherwise, it treats the failure as its own. Whether such a pull request may be merged is already in `merging.md`.

### 5. Other files

- `AGENTS.md`: the line for starting on an issue points to the new file. The line for `handoffs.md` stays for moving to another stage and for a mistake from an earlier one.
- `CONTRIBUTING.md`: the new file is in the table.
- `docs/research/`: a new file, `agents/repository-history-and-untested-code.md`, on reading history and on code without tests. New facts on self-checks go in `agents/workflow.md`, and those on where to put instructions in `documents/locations-names-and-agent-reading.md`.
- `ROADMAP.md`: Step 3.3 is in progress. The two notes that this issue settles are gone, the note for Step 4.2 that waits for this answer links to it, and a note for Step 6.2 asks the trial to test the new steps.

## Left to the agent

These were considered and get no rule, because none of the three exceptions fits:

| Step | Why it is not fixed |
|---|---|
| The order of reading the code, and how much more to read | Principle 2 names this as something that it rules out. In [one study](https://arxiv.org/html/2602.08316v3), agents that chose earlier cases by themselves solved less than with none |
| Running every check before the first change | It only proves something when a failure is called old, so section 4 asks for it then |
| Running the tests after each change, or reading the work again at the end | A fresh reviewer helps more. Telling an agent to look at its changes again gained 0.5 to 0.7 points in [one study](https://arxiv.org/html/2610.34577), and a separate critic 3.9 to 9.5 |
| Writing tests first for new behaviour | [ADR-0001](../../decisions/0001-adapt-the-two-ai-native-sdlc-articles.md#verify-and-evals) already made it advice |
| How to split the build, and in which order | The result can be checked whatever the method was |
| Summing up the issue before starting | An unclear issue already has to be [asked about](../../../conventions/issues.md#starting-on-an-issue) |

## What the agent filled in

A person has not settled these. A yes to this spec settles them too:

1. **Asking when a change undoes something done on purpose.** It is one more reason to stop, but reading old issues has little use if a conflict changes nothing.
2. **The rules are for the behaviour of code,** not for documents. This repository has only documents and a few scripts, so the new steps will rarely apply here until there is plugin code.
3. **Behaviour that looks wrong gets a comment and an issue.** Without the comment, someone could read the test as a requirement.
4. **One search** is a guess and a starting value, not a measured number.

## Risks

- **An agent does not open the new file.** We found no test of whether agents open a file that `AGENTS.md` links to with "before X". The three new rules are therefore in the file itself and not one more link away.
- **A test locks in a fault.** In [a study with Claude Haiku 4.5](https://arxiv.org/html/2610.11835), 8% to 17% of the generated tests confirmed a fault that was put into the code. The comment and the issue make this visible, but do not prevent it.
- **More to read for each issue.** The new file will have about 900 words, or about 1,300 tokens. Both numbers are estimates.
- **No study used the newest models.** The studies that we found stop before Claude Opus 5.6.

## Decision records

None. A record needs a choice that is hard to reverse, and all four can be reversed by changing text. The reasons go in the new file and the pull request.

## Not part of this work

When an agent gives up and asks ([issue #143](https://github.com/vasapolrittideah/wongchon/issues/143)), what it records ([issue #144](https://github.com/vasapolrittideah/wongchon/issues/144)) and when it uses subagents ([issue #145](https://github.com/vasapolrittideah/wongchon/issues/145)). Those issues can add rows or sections to the new file.
