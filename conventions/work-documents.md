# Documents for medium and large work

`intent.md`, `spec.md` and `plan.md` exist only while the work is being done. The [work size](issues.md#work-size) says which work gets which of them.

## Where they live

Keep all documents of one piece of work in one folder, `docs/changes/<issue-number>-<short-description>/`, such as `docs/changes/42-reset-password-link/`. For large work, use the number of the parent issue. The exception is a vulnerability that is fixed in private: it gets no files, and its spec and plan are [comments on the advisory](vulnerability-reports.md#work-size-risk-and-documents).

| Document | Holds | Place | Deleted |
|---|---|---|---|
| `intent.md` | What is wanted and why | Merged into `main` | In the last sub-issue |
| `spec.md` of large work | Requirements and design | Merged into `main`, because every sub-issue needs it | In the last sub-issue |
| `spec.md` of medium work | Requirements and design | Only on the work branch | Before the pull request is ready for review |
| `plan.md` | Only what will be done, in which order, and which tests prove it | Only on the work branch | Before the pull request is ready for review |

`plan.md` never holds a requirement, a design choice or a reason that is not also in `spec.md`, `intent.md` or the issue. It links to them instead, so nothing is lost when it is deleted.

**Until Step 4.1 of the [roadmap](../ROADMAP.md) is done, `intent.md` and `spec.md` have no fixed format.** Each must hold what the table says, under any headings that fit. Step 4.1 can also change the folder. The format of `plan.md` is open until Step 4.2.

## Writing them

The points where the agent waits for a person are in [AGENTS.md](../AGENTS.md#when-to-ask).

1. **`intent.md`** gets a sub-issue and a pull request of its own. It is accepted when a person decides to merge it.
2. **`spec.md`** comes before any other part of the build:
   - **Large work:** it gets a sub-issue and a pull request of its own, after `intent.md` is merged. It is accepted in the same way.
   - **Medium work:** commit it on the work branch, push it, give the person the link in chat and wait for a yes.
3. **`plan.md`** is committed on the work branch before the build, once for medium work and once for each sub-issue that builds a part of large work. Push it, whatever the risk, because until then it is only on one computer. If the [risk level](issues.md#risk-level) is High, wait for a yes. Otherwise, tell the person the plan in chat and go on.

If the work size is medium and the risk level is High, write `plan.md` straight after `spec.md`, push both and ask for one yes to the two together.

Put something new where it belongs at once, such as a requirement in `spec.md`, and not only in `plan.md`.

### Departing from them

When the work departs from `spec.md` or `plan.md`, correct the file in the same commit. Wait for a new yes first only if a person accepted the file and the difference changes at least one of these:

- a requirement
- something that users notice
- a choice that a person settled, as opposed to a detail that the agent filled in
- how a risk is controlled, such as the order of a migration or the way to undo it

Otherwise go on, and name the difference under [Tradeoffs](pull-requests.md#description) in the pull request.

## Deleting them

When the work is done, delete the whole folder, in the pull request that finishes the work. A sub-issue of large work that is not the last one deletes only its `plan.md`.

Before you delete `spec.md`, go through it point by point and move what still matters:

| What the spec holds | Where it goes |
|---|---|
| Behaviour that must stay true | A test |
| A number for quality that must be kept | The quality bar. Until Step 4.3 of the roadmap defines it, a test or another check |
| The reason for an important choice | A decision record, if it meets the [test](../AGENTS.md#documents) |
| The reason for a small choice, or something left out on purpose | A comment in the code, and a test if possible |
| The structure of the system | `ARCHITECTURE.md`. Create it if it does not exist yet |
| A word with a special meaning | [GLOSSARY.md](../GLOSSARY.md) |
| Work that is not done | A new issue |

In large work, most of this moves in the pull request that builds each part. The last one checks that nothing is left.

Then say in one bullet under [Verification](pull-requests.md#verification) where each point went, and [link to the last version](pull-requests.md#link-to-specmd) of the deleted `spec.md`.

**Why:** after the work, tests say what a feature must do. A spec that stays on `main` goes out of date, and agents tend to follow it anyway. One folder for each piece of work keeps two large ones apart and can be deleted in one go. A folder that is still there after its work has ended shows that someone forgot to delete it. The cost is that no single document describes a whole feature. See [ADR-0001](../docs/decisions/0001-adapt-the-two-ai-native-sdlc-articles.md#where-each-document-lives).
