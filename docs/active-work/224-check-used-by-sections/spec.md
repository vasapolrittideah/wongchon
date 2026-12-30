# Spec: check the "Used by" sections in `docs/research/`

For [issue #224](https://github.com/vasapolrittideah/wongchon/issues/224). The steps and the proof are in [plan.md](plan.md). All counts are from commit e574522.

`spec.md` and `plan.md`: approved by @vasapolrittideah on 2026-12-30.

## What a person decided

| Question | Chosen | Not chosen | Who and when |
|---|---|---|---|
| Which files does "Used by" have to list? | Every file outside `docs/research/` that links to the research file, including `ROADMAP.md` | Also the research files that link to it. Or the same as chosen, but without `ROADMAP.md` | @vasapolrittideah in chat, 2026-12-30 |
| Does the check refuse an entry whose file has no link back? | Yes, for a Markdown file outside `.github/`. It accepts one for any other file, which often cannot hold such a link. The author agent checks the 71 entries that this affects one by one, adds the link where the entry is right, and removes only an entry that is no longer true | Refuse it for every file, or accept it for every file | @vasapolrittideah in chat, 2026-12-30 |
| How exact is an entry? | It names the file, and for a note in `ROADMAP.md` also its step or phase. The section of another file may be named, but the check does not ask for it | Only the file. Or, for every file, the section with the link | @vasapolrittideah in chat, 2026-12-30 |
| Who writes the list? | People and agents write it, and the check only reports. Its message holds the finished link to paste | A command that writes the whole list, which would lose the explanations in 132 of the 188 lines. Or a command that only adds what is missing | @vasapolrittideah in chat, 2026-12-30 |

## What the agent filled in

The person was told the first three points together with the questions above.

- **If the check cannot read the step or phase of a note** in `ROADMAP.md` that links to a research file, it fails and does not pass the note over.
- **The message about an entry without a link back** says to add the link first, and to remove the entry only if the file no longer relies on the research.
- **Files in `docs/active-work/` do not count,** because they are deleted before the merge.
- **The rule stands in `AGENTS.md`,** where the sections of a research file are named already. A file of its own in `conventions/` was the other option. It would keep about 640 characters, which we guess is 160 tokens, out of every session, but the rule matters whenever someone links to research, which is when nobody would think of opening that file. What the check cannot find stands in `COMMANDS.md`.
- **The check runs in `mise run lint`,** next to the check for broken links, so `mise run check`, the hook before a push and CI all run it without a change to the workflow.
- **A link from a row in the tables of steps and phases in `ROADMAP.md` counts like a note,** so the entry names that step too. The entry "Phases 2 to 4" in `agents/ai-native-sdlc.md` becomes a list of the steps that hold the links.
- **The check treats a step that an entry names, and whose notes hold no link, like an entry without a link back.** Pull request #165 had such an entry.
- **A research file may list another research file.** The check does not ask for it, but such an entry needs a link back too, because it names a Markdown file. All four that exist have one.
- **A research file that nothing uses** keeps the section, with a sentence such as "No file uses this yet." in place of the list.
- **Only links in Markdown count.** A path in a comment of a settings file or a script does not. No such path exists today.

## Requirements

What must always be true:

1. Every Markdown file in `docs/research/` has exactly one section "Used by".
2. The section lists every Markdown file outside `docs/research/` and `docs/active-work/` that links to the research file, `.github/` included.
3. An entry is a link to the file. If the file is `ROADMAP.md`, the same list item names exactly the steps and phases whose notes or table rows link to the research file, such as "Step 4.5", "Phase 8" or "all steps".
4. A Markdown file outside `.github/` that is listed links to the research file. For a research file that is listed, a link in its own "Used by" section does not count.
5. A list item in the section holds at least one link to a file or folder of this repository.

How the check behaves:

6. `mise run check` fails when one of these is broken. It reports every problem in one run, and each one names the research file, what is missing or wrong and how to repair it. A missing entry comes with the finished link, and an entry without a link back with the order of repair described above.
7. It passes, without output, when nothing is broken.

What must not happen:

8. The check changes no file.
9. It does not pass when it could not check: when Git fails, when a file cannot be read, when it finds no research file, or when a list item in `ROADMAP.md` links to a research file and has no step or phase that the check can read.
10. No entry is removed only to make the check pass. The pull request names every entry that was removed, with the reason.

Existing behaviour that must not change:

11. The other parts of `mise run check` report the same as before. A rule in `conventions/` that gets a link keeps its meaning.

Edge cases:

12. A link in a code block, in inline code or in an HTML comment does not count. A link with an anchor counts as a link to the file, and so does one written with a reference, such as `[text][name]`.
13. `CLAUDE.md` is a symbolic link to `AGENTS.md` and does not count as a file of its own.
14. A file that is new and not yet added to Git counts. A file that Git ignores does not.

## Design

| Part | Change |
|---|---|
| `scripts/check_used_by.py` | New. It gets the list of files from `git ls-files`, reads the links with regular expressions and compares both directions. It uses only what comes with Python, as [COMMANDS.md](../../../COMMANDS.md#scripts) asks |
| `scripts/test_check_used_by.py` | New. The tests run on small made-up repositories |
| `mise.toml` | `lint` runs the script |
| `AGENTS.md` | The new rule, below |
| `COMMANDS.md` | Describes the check and what it cannot find |
| `REVIEW.md` | The review looks for what the check cannot find. The example for the search word "used by" fits that case |
| `ROADMAP.md` | The note on this check goes away, and the text around it fits the two checks that are left. The status of Step 4.7 and the "Current step" line stay |
| `docs/research/` | 9 missing entries, 3 entries with other steps than the notes, and the entries that are no longer true. `agents/recurring-mistakes.md` no longer names Step 4.7, because that note goes away |
| Files that the 71 entries name | A link to the research where the file relies on it |

**The rule in `AGENTS.md`,** as a new item under Documents, after the one that names the sections of a research file. The words "not a rule that relies on research without a link" become a link to the description in `COMMANDS.md`:

> "Used by" in a research file lists the files that rely on it, so that someone who corrects a fact finds them. Name each file outside `docs/research/` that links to it, and each one that relies on it but cannot hold a link, such as `biome.json`. Write the name as a link, and say what it uses the research for if the link does not show that. For a note in `ROADMAP.md`, name the step or phase too. Files in `docs/active-work/` do not count. A listed Markdown file outside `.github/` must link back. If it does not, look for the text there that relies on the research, and add the link to it. Remove the entry only if there is no such text, and never write some to keep an entry. `mise run check` finds what breaks this, but not a rule that relies on research without a link, so link to the research wherever you use it.

**What `COMMANDS.md` says that the check cannot find:** a file that relies on research without a link, an entry whose explanation is wrong, a missing entry for a file that is not Markdown, and an entry for a file that is not Markdown or is in `.github/` and no longer uses the research.

The first try by a new agent led to three clearer sentences here: on files that cannot hold a link, on the text that must exist before a link is added, and on what the check misses for files that are not Markdown. The agent had written a new sentence into a rule only to keep an entry whose rule was gone.

**How each of the 71 entries is decided:** read the place that the entry names and the research file. If the text there rests on something in the research, or was chosen because of it, add the link at that place, or in the "Why" that covers it. If not, remove the entry. When unsure, keep it and add the link.

## Risks

1. **A wrong alarm stops every pull request,** because CI needs this check to pass. The tests cover the ways in which this repository writes links, and the check has to pass on the whole repository. If it still goes wrong, a revert of the pull request takes the check away.
2. **Someone deletes a correct entry to make the check pass.** The message says to add the link first. The check cannot tell the two cases apart, so the review has to look at removed entries.
3. **The check passes although it no longer sees anything,** such as after a new way of writing notes in `ROADMAP.md`. Requirement 9 turns the cases that we know into failures. A new way of writing links that the regular expressions do not know stays unnoticed.
4. **An added link claims that a rule rests on research when it does not.** Each of the 71 entries is read before a link is added, and the reviewing agent gets the list.
5. **More upkeep.** In 21 of the last 40 merges before this work, such links changed, about three each time. Finishing a step also means correcting the entries that name its notes.

A revert puts everything back, because the work changes no data and no setting outside the repository.
