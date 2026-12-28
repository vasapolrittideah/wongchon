# Spec: what an agent records while it works on an issue

For [issue #144](https://github.com/vasapolrittideah/wongchon/issues/144). Work size: medium. Risk: high, because it adds rules that agents follow in all later work.

## What a person decided

[@vasapolrittideah](https://github.com/vasapolrittideah) chose these in chat on 2026-12-28, one topic at a time.

| Question | Chosen | Not chosen |
|---|---|---|
| Where does the progress note go? | The body of the `wip:` commit | A comment on the issue. A file such as `progress.md`. The description of a draft pull request |
| When is unfinished work pushed? | Each time the agent stops, and before the build if there is a `plan.md` | Only where a rule already demands it. After every commit |
| Where do failed attempts go? | In the progress note, then summed up in the pull request | No record. A comment on the issue. A permanent file such as `NOTES.md` |
| How does a lasting lesson reach the documents? | A fact and a rule take different ways | Every lesson in the pull request at hand. An issue for every lesson. A file that collects lessons |

## Requirements

### Progress note

1. It is written each time the agent stops while the work on the issue is not finished. Waiting for a person's answer counts as stopping, because the agent cannot know whether the person comes back to the same session.
2. It says:
   - what is done, and what comes next
   - which commands checked the work and with what result, and what has not been checked
   - what is uncertain, and which attempts failed
   - which answer the work waits for, and from whom

   A part with nothing to say is left out.
3. It does not list the changed files, because Git shows them.
4. If there is nothing to commit, an empty commit carries it. If nothing is new since the last note, there is no new one.
5. What a person has decided goes in `spec.md` at once, or in the issue if the work has no `spec.md`. The note does not repeat it.

### Pushing

1. The branch is pushed before the build if there is a `plan.md`, whatever the risk level.
2. It is pushed each time the agent stops with unfinished work, after the note is written.
3. It is pushed when the pull request is opened, as before.
4. The first two need no draft pull request.
5. If a person says not to push yet, that comes first.

### Continuing

1. When a person asks for work on an issue to be continued, the status `In progress` does not stop the agent.
2. The agent finds the branch by the issue number, gets its newest commits and reads the issue, the last commits, `plan.md`, `spec.md` and the pull request, as far as they exist.
3. A note is a claim. The agent compares it with the real state, and runs the named checks again before it relies on them. A yes from a person counts only if `spec.md`, the issue or the pull request records it, or the person confirms it.

### Failed attempts

1. While a problem is open, the note names every failed attempt at it. For a problem that is solved, it names only an attempt that the next agent would probably repeat.
2. It says what was tried and what was seen. A cause that is a guess is called a guess.
3. A new note repeats what still matters from the one before, because the next session starts from the last one.
4. When the work is done, only an attempt that a person needs for the decision, or that later work would probably repeat, goes under Tradeoffs in the pull request. The rest stays in the commits of the pull request and is not maintained.

### Lasting lessons

Before asking for review, the agent asks once: did this work show something that later work needs, and that the code, the tests and the tools do not already say? Often there is nothing, and then it writes nothing.

| What it is | Where it goes | Who decides |
|---|---|---|
| A fact that belongs to this work | The document that already covers the subject, in the same pull request | A person, at the merge |
| Any other fact | A new issue | A person, by asking for the work |
| A new rule, or a rule whose meaning changes | A proposal in chat, and an issue if the person agrees. If a tool can check it, the proposal is a check | A person, before the issue is opened |

If the agent cannot tell a fact from a rule, it is a rule. The last row is the same way that `REVIEW.md` already uses for a problem that comes back.

## Details that the agent filled in

[@vasapolrittideah](https://github.com/vasapolrittideah) accepted them on 2026-12-28, with a yes to this spec and to `plan.md`.

- **An open pull request changes little.** The note still goes in a `wip:` commit, but does not repeat what the pull request or its comments already show. When only the decision to merge is left, the work is finished and needs no note.
- **A `spec.md` that waits for a yes** is committed as `wip:`, because the note says that it waits.
- **Every failed attempt at an open problem is recorded,** and not only one that is likely to be repeated. The spec for [issue #143](https://github.com/vasapolrittideah/wongchon/issues/143) counts attempts across sessions, so the next session needs all of them.
- **A vulnerability that is fixed in private** gets its note as a comment on the advisory, under the same rules as its plan. A commit in the private fork could become public after the merge.

## Design

| Place | Change |
|---|---|
| `conventions/commits.md`, Unfinished work | What the note says, with a new example. The only place with its content |
| `conventions/agent-workflow.md` | New sections on stopping, continuing and lasting lessons, with rows in the table and the reasons |
| `conventions/work-documents.md` | `plan.md` is pushed for every risk level |
| `conventions/pull-requests.md` | Drafts no longer says that pushing unfinished work needs a draft. Tradeoffs names failed attempts |
| `conventions/issues.md`, `conventions/vulnerability-reports.md` | One link or sentence each, for continuing an issue and for the private note |
| `REVIEW.md` | A link, so that the two ways for a rule stay one |
| `AGENTS.md` | One line under Read before you start, for stopping and continuing |
| `GLOSSARY.md` | "Progress note" and "Lasting lesson" |
| `docs/research/agents/progress-notes-and-lasting-lessons.md` | A new file with the outside facts. The part on notes in `workflow.md` moves there |
| `ROADMAP.md` | The three notes for Step 3.3 on these choices go away. A note for Step 6.2 tests the guesses |

**Principle 2:** where a note goes is an agreement that a model cannot guess, and pushing prevents the loss of work.

**No decision record.** The choices involved real trade-offs, but each is easy to reverse by changing text, so they do not meet the test in `ROADMAP.md`. The reasons go beside the rules, and the options not chosen go in the pull request.

## Risks

- **The note can be wrong or overconfident,** and the next agent can believe it. That is why it separates what was checked from what was not, and why a session that continues checks first.
- **A pushed commit stays public,** even if the branch is deleted. The existing rule to read the text for private information before each push now applies more often.
- **The rule is only text.** An agent can forget it, and a session that crashes writes nothing. Hooks belong to Step 5.3.
- **It costs tokens.** A note is about 150 to 250 tokens and the new rules are about 700, read once for each issue. Both are guesses until they are measured in the pull request.
- **The evidence is thin.** No study that we found tests a commit body as the place, or the models that we use.
