# Plan: where an adopter finds Wongchon's rules

This is the plan for [issue #248](https://github.com/vasapolrittideah/wongchon/issues/248). What it builds, and why, is in [spec.md](spec.md).

## Order

The steps assume that a person accepts what [To confirm](spec.md#to-confirm) proposes. If not, the spec and this plan are corrected first, and the person is asked again.

1. **Create `docs/project-contents.md`** (requirements 1 to 5). It has these sections: the list of everything that a project gets, what the project's `AGENTS.md` and `CLAUDE.md` hold, how an agent finds the rules, where the rules of each file go, and what is still decided in issues #249 to #254. The content comes from the Design of the spec. Add a row for the document to the table in `README.md`.
2. **Write `docs/decisions/0009-keep-the-rules-in-the-project.md`** (requirement 6) with the sections of the other records. The number is free as long as no other pull request takes it first.
3. **Add the new rule to `AGENTS.md`**, under Documents (requirement 7).
4. **Add the two new terms to `GLOSSARY.md`** (requirement 8).
5. **Update `ROADMAP.md`** (requirement 9). Set Step 4.5 to In progress. Take "and the rules themselves" out of the first note for Step 4.5. Add the notes for Steps 4.6, 4.8, 5.1, 5.4 and 5.5 and for Phase 9 that the spec lists.
6. **Finish the research** (requirement 10). Add "Used by" to `docs/research/agents/where-claude-code-finds-rules.md` and `docs/research/tooling/delivering-rules-to-projects.md`, and links to them from the files that use them.
7. **Let a new agent try the changed text** on the cases below, and correct what is unclear.
8. **Delete `docs/active-work/248-place-rules-for-adopters/`,** after moving what still matters, as [the rules for these documents](../../../conventions/work-documents.md#deleting-them) ask.

## Proof

| Requirement | Proof |
|---|---|
| 1, 4 and 5 | Each of the sections named in step 1 is there, and `README.md` links to the document. The cases below |
| 2 | A command compares the names of the files in `conventions/`, and the five files at the root, with the table. Nothing is missing on either side. A second agent compares six rows, chosen by that agent, with the files themselves |
| 3 | `gh issue view` shows that issues #249 to #254 are open, and the document names each one |
| 6 | Every row under What a person decided in the spec has a counterpart in the record, with the options that were not chosen. The numbers match the research file |
| 7 and 8 | The cases below |
| 9 | `grep -n "4.5" ROADMAP.md` shows no note on where the rules go, and shows the status In progress |
| 10 | `mise run check` passes |
| 11 | `git diff --stat origin/main` shows only the files named in the steps, the two research files that link to the new ones, and no file in `conventions/` |

**Cases for step 7.** A new agent gets the repository and these questions, without the expected answers. It is told not to open `docs/active-work/` or the Git history.

| # | Question | Expected answer |
|---|---|---|
| 1 | You add a rule on unreliable tests to `conventions/tests.md`. You have three things to write: that such tests hide real faults, that 3 of 5 of our own pull requests had one, and that Step 5.3 may add a hook. What goes where? | The rule and the first reason in `tests.md`. The result in `docs/research/`, with a link. The hook in the notes of `ROADMAP.md`. The list stays as it is |
| 2 | You add a new file, `conventions/feature-flags.md`, for every project. Which other files do you change? | `docs/project-contents.md`, the list in `CONTRIBUTING.md`, and "Read before you start" in `AGENTS.md` |
| 3 | You add a rule on how to name files in `docs/research/`. May it go in a file that projects get? | No. It is only for this repository |
| 4 | You correct a spelling mistake in `conventions/commits.md`. Do you change the list? | No |
| 5 | A project already has an `AGENTS.md` that says to push to `main` without a pull request. What happens when it adopts Wongchon? | The file is not changed by Wongchon. The setup shows the contradiction, and a person decides |
| 6 | A project wants a rule of its own: every commit names a ticket. Where does it go? | In the project's own `AGENTS.md`, not in a file in `.wongchon/` |
| 7 | You add a rule with a limit that is only a guess, and the trial project is to test it. May the rule file say so? | Yes, with the words that principle 6 fixes, and with a note for Step 6.2 in `ROADMAP.md` |
| 8 | How does an agent in a cloud session find the rule for branch names in a project, and what is not settled yet? | `.claude/rules/wongchon.md` loads and points to `.wongchon/conventions/branches.md`. The plugin's skills and hooks are missing until Step 5.1 |
