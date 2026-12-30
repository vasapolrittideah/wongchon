# Spec: the steps from a request for a release to a published version

For [issue #231](https://github.com/vasapolrittideah/wongchon/issues/231). This file is not finished: the topics under To confirm still wait for an answer from [@vasapolrittideah](https://github.com/vasapolrittideah), who settles them one at a time.

## To confirm

- Who sets the tag, and what has to be true before that.
- How a Claude Code plugin is kept from reaching people before its release. If its marketplace entry names no `ref` or `sha`, [the newest commit on `main` is what people install](../../research/agents/claude-code-plugin-dependencies-and-updates.md#what-the-sources-say), whatever the tags say.
- What a person sees before the yes, and what the yes covers.
- Whether a release has notes, what is in them and where they are.
- Whether a release has an issue and a session of its own.
- Which steps differ for a fix to an older version.

## What a person decided

| Question | Chosen | Not chosen | Who and when |
|---|---|---|---|
| When does a version count as published? | When people can get it in the usual way, and an agent has checked that they really do: production runs it, or a new installation of the package or the plugin gives that version | When its tag is on GitHub, because a tag does not show that anyone can get the version | @vasapolrittideah, 2026-12-30 |
