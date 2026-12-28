# ADR-0004: Use MIT-0 as the licence, and keep the notices of other projects

[@vasapolrittideah](https://github.com/vasapolrittideah) decided this on 2026-12-28, in [issue #130](https://github.com/vasapolrittideah/wongchon/issues/130).

## Context and problem statement

Without a licence, nobody may reuse Wongchon. Which one does it get?

Two facts about Wongchon matter most. Its setup will copy files into the repositories of adopters, and some of those are private or commercial. It may also contain text adapted from other projects, as [ADR-0003](0003-adapt-parts-of-agent-skills.md) allows, and that text brings the conditions of its own licence with it.

## Considered options

The option in bold was chosen.

| Question | Options |
|---|---|
| Which licence? | **MIT-0 for everything** · MIT for everything · MIT, with MIT-0 for the files that setup copies · Apache-2.0 · CC BY 4.0 · CC0 · GPL-3.0 |
| Where do the notices of other projects go? | **One file at the root for adapted text, in the file itself if setup copies it, and beside a whole file that we copied** · A `LICENSES/` folder and tags in every file, as REUSE asks |

## Decision outcome

[LICENSE](../../LICENSE) holds the text of MIT-0, which is MIT without the condition to keep the notice. It covers everything in the repository except material from other projects. The comparison is in [documents/licences.md](../research/documents/licences.md).

### The licence

- **Not MIT,** because every adopter would have to keep our notice with the files that they copied. It is the best known, and agent-skills has it, but @vasapolrittideah prefers no duty for adopters to required credit.
- **Not two licences,** because every file would have to belong clearly to one of them.
- **Not Apache-2.0,** because it asks for a copy of the licence and a note in changed files. It is the only one of the first four options that grants patents.
- **Not CC BY 4.0 or CC0,** because Wongchon will also have scripts. Creative Commons advises against CC BY for software, and the Open Source Initiative does not recommend CC0 for it.
- **Not GPL-3.0,** because it could put conditions on the adopter's own project.

If this turns out wrong, new versions can move to MIT. That looks easier than the other way round, which is our own conclusion.

### Material from other projects

MIT-0 covers only what is ours. The rule for the rest is in [AGENTS.md](../../AGENTS.md#documents).

- **A file at the root** is enough inside this repository, because it stays with the text.
- **A file that setup copies** into an adopter's repository leaves the one at the root behind, so it holds no adapted text, or carries the notice itself.
- **A whole copied file** keeps the licence file of its project beside it. The schemas of mise and rumdl in [schemas/](../../schemas/) already did so before this decision.
- **Not the way of REUSE,** because it is a lot of work for a project with few sources.

### Consequences

- Good, because adopters may use, change and pass on our own text without any duty.
- Good, because one licence covers both text and scripts, and GitHub recognises it.
- Bad, because nobody has to name Wongchon.
- Bad, because copies that people already have keep MIT-0, even if a later version has another licence.
- Bad, because the Free Software Foundation [warns](../research/documents/licences.md#what-the-sources-say) that someone who gets a copy without the notice cannot safely rely on the licence. An adopter who wants to be safe can keep the notice.
- Bad, because MIT-0 is less known than MIT and does not mention patents.
- Bad, because an agent has to notice when it adapts text, and no tool checks this.
