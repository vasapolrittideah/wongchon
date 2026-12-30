# ADR-0007: One yes for a whole release, and a branch `stable` for a plugin

[@vasapolrittideah](https://github.com/vasapolrittideah) decided this on 2026-12-30, one topic at a time, in [issue #231](https://github.com/vasapolrittideah/wongchon/issues/231).

## Context and problem statement

A person allows every release, and an agent does the work. A release has several steps that could each ask for a yes: the merge of the pull request that raises the number, the tag, and publishing. Elsewhere in our rules, a yes to a merge [covers one pull request and nothing more](../../conventions/merging.md#an-agent-merges-after-a-clear-yes). How often is the person asked?

A published version often cannot be taken back, so it must not get out before the yes. For a Claude Code plugin it did: if its marketplace names no branch, tag or commit, people who install it get [the newest commit on `main`](../research/agents/claude-code-plugin-dependencies-and-updates.md#what-the-sources-say). Two people could both have version 1.0.0 with different content. How does a plugin reach people only when it is released?

## Considered options

The option in bold was chosen.

| Question | Options |
|---|---|
| How many times does a person say yes to a release? | **Once, for everything up to the closed milestone** · Twice, for the merge and for the release · Once for each step |
| What do people get who install a plugin from a marketplace of its own? | The newest commit on `main` · The tag that the marketplace names · **The branch `stable`, which the agent moves to the tag as the last step** |

## Decision outcome

The rules are in [conventions/releases.md](../../conventions/releases.md), with the reasons for the other choices about releases. The reasons for these two:

- **One yes,** because the pull request of a release changes only the number and the notes, so there is nothing to decide about it alone. The [release brief](../../conventions/releases.md#the-release-brief) shows every command before the yes. Users of Claude Code [approve 97% of single permission prompts, but reject 39% of plans](../research/agents/when-to-ask.md), which suggests that they judge one larger question more carefully. The yes is wide in steps but narrow in content: it ends as soon as a step fails or something differs.
- **Not the newest commit on `main`,** because the merge that raises the number would publish the plugin, before the tag and the last check.
- **Not a tag in the marketplace,** because each release would then need a second pull request after the tag. Naming the tag before it exists [made installations fail](../research/agents/claude-code-plugin-dependencies-and-updates.md#what-we-observed).
- **`stable`,** because a plugin then follows the same order as every other product: the tag, publishing, the check. The documentation of Claude Code uses the same name for such a branch.

### Consequences

- Good, because a person decides once, from one text.
- Good, because nobody gets a plugin that is not released. Publishing it takes one command, and so does rolling it back.
- Bad, because one yes that was given too quickly publishes the version. In a survey, more formal approval [did not go with fewer failed changes](../research/version-control/releases-and-release-notes.md#what-the-sources-say), but it was about approval by people outside the team.
- Bad, because only text stops an agent that reads the yes too widely, until Step 5.3 of the [roadmap](../../ROADMAP.md) adds hooks.
- Bad, because there is a second permanent branch, and moving it sometimes needs a push with force.
- Bad, because Claude Code no longer finds an earlier release for people whose Claude Code is too old for the newest one. It does so only for a plugin [without a `ref`](../research/agents/claude-code-plugin-dependencies-and-updates.md#what-the-sources-say). This was one of the reasons for the second tag in ADR-0006.
- Bad, because most people cannot get a fix to an older version of a plugin.
