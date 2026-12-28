# Spec: a licence for Wongchon

For [issue #130](https://github.com/vasapolrittideah/wongchon/issues/130). The facts are in [documents/licences.md](../../research/documents/licences.md). Nothing here is decided until the maintainer accepts it.

## Requirements

1. Anyone may use, change and pass on Wongchon, also in a private or commercial project.
2. Adopters get as few duties as possible from the files that Wongchon's setup copies into their repositories.
3. Wongchon may contain text adapted from projects with the MIT licence, such as agent-skills, as [ADR-0003](../../decisions/0003-adapt-parts-of-agent-skills.md) allows.
4. One licence fits both text and scripts.
5. GitHub recognises and shows the licence.

## Choice 1: the licence

| Option | For | Against |
|---|---|---|
| **MIT-0 for everything (proposed)** | An adopter has no duty for our own text. It is approved by OSI, fits text and scripts, and is one licence for the whole repository | Nobody has to name Wongchon. It is less known than MIT, and does not mention patents |
| MIT for everything | The best known, and the one that agent-skills and three other similar projects use. Copies keep the name of the maintainer | By its wording, every adopter has to keep our notice with the files that they copied |
| MIT, with MIT-0 for the files that setup copies | Credit for the plugin, and no duty for adopters | Two licences, and every file must clearly belong to one of them. We do not know yet which files are copied, because Step 4.5 decides it |
| Apache-2.0 for everything | Grants patents | Asks adopters for the most of the permissive licences: a copy of the licence and a note in changed files |

Not proposed: CC BY 4.0, because Creative Commons advises against it for software. CC0, because OSI does not recommend it for software. GPL-3.0, because it could put conditions on the adopter's own project.

**Why MIT-0:** Wongchon's setup will put files into the repository of every adopter, so a duty to keep a notice would reach all of them. If it turns out wrong, moving to MIT for new versions is easier than the other way round, because conditions are easier to add than to remove. What it gives up is required credit.

## Choice 2: the copyright line

`Copyright 2026 Vasapol Rittideah`, which is the name that the commits already show in public.

## Choice 3: material from other projects

No licence of ours removes the duty to keep the notice of a project with the MIT licence. So:

- When we adapt text or code from another project, its source, copyright notice and licence text go in `THIRD_PARTY_NOTICES.md` at the root, with the files of ours that use it. The first pull request that adapts something creates the file. An idea described in our own words needs no entry, which is our own reading and not legal advice.
- A file that setup copies into an adopter's repository has no adapted text. If it cannot do without, the notice and the licence text go in that file, because the one at the root does not travel with it.
- `LICENSE` holds only the unchanged text of our licence. GitHub may not recognise it otherwise.

The alternative is the `LICENSES/` folder and the tags in every file that REUSE asks for. It is more exact, but a lot of work for a project with few sources.

## What changes in the repository

| File | Change |
|---|---|
| `LICENSE` | New, with the text of the chosen licence |
| `docs/decisions/0004-….md` | New, with choices 1 and 3 and their reasons. The choice is hard to take back, involves a real trade-off, and may puzzle someone who expects MIT |
| `AGENTS.md` | The rule from choice 3, under Documents |
| `README.md` | A short section that names the licence |
| `ROADMAP.md` | Step 2.3 done and 3.1 current, the note for 2.3 and the row for `LICENSE` removed, a row for `THIRD_PARTY_NOTICES.md` added, and a note for Step 5.3: put the licence in `plugin.json`, and check that `LICENSE` and the notices reach people who install the plugin |
| ADR-0003, `docs/research/documents/licences.md` | Links to ADR-0004 where they fit |

## Checks

- `mise run check` passes.
- GitHub's API returns the chosen licence. It reads `main`, so this can only be checked after the merge. Before it, compare `LICENSE` with the published text.
