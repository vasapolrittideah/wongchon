# Spec: the steps from a request for a release to a published version

For [issue #231](https://github.com/vasapolrittideah/wongchon/issues/231). This file is not finished: the topics under To confirm still wait for an answer from [@vasapolrittideah](https://github.com/vasapolrittideah), who settles them one at a time.

## To confirm

- Whether a release has notes, what is in them and where they are. The options are a release on GitHub, a file `CHANGELOG.md`, both, or none.
- Whether a release has an issue and a session of its own.
- Which steps differ for a fix to an older version.

## What a person decided

| Question | Chosen | Not chosen | Who and when |
|---|---|---|---|
| When does a version count as published? | When people can get it in the usual way, and an agent has checked that they really do: production runs it, or a new installation of the package or the plugin gives that version | When its tag is on GitHub, because a tag does not show that anyone can get the version | @vasapolrittideah, 2026-12-30 |
| Who sets the tag? | An agent, after a person has said yes to that release | A person with commands that the agent prepares, because the work would wait and the person could tag the wrong commit | @vasapolrittideah, 2026-12-30 |
| What has to be true before the tag? | All five: the commit is on `main` on GitHub, or on the release branch for a fix to an older version. It is the commit that the person said yes to, also if `main` has moved since. `mise run check` passes on that commit. The number follows the rules and is the one in every file that holds it. The agent is ready to finish the other steps at once | Fewer conditions | @vasapolrittideah, 2026-12-30 |
| How is a Claude Code plugin with a marketplace of our own kept from reaching people before its release? | The entry in the marketplace names a branch `stable`, which stays on the commit of the last release. The agent moves it to the commit of the new tag as the step that publishes. The rule that `main` is the only permanent branch changes for this | To let the merge that raises `version` publish it, because people who install between two releases would get unreleased work under the old number. To name the tag in the entry, because each release would need a second pull request after the tag | @vasapolrittideah, 2026-12-30 |
| What does a person see before the yes? | A short text with five parts, in this order: the version, with the number before it, the commit and the reason for the number. What users will notice, with breaking changes first. The risks: changes with the level High, data that is moved or deleted, known bugs and what was not checked. The issues that move to the next version. What happens after the yes: the real commands and targets in order, what cannot be taken back, and the command for a rollback | Nothing else was proposed. We found no study on what a person should see, so the five parts are our own selection | @vasapolrittideah, 2026-12-30 |
| What does the yes cover? | Everything up to the closed milestone, in one yes: the merge of a pull request that raises the number, if there is one, the tag, publishing, the check and the milestone. It holds only for the version, the content and the commands that were shown. If a step fails or something differs, the agent stops and asks again. After the merge, every file must be the same as in the commit that the person saw. Replies to a report of a vulnerability and publishing an advisory keep their own question | Two yeses, one for that merge and one for the release, because the pull request changes only the number. One for each step, because people tend to approve without reading when they are asked often | @vasapolrittideah, 2026-12-30 |
