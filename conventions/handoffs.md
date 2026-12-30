# Handoffs between stages

Work moves through six stages: Define, Design, Build, Verify, Deploy and Maintain. A handoff says what one stage gives to the next, who approves it, and what proves that the stage is done.

One person can hold every role here. Where the table says "a person", it can be the same one each time, but never an agent.

## The handoffs

| From → to | What is given | Who approves it | What proves that the stage is done |
|---|---|---|---|
| Define → Design, for medium work | The [issue](issues.md) | A person, by [asking for the work](issues.md#starting-on-an-issue) | The issue has acceptance criteria that someone can check, and the lines with the [work size](issues.md#work-size) and the [risk level](issues.md#risk-level) |
| Define → Design, for large work | The parent issue and `intent.md` | A person, by deciding to merge `intent.md` | `intent.md` is on `main` |
| Define → Build, for small work | The issue | A person, by asking for the work | The same as for medium work. The line with the work size says why no design is needed |
| Design → Build | [`spec.md`](work-documents.md#writing-them) | A person: with a yes in chat for medium work, by deciding to merge it for large work | The person has settled everything that the agent put under [To confirm](work-documents.md#specmd) |
| Build → Verify | The complete change with its tests, committed on the work branch | Nobody. The agent goes on by itself | No work is left open by a [`wip:` commit](commits.md#unfinished-work), and `plan.md`, if there is one, matches what was done |
| Verify → Deploy | A pull request that is [ready to merge](merging.md#ready-to-merge) | A person, by deciding to merge from the [decision brief](pull-requests.md#the-decision-brief) | Every point under [Ready to merge](merging.md#ready-to-merge) is true |
| Deploy → Maintain, with releases | A [published version](releases.md) and the [command that rolls it back](rollbacks.md#the-section-in-commandsmd) | A person, with [one yes](releases.md#what-the-yes-covers) for each release | An agent [has seen that people can get the version](releases.md#publishing-and-checking), its tag is on `main`, or on the release branch for a fix to an older version, and the [last practice of a rollback](rollbacks.md#practising) that was due has worked, or a person decided to release without it. Before the first release to production, it always has to work, unless the product [cannot be rolled back at all](rollbacks.md#the-section-in-commandsmd) |
| Deploy → Maintain, without releases | The commit on `main` | A person, by deciding to merge | The work on the issue is [done](merging.md#done). If the merge is deployed, a [rollback has worked](rollbacks.md#a-project-without-releases) before the first real users come, unless the product [cannot be rolled back at all](rollbacks.md#the-section-in-commandsmd) |
| Maintain → Define | An [issue with the problem](production-problems.md#what-the-issue-holds), and its cause as far as it is known | A person, by asking for the fix | The issue has acceptance criteria that someone can check |

- **Small work skips Design.** If it turns out to need design, follow the rule for work that [turns out larger](issues.md#work-size).
- **A [prototype](prototypes.md) belongs to Design.** Its result goes in `spec.md`. It does not prove that Design is done, and the build does not start because of it.
- **Work with sub-issues:** Define, and Design if there is one, happen once for the parent issue. Build, Verify and the merge happen for each [sub-issue](issues.md#parent-issues-and-sub-issues) that builds a part. The parent issue has no merge of its own, so a person closes it after every sub-issue is closed and its criteria are [settled](merging.md#done). The parent issue of [cancelled work](cancelled-work.md#after-the-yes) is closed by an agent after a yes, and its criteria can stay open.
- **A release is not part of the work on an issue,** which is [done](merging.md#done) after the merge and the clean-up. It is a separate part of Deploy, with [steps](releases.md#the-steps) and a session of its own. A release from `main` holds everything merged since the one before it, so it can cover several issues. A closed issue may therefore not have reached users yet. The release or its [milestone](milestones.md) shows whether it has.
- **A vulnerability on `main` or in a released version of a public repository** is [recorded in private](vulnerability-reports.md#when-we-find-one-ourselves), not in an issue.
- **Work with the [risk level](issues.md#risk-level) High** also needs a yes to its [plan](../AGENTS.md#when-to-ask) before the build. For medium work, `spec.md` and `plan.md` get [one yes together](work-documents.md#writing-them). [Recording a yes](work-documents.md#recording-a-yes) says where it is written down.

## Going back to an earlier stage

**Before the merge,** go back to the stage where the mistake began and fix it there. Ask a person first only where the table says so. Then repeat the later stages for the parts that the fix affects.

| What is wrong | Go back to | Ask a person first? |
|---|---|---|
| The code | Build | No |
| A test | Build | Only if it [weakens the test](tests.md#weakening-a-test), or if [no source](tests.md#a-test-that-is-itself-wrong) says that the test is wrong |
| Another check, or its limit | Build | Only if the correction [weakens the check](quality-bar.md#weakening-a-check) other than to silence a single [wrong finding](quality-bar.md#a-finding-that-is-wrong) with a source, or sets or changes a [number of the quality bar](quality-bar.md#what-it-contains) other than to record a better value |
| `plan.md` | Build | Only for a plan that a person approved, and only if the correction [needs a yes](work-documents.md#departing-from-them) |
| A `spec.md` that a person has accepted | Design | Only if the correction [needs a yes](work-documents.md#departing-from-them) |
| The meaning of an acceptance criterion, or `intent.md` | Define | Yes |

A clearer wording of a criterion that keeps its meaning needs no yes.

If the work branch has already [deleted `spec.md`](work-documents.md#deleting-them), restore its last version, correct it and push it. Wait for the yes if the correction needs one. Then delete it again and update the [link in the pull request](pull-requests.md#link-to-specmd).

**After the merge,** also when a [criterion that was checked later](issues.md#an-issue-that-is-only-a-check) is not met, open a new issue that links to the old one and says [what the pull request said about the problem](pull-requests.md#the-humans-review). Do not reopen the old one. If the problem affects users, a person can order a [rollback](rollbacks.md) at once, without waiting for the issue.

**Why:** asking for the work counts as approving the issue, because a mistake in small work is easy to undo on its branch, and a person checks the `spec.md` of larger work before Build. The agent's review belongs to Verify, because an agent tends to call its own work finished too early. In Verify, agents prove the work. In Deploy, a person decides. The work on an issue does not wait for a release, because GitHub closes the issue at the merge and one release can cover several issues. Maintain exists without releases too, because `main` can have bugs and vulnerabilities in every project. Going back to where a mistake began keeps the issue and `spec.md` in line with the code. Restoring a deleted `spec.md` costs two commits, but the reviewers can then compare the code with a spec that is right. A new issue after the merge keeps one pull request for each issue. These choices are our own judgement, and the trial project will test them. See [ADR-0001](../docs/decisions/0001-adapt-the-two-ai-native-sdlc-articles.md) and [agents/ai-native-sdlc.md](../docs/research/agents/ai-native-sdlc.md).
