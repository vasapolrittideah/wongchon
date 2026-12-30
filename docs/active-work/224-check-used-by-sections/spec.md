# Spec: check the "Used by" sections in `docs/research/`

For [issue #224](https://github.com/vasapolrittideah/wongchon/issues/224). This file is not finished: Requirements, Design and Risks follow when nothing is left under To confirm. All counts are from commit e574522.

## To confirm

1. **How exact is an entry?**
   - Evidence: `ROADMAP.md` has about 44,000 characters and no heading for each note. The findings in #140 and #165 were about the step or phase of a note there, while the file itself was listed. Of the 27 research files that `ROADMAP.md` links to and that list it, 24 name the same steps as the notes with the link, and 3 differ.
   - Evidence on other files: in 21 cases, the entry names the section with the rule, while the link stands in another section, such as a "Why" at the end that covers the whole file. A check on sections would call these wrong.
   - If the choice is wrong: a reader has to search a long file, or the check demands more upkeep than it is worth.
   - Proposal: name the file, and for a note in `ROADMAP.md` also its step or phase. Naming the section of another file stays free.
2. **Who writes the list?**
   - Evidence: only 28 of the 188 entries are a bare link. The others also say what the research is used for, which a command cannot know.
   - If the choice is wrong: the explanations are lost, or people keep doing by hand what a command could do.
   - Proposal: not written yet.

## What a person decided

| Question | Chosen | Not chosen | Who and when |
|---|---|---|---|
| Which files does "Used by" have to list? | Every file outside `docs/research/` that links to the research file, including `ROADMAP.md` | Also the research files that link to it. Or the same as chosen, but without `ROADMAP.md` | @vasapolrittideah in chat, 2026-12-30 |
| Does the check refuse an entry whose file has no link back? | Yes, for a Markdown file outside `.github/`. It accepts one for any other file, which often cannot hold such a link. The author agent checks the 71 entries that this affects one by one, adds the link where the entry is right, and removes only an entry that is no longer true | Refuse it for every file, or accept it for every file | @vasapolrittideah in chat, 2026-12-30 |

## What the agent filled in

- **The message about an entry without a link back** says to add the link first, and to remove the entry only if the file no longer relies on the research. The person was told this together with the second question.
- **Files in `docs/active-work/` do not count,** because they are deleted before the merge. The person was told this together with the first question.
