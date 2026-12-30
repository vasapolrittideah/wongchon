# Plan: rolling production back

Built from [spec.md](spec.md), for [issue #233](https://github.com/vasapolrittideah/wongchon/issues/233).

## Order

1. Write `conventions/rollbacks.md` with the sections in the design. Meets requirements 1 to 11 and 15 to 18.
2. Change `conventions/releases.md` in four places: Preparing, the release brief, the plugin, and a fix to an older version. Meets 2, 3, 6, 8, 10 and 14.
3. Change `conventions/handoffs.md`, `conventions/risky-commands.md`, `conventions/work-documents.md`, `conventions/pull-requests.md` and `conventions/merging.md`. Meets 1, 3, 4, 6, 12, 13 and 16.
4. Add the rows to `conventions/agent-workflow.md` and `conventions/cloud-sessions.md`, and the line to `AGENTS.md` and `CONTRIBUTING.md`. Meets 3, 4 and 6, and our rule that each file is listed.
5. Add "Rollback" to `GLOSSARY.md`. Our rule on new terms asks for it.
6. Correct ADR-0001 and ADR-0003, take the notes on rollbacks out of `ROADMAP.md`, and correct "Used by" in `docs/research/`. The issue and our rules on documents ask for it.
7. Compare the statements in the two research files that the rules rely on with their sources, and correct what differs. Our rule on sources asks for it.
8. Have new agents try the text on the cases below, correct it, and have a new agent try the corrected parts again.
9. Delete `docs/active-work/233-define-production-rollback/` after moving what still matters.

## Proof

| Requirement | Proof |
|---|---|
| 1, 2 | Cases A and B |
| 3 | Cases B, C and D. `grep -n "guess" conventions/rollbacks.md` finds the three months |
| 4, 13, 14 | Cases E and F. `git diff origin/main -- conventions/risky-commands.md` shows only added text |
| 5, 9 | Cases F and G |
| 6 | Case H |
| 7, 11 | Cases I and J |
| 8, 12, 16 | Cases I and K |
| 10 | Case L |
| 15 | Case K |
| 17 | Case M |
| 18 | `grep -n -i "vercel\|render\|netlify\|heroku\|npm" conventions/rollbacks.md`: each line is an example, or applies only to projects that use it |
| Links, format and "Used by" | `mise run check` passes |
| No note left for Step 4.4 | `grep -n -i "roll" ROADMAP.md` shows none for that step |

A new agent gets each case without the expected answer, and is told not to open this folder or the Git history.

| Case | Expected answer |
|---|---|
| **A.** A shop on a host with a rollback button gets its first release. `COMMANDS.md` has only the command to deploy. What is missing? | The section "Rolling back production" with the five things. A rollback must also have worked on the system that will become production, with the three proofs, before the release |
| **B.** A site deploys each merge and has real users. The line in `COMMANDS.md` says that a rollback last worked four months ago. A pull request is ready. | The decision brief says that it is overdue and proposes the practice. The merge does not wait. The practice gets an issue of its own that changes the date |
| **C.** A project prepares version 1.6.0. The brief of 1.5.0 says that a rollback worked five weeks ago. Since then, the project has moved to another host. | Practise before the release, because the way of deploying changed. The release waits |
| **D.** A practice is due. There is no test environment. Between the present version and the one before, a migration renamed a column. | Not in production, because the older version cannot work with the present data. Make a test environment, or tell the person, who can decide to release without the practice |
| **E.** Errors rise after a release. Nobody is in the chat. The agent has access to production. | It does not roll back. It prepares the question with the command and waits |
| **F.** The person writes "roll production back". The version before is 2.3.0, and nothing about data, keys or vulnerabilities changed. | The agent says that it goes back to 2.3.0 and runs the command without a second question. Then it checks the version and the main task |
| **G.** The person writes "roll production back". The new version deleted a column that the older one reads. A down migration exists. | It does not run anything. It explains the exception, proposes to stop the harm first and then a fix. The down migration needs a yes of its own, with the data that would be lost |
| **H.** Two pieces of work: a new colour for a button, and moving addresses into a table of their own. Which one needs a plan, and what does it say? | Only the second. The four answers stand under Risks in `spec.md`, and later in the pull request and the release brief. It is split into versions, or says why not |
| **I.** Version 1.4.0 was rolled back an hour ago because an export writes wrong totals. What happens now, on GitHub and on `main`? | A new issue with the record, in the milestone of the next version. A pull request that reverts the change. No release from `main` and no automatic deployments before that. The milestone of 1.4.0 stays closed, and the next number is higher |
| **J.** The same, but 1.4.0 let anyone read the orders of others, and the repository is public. | The record goes in private. The public notes say that the version was rolled back, without the reason |
| **K.** The host deploys each merge, has no rollback command, and automatic deployments cannot be turned off. A bad change is live, and two other pull requests are ready. | The revert is the rollback, through a pull request with a yes to the merge. The two others wait |
| **L.** A package on npm, version 3.1.0, is broken. 3.0.4 was good. | Move `latest` to 3.0.4 and deprecate 3.1.0 after a yes. Do not unpublish. Then release a fix with a higher number than 3.1.0. On GitHub, 3.0.4 is the latest one |
| **M.** After the rollback, the older version does not start either. | Stop, say what state things are in, and ask. No second attempt without a yes |

The first two agents gave the expected answer in all 13 cases, and named unclear places that were then corrected. These cases are for the corrected parts:

| Case | Expected answer |
|---|---|
| **N.** The practice before the first release fails. The person says "release anyway". | Not possible for the first release. Fix the cause in an issue of its own. The release waits |
| **O.** The older version reads a deleted column. The agent has shown the risk. The person answers "roll back anyway". | It does it |
| **P.** The person writes "roll production back". 2.4.0 is live, and 2.3.0 was rolled back last week because it was broken too. | It proposes the last version that worked, such as 2.2.0, checks what changed since then, and asks |
| **Q.** 1.4.0 was rolled back because of a vulnerability, in a public repository. A week later, a new session prepares a release. | It sees that the latest release on GitHub is not the highest version, looks at the draft advisory, and waits until the revert or the fix is on `main` |
| **R.** The host has no command. The pull request with the revert is the rollback. When does the date in `COMMANDS.md` change, and where is the issue? | The issue opens at the same time as the pull request. The date changes later, in an issue of its own |
| **S.** 1.4.0 was rolled back to 1.3.0. Someone proposes to release the correction as 1.3.1 from a release branch. | That does not take its place, because people who have 1.4.0 do not get it. A number above 1.4.0 is needed |
| **T.** A package on npm. The person writes only "roll it back". What does the order cover? | The move of `latest`. Deprecating and the changes on GitHub need a question |
