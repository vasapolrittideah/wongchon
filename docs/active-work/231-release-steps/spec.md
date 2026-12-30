# Spec: the steps from a request for a release to a published version

For [issue #231](https://github.com/vasapolrittideah/wongchon/issues/231). This file is not finished: the topics under To confirm still wait for an answer from [@vasapolrittideah](https://github.com/vasapolrittideah), who settles them one at a time.

## To confirm

- How a Claude Code plugin is kept from reaching people before its release. If its marketplace entry names no `ref` or `sha`, [the newest commit on `main` is what people install](../../research/agents/claude-code-plugin-dependencies-and-updates.md#what-the-sources-say), whatever the tags say. The options are to accept that, to name the tag in the entry, or to name a branch `stable` that moves at each release. [Our tests](../../research/agents/claude-code-plugin-dependencies-and-updates.md#what-we-observed) cover all three.
- What a person sees before the yes, and what the yes covers.
- Whether a release has notes, what is in them and where they are.
- Whether a release has an issue and a session of its own.
- Which steps differ for a fix to an older version.

## What a person decided

| Question | Chosen | Not chosen | Who and when |
|---|---|---|---|
| When does a version count as published? | When people can get it in the usual way, and an agent has checked that they really do: production runs it, or a new installation of the package or the plugin gives that version | When its tag is on GitHub, because a tag does not show that anyone can get the version | @vasapolrittideah, 2026-12-30 |
| Who sets the tag? | An agent, after a person has said yes to that release | A person with commands that the agent prepares, because the work would wait and the person could tag the wrong commit | @vasapolrittideah, 2026-12-30 |
| What has to be true before the tag? | All five: the commit is on `main` on GitHub, or on the release branch for a fix to an older version. It is the commit that the person said yes to, also if `main` has moved since. `mise run check` passes on that commit. The number follows the rules and is the one in every file that holds it. The agent is ready to finish the other steps at once | Fewer conditions | @vasapolrittideah, 2026-12-30 |
