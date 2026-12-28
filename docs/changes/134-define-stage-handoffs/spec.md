# Handoffs between the six stages

The requirements and the design for [issue #134](https://github.com/vasapolrittideah/wongchon/issues/134), which completes Step 3.1 of the [roadmap](../../../ROADMAP.md). The maintainer settled each choice below on 2026-12-28, one topic at a time.

## Requirements

The acceptance criteria are in the issue. In short, one file says for each of the six handoffs what is given, who approves it and what proves that the stage is done. It works for every work size, for projects with and without releases, and for one person who holds all the roles.

## Design

### The handoffs

| From → to | What is given | Who approves it | What proves that the stage is done |
|---|---|---|---|
| Define → Design, for medium work | The issue | A person, by asking for the work | The issue has acceptance criteria that someone can check, and a line with the work size |
| Define → Design, for large work | The parent issue and `intent.md` | A person, by deciding to merge `intent.md` | `intent.md` is on `main` |
| Define → Build, for small work | The issue | A person, by asking for the work | The same as for medium work. The line with the work size says why no design is needed |
| Design → Build | `spec.md` | A person: with a yes in chat for medium work, by deciding to merge it for large work | The person has settled every concern that the agent marked in it |
| Build → Verify | The complete change with its tests, committed on the work branch | Nobody. The agent goes on by itself | No work is left open by a `wip:` commit, and `plan.md`, if there is one, matches what was done |
| Verify → Deploy | A pull request that is ready to merge | A person, by deciding to merge | The check passes, the results are under Verification, the agent's review has ended and the acceptance criteria are ticked |
| Deploy → Maintain, with releases | A released version and the command that rolls it back | A person, for each release | There is a tag on `main`, or on the release branch for a fix to an older version, and a rollback worked once before the first release to production |
| Deploy → Maintain, without releases | The commit on `main` | A person, by deciding to merge | The pull request is merged and the issue is closed |
| Maintain → Define | An issue with the problem and its cause | A person, by asking for the fix | The issue has acceptance criteria that someone can check |

- **Work in several pieces:** Define, and Design if there is one, happen once for the parent issue. Build, Verify and the merge happen for each sub-issue that builds a part. A person closes the parent issue after every sub-issue is closed and its criteria are met.
- **A vulnerability on `main` or in a released version of a public repository** is [recorded in private](../../../conventions/vulnerability-reports.md) instead of in an issue.
- **High-risk work** also needs a yes to its plan during Build. This is an existing rule inside a stage, not a handoff. Step 3.2 can ask for more.

### Where the choices came from

| Choice | Why | Not chosen |
|---|---|---|
| Asking for the work approves the issue | A mistake in small work is easy to undo on its branch, and a person checks the `spec.md` of medium work before Build | A separate yes to every issue, because each one would wait for a person once more |
| Small work skips Design | A stage that hands over nothing and has nothing to approve would exist only in name | Passing through Design without a document |
| Nobody approves the handoff to Verify | ADR-0001 lets the agent go on by itself inside one issue | A person who looks at the code first, because that person would check the same change again at the merge |
| The agent's review of a pull request belongs to Verify | The criteria are ticked after that review, because an agent tends to call its own work finished too early. In Verify, agents prove the work. In Deploy, a person decides | The review in Deploy, because only the agent that wrote the change would then say that Verify is done |
| An issue with a pull request ends at the merge, and a release from `main` can hold several issues | GitHub closes the issue at the merge, and ADR-0001 asks a person to allow each release | An issue that ends at the release, because it would need a new status and could not use `Closes`. A release at each merge, because ADR-0001 rejected it |
| Maintain exists without releases too | `main` can have bugs and vulnerabilities in every project | A cycle that ends at the merge, because no rule would say how a later problem comes back in |

- **The cost of ending at the merge:** a closed issue may not have reached users yet. The release or the milestone shows whether it has.
- **Different from the playbook:** its text puts the review of pull requests in Deploy. One of its images puts review under Test, which Wongchon calls Verify.

### Going back to an earlier stage

**Before the merge,** the agent goes back to the stage where the mistake began and fixes it there. It asks a person first only if a person has approved what has to change. Then it repeats the later stages for the parts that the fix affects.

| What is wrong | Go back to | Ask a person first? |
|---|---|---|
| The code or a test | Build | No |
| `plan.md` | Build | Only for high-risk work, or when the plan no longer fits `spec.md`. Otherwise, update the file in the same commit |
| A `spec.md` that a person has accepted | Design | Yes |
| The meaning of an acceptance criterion, or `intent.md` | Define | Yes |

A clearer wording of a criterion that keeps its meaning needs no yes.

**If the work branch has already deleted `spec.md`,** the agent restores its last version, corrects it, pushes it and waits for the yes. Then it deletes the file again and updates the link in the pull request. This costs two commits, but the reviewers can then compare the code with a spec that is right. Not chosen: a yes in chat with a note under Tradeoffs, because the linked spec would not match the code. Deleting the file only after the review, because a commit would then arrive after the review.

**After the merge,** the agent opens a new issue that links to the old one, and does not reopen the old one. If the problem affects users, a person can order a rollback at once, without waiting for the issue.

**Why:** one principle covers the separate cases that the rules already have, and small corrections do not wait. A new issue keeps one pull request for each issue, and the `spec.md` of the old one has been deleted.

**Not chosen:** asking a person every time, because even a bug that a test has just found would wait. Noting the difference only in the pull request, because the issue or `spec.md` would no longer match the code. Reopening the old issue, because it would then have several pull requests.

### Where it is written down

The handoffs go in `conventions/handoffs.md`, next to `work-documents.md`. Nearly everything that is handed over lives in Git or GitHub.

- **Not in `docs/`,** which explains the project instead of guiding the work.
- **Not in `AGENTS.md`,** because every session would load it. That file has 2,100 words already. We guess 600 to 800 words for the new one.

There is no new decision record. The [test](../../../ROADMAP.md) asks for a decision that is hard to reverse, and one pull request can change this text. The reasons go in `conventions/handoffs.md`, and the options that were not chosen go in the pull request.

## Files that change

| File | Change |
|---|---|
| `conventions/handoffs.md` | New: the handoffs, going back, and the reasons. It links to the existing rules instead of repeating them |
| `AGENTS.md` | One line under "Read before you start": read the new file before starting on an issue, and when a stage finds a mistake from an earlier one. Under "When to ask", the item about changing what the work covers also names the meaning of an acceptance criterion |
| `CONTRIBUTING.md` | A row for the new file |
| `conventions/pull-requests.md` and the pull request template | Tradeoffs says what changed in the issue or `spec.md` after a person approved it, instead of departures from them |
| ADR-0001 | The rows about review move from the table for Deploy to the one for Verify, with a note that says when and why. There are five: reviewing every pull request, `/security-review`, findings that block, the limit on small remarks, and adjusting the review |
| `docs/principles.md`, `GLOSSARY.md` and `README.md` | A link to the new file where they mention handoffs |
| `ROADMAP.md` | Step 3.1 is done, its note is removed and the current step is 3.2 |

No new term is needed: the glossary already has Stage and Handoff. `docs/research/agents/ai-native-sdlc.md` already holds the outside facts, including that the text and the image of the playbook disagree about review.

## Out of scope

The issue lists what belongs to later steps. No existing rule about reviews, merges or releases changes, except what goes under Tradeoffs.
