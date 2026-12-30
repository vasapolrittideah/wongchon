# Spec: the steps from a request for a release to a published version

For [issue #231](https://github.com/vasapolrittideah/wongchon/issues/231). This file is not finished: the topics under To confirm still wait for an answer from [@vasapolrittideah](https://github.com/vasapolrittideah), who settles them one at a time.

## To confirm

- What a person sees before the yes, and what the yes covers. The options are one yes for everything, including the merge of a pull request that raises the number, one for that merge and one for the release, or one for each step.
- Whether a release has notes, what is in them and where they are.
- Whether a release has an issue and a session of its own.
- Which steps differ for a fix to an older version.

## What a person decided

| Question | Chosen | Not chosen | Who and when |
|---|---|---|---|
| When does a version count as published? | When people can get it in the usual way, and an agent has checked that they really do: production runs it, or a new installation of the package or the plugin gives that version | When its tag is on GitHub, because a tag does not show that anyone can get the version | @vasapolrittideah, 2026-12-30 |
| Who sets the tag? | An agent, after a person has said yes to that release | A person with commands that the agent prepares, because the work would wait and the person could tag the wrong commit | @vasapolrittideah, 2026-12-30 |
| What has to be true before the tag? | All five: the commit is on `main` on GitHub, or on the release branch for a fix to an older version. It is the commit that the person said yes to, also if `main` has moved since. `mise run check` passes on that commit. The number follows the rules and is the one in every file that holds it. The agent is ready to finish the other steps at once | Fewer conditions | @vasapolrittideah, 2026-12-30 |
| How is a Claude Code plugin with a marketplace of our own kept from reaching people before its release? | The entry in the marketplace names a branch `stable`, which stays on the commit of the last release. The agent moves it to the commit of the new tag as the step that publishes. The rule that `main` is the only permanent branch changes for this | To let the merge that raises `version` publish it, because people who install between two releases would get unreleased work under the old number. To name the tag in the entry, because each release would need a second pull request after the tag | @vasapolrittideah, 2026-12-30 |
