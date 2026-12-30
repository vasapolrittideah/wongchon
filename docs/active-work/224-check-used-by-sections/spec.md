# Spec: check the "Used by" sections in `docs/research/`

For [issue #224](https://github.com/vasapolrittideah/wongchon/issues/224). This file is not finished: Requirements, Design and Risks follow when nothing is left under To confirm. All counts are from commit e574522.

## To confirm

1. **Does the check refuse an entry whose file has no link back?**
   - Evidence: 92 entries have none. 71 of them name an ordinary Markdown file. The other 21 name a settings file, a script, a workflow, a folder, or a template in `.github/`. JSON files allow no comments, so `biome.json`, `renovate.json` and `.claude/settings.json` can never link back. Of the 10 entries for `ROADMAP.md`, 9 name a note that still exists and only lacks the link. The tenth, "Step 3.3" in `agents/workflow.md`, has no note any more.
   - Earlier reviews: pull request #221 had an entry without a link back. In #89 and #101, a review asked for the missing link back and marked it as blocking.
   - If the choice is wrong: entries that are out of date stay unnoticed, or correct entries are deleted to make the check pass.
   - Proposal: refuse it for a Markdown file outside `.github/`, and accept it for the other files.
2. **How exact is an entry?**
   - Evidence: the findings in #140 and #165 were about the step or phase of a note in `ROADMAP.md`. The file itself was listed each time.
   - If the choice is wrong: a reader has to search a long file, or the check demands more upkeep than it is worth.
   - Proposal: not written yet.
3. **Who writes the list?**
   - Evidence: only 28 of the 188 entries are a bare link. The others also say what the research is used for, which a command cannot know.
   - If the choice is wrong: the explanations are lost, or people keep doing by hand what a command could do.
   - Proposal: not written yet.

## What a person decided

| Question | Chosen | Not chosen | Who and when |
|---|---|---|---|
| Which files does "Used by" have to list? | Every file outside `docs/research/` that links to the research file, including `ROADMAP.md` | Also the research files that link to it. Or the same as chosen, but without `ROADMAP.md` | @vasapolrittideah in chat, 2026-12-30 |

## What the agent filled in

- **Files in `docs/active-work/` do not count,** because they are deleted before the merge. The person was told this together with the first question.
