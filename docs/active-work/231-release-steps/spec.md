# Spec: the steps from a request for a release to a published version

For [issue #231](https://github.com/vasapolrittideah/wongchon/issues/231).

This file and `plan.md` were approved together by @vasapolrittideah on 2026-12-30, as they were in commit 8a3cc0f59122aae1f6403797e9ab4b266f133f4c.

## What a person decided

| Question | Chosen | Not chosen | Who and when |
|---|---|---|---|
| When does a version count as published? | When people can get it in the usual way, and an agent has checked that they really do: production runs it, or a new installation of the package or the plugin gives that version | When its tag is on GitHub, because a tag does not show that anyone can get the version | @vasapolrittideah, 2026-12-30 |
| Who sets the tag? | An agent, after a person has said yes to that release | A person with commands that the agent prepares, because the work would wait and the person could tag the wrong commit | @vasapolrittideah, 2026-12-30 |
| What has to be true before the tag? | All five: the commit is on `main` on GitHub, or on the release branch for a fix to an older version. It is the commit that the person said yes to, also if `main` has moved since. `mise run check` passes on that commit. The number follows the rules and is the one in every file that holds it. The agent is ready to finish the other steps at once | Fewer conditions | @vasapolrittideah, 2026-12-30 |
| How is a Claude Code plugin with a marketplace of our own kept from reaching people before its release? | The entry in the marketplace names a branch `stable`, which stays on the commit of the last release. The agent moves it to the commit of the new tag as the step that publishes. The rule that `main` is the only permanent branch changes for this | To let the merge that raises `version` publish it, because people who install between two releases would get unreleased work under the old number. To name the tag in the entry, because each release would need a second pull request after the tag | @vasapolrittideah, 2026-12-30 |
| What does a person see before the yes? | A short text with five parts, in this order: the version, with the number before it, the commit and the reason for the number. What users will notice, with breaking changes first. The risks: changes with the level High, data that is moved or deleted, known bugs and what was not checked. The issues that move to the next version. What happens after the yes: the real commands and targets in order, what cannot be taken back, and the command for a rollback | Nothing else was proposed. We found no study on what a person should see, so the five parts are our own selection | @vasapolrittideah, 2026-12-30 |
| What does the yes cover? | Everything up to the closed milestone, in one yes: the merge of a pull request that raises the number, if there is one, the tag, publishing, the check and the milestone. It holds only for the version, the content and the commands that were shown. If a step fails or something differs, the agent stops and asks again. After the merge, every file must be the same as in the commit that the person saw. Replies to a report of a vulnerability and publishing an advisory keep their own question | Two yeses, one for that merge and one for the release, because the pull request changes only the number. One for each step, because people tend to approve without reading when they are asked often | @vasapolrittideah, 2026-12-30 |
| Where are the release notes? | In `CHANGELOG.md` and in the release on GitHub, with the same text, for every version. A release tool writes both if the project has one, otherwise the agent. Every release therefore has a pull request, which the one yes covers | Only the release on GitHub, because the file stays with the code and a tool can write it at almost no cost. Only the file, because people can follow releases on GitHub. No notes | @vasapolrittideah, 2026-12-30 |
| What is in the notes? | Text for the people who use the product, and not a list of commits. Breaking changes come first, with what users have to do, then what is new and what is fixed. Each point links to its pull request. Work that users do not notice is left out, and a version with only such work says so in one line. The person reads the text before the yes. A fixed vulnerability is not described until its advisory is published, and then gets a link | Nothing else was proposed | @vasapolrittideah, 2026-12-30 |
| Where does a breaking change say what users have to do? | In the description of the pull request that makes the change, when it is written, so that a tool can take it from there | Only in the pull request of the release, because a tool can overwrite a correction there | @vasapolrittideah, 2026-12-30 |
| Does a release have an issue and a session of its own? | A session, but no issue. This is a fourth exception to the rule that all work has an issue. The milestone holds what is in the version, the pull request of the release holds the number, the notes and the five parts, and a comment on it holds the yes and the steps that are done. A new session that goes on with a release asks for a new yes | Both, because the issue would be a third copy and GitHub would close it at the merge, before the version is published. Neither, because the session would carry the conversation of other work | @vasapolrittideah, 2026-12-30 |
| How does a fix get on the release branch of an older version? | In one pull request to that branch, with the fix, the number and the notes. The one yes covers it | A pull request for the fix and another for the release, because that needs two yeses. A push without a pull request, because CI would not check it and nothing would hold the yes | @vasapolrittideah, 2026-12-30 |
| What else differs for a fix to an older version? | A person decides each time which older version gets the fix. `mise run check` runs again on the release branch. Only the highest number that is released gets the mark for the newest version: Latest on GitHub, `latest` on npm and the branch `stable` of a plugin. With several older versions, the newest one comes first. The release branch can be deleted once the version is published, because the tag keeps the commit, and the next fix starts from the last tag of that line | Nothing else was proposed | @vasapolrittideah, 2026-12-30 |

## What the agent filled in

- **The place of the rules:** a new file, `conventions/releases.md`. It takes over the section on releases in `CONTRIBUTING.md`, because the steps need more room than a list there. The other files link to it.
- **The name for the five parts:** release brief. The decision brief already has its own parts and is written by another agent.
- **Where the release brief is:** in chat, and in a comment on the pull request of the release. The description of that pull request keeps its usual sections. In a public repository, the comment leaves out known vulnerabilities, private hosts and private names, and the agent gives these only in chat. The other option was the description, but CI allows no other sections there.
- **No decision brief and no agent's review for a release** whose pull request changes only the number and the notes. The release brief takes the place of the first. If a cherry-pick had a conflict, another agent reviews the pull request.
- **Names:** the work branch is `chore/release-v1.2.0`, the title of the pull request `chore: release 1.2.0`, and a release branch `release/v1.4.3`, after the version that it is made for.
- **What a breaking change says:** the last sentence of Summary in the pull request that makes the change. A new section would need a change to the check in CI. If the release tool needs another form, [issue #232](https://github.com/vasapolrittideah/wongchon/issues/232) decides it.
- **When the release on GitHub is made:** after the check that people can get the version, unless this release itself starts the publishing. The notes then never announce something that nobody can get.
- **A yes in a new session:** a new session needs a new yes only for commands that are still to run and that reach production or the work of others. It may check whether the version can be had, and then close the milestone, without one. This matters when a version waits for someone outside, such as for the review in Anthropic's directory.
- **Moving `stable`:** with `--force-with-lease` and the old commit. After a fix to an older version, the old commit can be on a release branch, and a plain push is then refused. [We tried it](../../research/agents/claude-code-plugin-dependencies-and-updates.md#what-we-observed).
- **Where a project writes its commands for publishing and for the check:** in its `COMMANDS.md`, like its other commands.
- **The entry in `CHANGELOG.md` for a fix to an older version:** it also gets on `main`, in the next pull request of a release from there.
- **A decision record, ADR-0007,** for the single yes and the branch `stable`. Both would puzzle someone who knows the rules for merges and branches, both had real alternatives, and a published version cannot be taken back. The reasons for the other choices are in `conventions/releases.md`.

## Requirements

What must always be true:

1. The rules name each step from the request to the published version, in order, and who does it.
2. Nobody starts a release that no person has asked for or agreed to.
3. Before the yes, the agent shows the release brief with its five parts.
4. One yes covers the merge, the tags, publishing, the check, the release on GitHub and the milestone, for the version, the content and the commands in the brief.
5. The five conditions hold before the tag is set.
6. A version counts as published only when people can get it in the usual way and an agent has seen it. The rules say how to see that for a product that is deployed, a package and a plugin. A version that is offered in several ways is published when all of them have it.
7. Every version has the same notes in `CHANGELOG.md` and in the release on GitHub, and they say what the decisions above list.
8. A pull request with a breaking change says what users have to do.
9. A release has a session but no issue. A comment on its pull request holds the yes and the steps that are done.
10. A plugin with a marketplace of its own is published by moving `stable`.

What must not happen:

11. Nothing is merged, tagged or published for a release without the yes, also if the person merges the pull request on GitHub without saying yes to the release.
12. A released number is not used again and its tag is not moved, also if publishing fails after the tag.
13. The mark for the newest version never goes to a version that is lower than another released one.
14. A public comment or the notes never show a vulnerability before its advisory is published.
15. An agent never types a second factor or a password for a registry. If one is needed, the person does that step.

What must stay the same:

16. The rules for the number, for moving open issues to the next milestone, and for an ordinary merge keep their meaning. A project without releases follows none of the new steps.
17. The agent still asks separately before it publishes an advisory or replies to a report.
18. The rules do not say where a product is deployed, and work for one person on GitHub's Free plan.

Edge cases and errors:

19. If a step fails or something differs from the brief, the agent stops, says what is done and what state things are in, and asks again.
20. If `main` moves before the merge, the agent updates the branch and the brief, and asks again if the content changes. If it moves after the merge, the tag still goes on the commit of the merge.
21. If a version waits for someone outside, the agent says that it is not published yet, and leaves the milestone and any advisory open.
22. A cloud session prepares the pull request and stops there, because it cannot create a tag. An agent on a computer shows the brief and goes on.
23. For a fix to an older version of a plugin, the agent says before the decision that most people will not get it, because `stable` stays on the newest version.

## Design

- **`conventions/releases.md`** (new): when it applies, the steps, the release brief, what the yes covers, the conditions before the tag, publishing and the check for each kind of product, the notes, fixes to older versions, what to do when something fails, and the reasons.
- **Files that change with it:**

| File | Change |
|---|---|
| `CONTRIBUTING.md` | The section on releases becomes a row with a link to the new file. The release process leaves "Not decided yet", and with it the section, because nothing else is in it |
| `AGENTS.md` | A line under "Read before you start". "When to ask" links to the yes for a release |
| `conventions/agent-workflow.md` | Rows for what users have to do after a breaking change, the yes to a release, the conditions before the tag, and the check that people can get the version |
| `conventions/issues.md` | The fourth exception to an issue for all work, and a session for a release |
| `conventions/branches.md` | `stable` beside `main`, release branches, and the two names |
| `conventions/pull-requests.md`, `.github/pull_request_template.md` | The sentence in Summary for a breaking change, and what a release leaves out |
| `conventions/merging.md` | The yes for a release as a second way to a merge by an agent, and what "ready to merge" leaves out for it |
| `conventions/milestones.md`, `conventions/handoffs.md`, `conventions/version-numbers.md`, `conventions/vulnerability-reports.md`, `conventions/risky-commands.md`, `conventions/cloud-sessions.md` | Links to the new file in place of what it now says, and "published" in its new meaning |
| `docs/decisions/` | ADR-0007 is new. ADR-0006 and ADR-0003 link to the new places. ADR-0006 no longer says that the second tag brings an earlier release to people with an older Claude Code, because that does not work with a `ref` |
| `GLOSSARY.md` | Published, release branch and release brief |
| `ROADMAP.md` | The note on the tag, "published", the issue and the session goes, except for the command for a rollback, which belongs to [issue #233](https://github.com/vasapolrittideah/wongchon/issues/233). Step 4.4 stays in progress, because other issues for it are open |
| `docs/research/` | The two files with the facts name the files that use them |

- **[Issue #232](https://github.com/vasapolrittideah/wongchon/issues/232)** gets three conditions for the tool: the notes can say what users have to do, a correction is not lost, and it sets no tag before the five conditions hold.
- **Nothing in CI changes.** `check_description.py` already allows a pull request without an issue if the name of its branch has no number.

## Risks

1. **One yes publishes something wrong, and a published version cannot be taken back.** The brief shows the real commands and targets and what cannot be undone. The yes ends at the first failure or difference, and the content after the merge is compared with what the person saw. What is left: a person who reads the brief too quickly.
2. **An agent reads a yes too widely,** such as a merge as a yes to the release. The rules name what does not count. Only text prevents this until Step 5.3 adds hooks.
3. **A forced push to `stable` moves it to the wrong commit.** The command names the old commit and the tag, and the check afterwards installs the plugin as a new person would. Moving the branch back is possible, but people who updated in between keep the wrong version until the next one.
4. **A comment on a public pull request shows something private.** The rule says what stays in chat. No tool finds this.
5. **The rules are not tested on a real release,** because this repository has nothing to release before Phase 7. New agents try them on made-up cases, and we tried only the commands for a plugin, without GitHub.
6. **Undoing:** a revert brings back the old rules, because no project uses them yet.
