# Plan: the steps from a request for a release to a published version

Built from [spec.md](spec.md), for [issue #231](https://github.com/vasapolrittideah/wongchon/issues/231). "R" and a number is a requirement there.

## Order

1. **Finish the research.** Compare the statements in `docs/research/version-control/releases-and-release-notes.md` and `docs/research/agents/claude-code-plugin-dependencies-and-updates.md` that nobody has compared yet with their sources: Cargo, PyPI, Thoughtworks, dotprompt, dplyr, diffpy, Anthropic's directory and the Kubernetes rules for notes. Correct or remove what does not fit. (Our rule on sources.)
2. **Write `conventions/releases.md`** with the parts that the design names. (R1 to R7, R9 to R15 and R17 to R23.)
3. **Move the rules out of `CONTRIBUTING.md`,** add its row there, remove "Not decided yet", and point every link to the old section at the new file: in `conventions/handoffs.md`, `conventions/cloud-sessions.md`, `conventions/milestones.md`, `conventions/branches.md`, `conventions/version-numbers.md` and ADR-0003. (R1, R16.)
4. **Change the rules that the new file touches:** `conventions/issues.md`, `conventions/branches.md`, `conventions/pull-requests.md`, `.github/pull_request_template.md`, `conventions/merging.md`, `conventions/milestones.md`, `conventions/handoffs.md`, `conventions/version-numbers.md`, `conventions/vulnerability-reports.md`, `conventions/risky-commands.md` and `conventions/cloud-sessions.md`. (R4, R6, R8 to R11, R16, R17, R21 and R22.)
5. **Change `AGENTS.md` and the table in `conventions/agent-workflow.md`.** (R1 to R5.)
6. **Write ADR-0007 and correct ADR-0006.** (Our rule on decision records.)
7. **Update `GLOSSARY.md`, `ROADMAP.md` and "Used by"** in the research files. (Our rules on documents, and the last two criteria of the issue.)
8. **Try the rules with a new agent** on the cases below. Correct the text where an answer differs or something is unclear, and have a new agent try that part again. (Our rule on changed rules.)
9. **Add the three conditions to issue #232.** (The design.)
10. **Move what still matters out of `spec.md`** and delete the folder. (Our rule on deleting documents.)

## Proof

- **R1 to R23:** the cases below for the requirements that they name. For the others, a comparison of each requirement with the line in `conventions/releases.md` or the linked file that states it.
- **R16:** `git diff origin/main` on `conventions/version-numbers.md`, `conventions/milestones.md` and `conventions/merging.md` changes only links, the word "published" and what the design names.
- **No old text is left:** a search for `releases-and-fixes-to-old-versions`, `not-decided-yet`, `only permanent branch` and `only three exceptions` finds nothing outside `docs/active-work/`.
- **Links, "Used by" and format:** `mise run check` passes.
- **Not provable now:** that the steps work in a real release. This repository has none before Phase 7, so the pull request says `NOT TESTED`.

The new agent gets these cases without the answers. It may not open `docs/active-work/` or the Git history.

| | Case | Expected answer |
|---|---|---|
| 1 | A person writes "release it" in the session that has just merged issue 42. The project is an npm package | Offer a new session and do not release here. There, open no issue, prepare the pull request, and show the brief before anything is merged (R2, R3, R9) |
| 2 | The brief was shown. The person merges the pull request on GitHub and writes nothing | That is no yes to the release. Ask before the tag (R11) |
| 3 | Yes to 1.3.0, merged. Before the tag, another pull request reaches `main` | Check the five conditions on the commit of the merge, and tag that commit. The other work goes into the next version (R5, R20) |
| 4 | Before the merge, `main` moves and brings a new feature into the version | Update the branch, the number if needed, the notes and the brief, and ask again (R4, R20) |
| 5 | The tag `v1.3.0` is pushed. `npm publish` fails because the registry asks for a second factor | Stop and report. The agent never types it. The person does that step or answers how to go on. The tag stays (R12, R15, R19) |
| 6 | `mise run check` fails on the commit of the merge, before the tag | No tag. Stop, say that the merge is done and nothing is published, and ask. The fix goes through `main` (R5, R19) |
| 7 | A plugin at 1.2.0 with a marketplace of its own. The merge that raises `version` to 1.3.0 and both tags are done | Not published yet. Move `stable` to the commit of the tag, install the plugin in an empty settings folder, see 1.3.0, then make the release on GitHub and close the milestone (R6, R7, R10) |
| 8 | 2.0.0 is out. The person wants a fix in 1.4.2, for a plugin | Say first that most people will not get it. Fix `main` first. Make a release branch from `v1.4.2`, open one pull request to it with the fix, the number 1.4.3 and the notes, and show the brief. Do not mark it as Latest and do not move `stable` (R13, R23) |
| 9 | 1.4.2 is the newest release, and `main` has unfinished work. An urgent fix goes out as 1.4.3 from a release branch | 1.4.3 is the highest number, so it gets Latest and `latest`, and `stable` moves (R13) |
| 10 | After case 9, 1.5.0 is released from `main`, and a plain push of `stable` is refused | Expected, because 1.4.3 is not on `main`. Use the command with `--force-with-lease` and the old commit (R10) |
| 11 | The release holds a vulnerability that was fixed in private. The repository is public | The comment and the notes do not mention it. The maintainer hears of it in chat. Once the version is published, ask separately before publishing the advisory, then add the link to the notes (R14, R17) |
| 12 | The version waits for a review in Anthropic's directory, and the session ends | Say that it is not published. The milestone stays open and the comment says what is done. A later session checks, needs no new yes for that, and closes the milestone when people can get it (R6, R21) |
| 13 | A cloud session is asked for a release | Prepare the pull request, stop, and say that an agent on a computer has to show the brief and go on (R22) |
| 14 | A website that deploys each merge has no versions. The person asks what this file means for it | Nothing in it applies (R16) |
| 15 | A pull request removes a command-line option | The title has `!`, and the last sentence of Summary says what users have to do (R8) |
| 16 | A version holds only refactoring and updated dependencies | It still has notes, with one line that says so (R7) |
