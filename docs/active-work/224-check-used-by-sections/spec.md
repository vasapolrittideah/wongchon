# Spec: check the "Used by" sections in `docs/research/`

For [issue #224](https://github.com/vasapolrittideah/wongchon/issues/224). This file is not finished: Requirements, Design and Risks follow when nothing is left under To confirm. All counts are from commit e574522.

## To confirm

1. **Who writes the list?**
   - Evidence: 132 of the 188 lines in the sections say in words what the research is used for, which a command cannot know. The other 56 hold only links and file names.
   - Evidence on the work: in 21 of the last 40 merges before this work, the links that need an entry changed. Together, 59 were added and 9 removed, so about three in each of these 21 merges.
   - If the choice is wrong: the explanations are lost, or people keep doing by hand what a command could do.
   - Proposal: people and agents write it, and the check only reports. Its message holds the finished link to paste. No command changes the files.

## What a person decided

| Question | Chosen | Not chosen | Who and when |
|---|---|---|---|
| Which files does "Used by" have to list? | Every file outside `docs/research/` that links to the research file, including `ROADMAP.md` | Also the research files that link to it. Or the same as chosen, but without `ROADMAP.md` | @vasapolrittideah in chat, 2026-12-30 |
| Does the check refuse an entry whose file has no link back? | Yes, for a Markdown file outside `.github/`. It accepts one for any other file, which often cannot hold such a link. The author agent checks the 71 entries that this affects one by one, adds the link where the entry is right, and removes only an entry that is no longer true | Refuse it for every file, or accept it for every file | @vasapolrittideah in chat, 2026-12-30 |
| How exact is an entry? | It names the file, and for a note in `ROADMAP.md` also its step or phase. The section of another file may be named, but the check does not ask for it | Only the file. Or, for every file, the section with the link | @vasapolrittideah in chat, 2026-12-30 |

## What the agent filled in

- **If the check cannot read the step or phase of a note** in `ROADMAP.md` that links to a research file, it fails and does not pass the note over. The person was told this together with the third question.
- **The message about an entry without a link back** says to add the link first, and to remove the entry only if the file no longer relies on the research. The person was told this together with the second question.
- **Files in `docs/active-work/` do not count,** because they are deleted before the merge. The person was told this together with the first question.
