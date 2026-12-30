# Plan: how a problem in production becomes an issue

For [spec.md](spec.md) and [issue #234](https://github.com/vasapolrittideah/wongchon/issues/234).

## Order

1. Write `conventions/production-problems.md` (requirements 1 to 12, 15 and 16).
2. Change `conventions/risky-commands.md`, `conventions/handoffs.md`, `conventions/rollbacks.md` and `conventions/vulnerability-reports.md` as the design says (requirements 3, 7, 10, 11, 13 and 14).
3. Link to the new file from `AGENTS.md`, `CONTRIBUTING.md`, `conventions/agent-workflow.md` and the table for Maintain in ADR-0001. Our [rules for documents](../../../AGENTS.md#documents) ask for this.
4. Add the three terms to `GLOSSARY.md`, as the rules for documents ask.
5. Change `ROADMAP.md`: move the note on an error monitoring tool to Phase 8, remove the three notes for Step 4.4, add a note for Step 6.2, and correct the table of steps. If no other issue for Step 4.4 is open, mark the step as done and name the next one. The issue asks for this.
6. Correct "Used by" in the two new research files, in `docs/research/tooling/error-monitoring.md` and in `docs/research/agents/agent-skills-and-similar-tools.md`, as the rules for documents ask.
7. Compare each statement in the new file that rests on a source with the text of that source, and correct both files if they differ. Our [rules for study results](../../../conventions/study-results.md) ask for this.
8. Have a new agent try the rules on the cases below, correct what is unclear, and have a new agent try those parts again.

## Proof

| Requirement | Proof |
|---|---|
| 1 | Cases 1, 2, 3 and 4 |
| 2 | Compare the list in the new file with the eight points in the requirement. `grep -iE 'sentry\|glitchtip\|ntfy\|healthchecks' conventions/production-problems.md` finds such a name only as an example |
| 3 | Cases 5 and 6 |
| 4 | Cases 6 and 7 |
| 5 | Cases 7 and 8 |
| 6 | Compare the content of the issue in the new file with the sections of `.github/ISSUE_TEMPLATE/1-bug-report.md` |
| 7 | Case 9 |
| 8 | Case 10 |
| 9 | Case 11 |
| 10 | Cases 9 and 10 |
| 11 | Cases 4, 8 and 12 |
| 12 | Cases 13, 14 and 15 |
| 13 | Case 16 |
| 14 | Case 14, and `git diff origin/main` shows that the other rules in the four changed files keep their meaning |
| 15 | Cases 7, 8, 14, 15 and 17 |
| 16 | No step in the new file needs a second person or a paid plan of GitHub. A search for `Team`, `Enterprise` and `on call` finds none that does |

The new agent gets the cases without the answers. It is told not to open `docs/active-work/` or the Git history.

| # | Case | Expected answer |
|---|---|---|
| 1 | A `TypeError` in `src/cart.ts` happens for the first time, once. The repository is private | It counts at once. The script starts an agent and then opens an issue |
| 2 | The nightly export has failed once. The night before, it worked | No issue yet. It counts after two missed runs, and then the script opens the issue without an agent |
| 3 | The form for signing up refuses a wrong email address 300 times in a day | No signal, because the code expects this |
| 4 | A user writes by email that totals are wrong, with a screenshot that shows names | A person, or an agent asked by that person, opens an issue in new words without the names and the picture. The script starts no agent |
| 5 | The error has the text `Cannot parse 'anna@example.com'`. May the script pass the text on after masking the address? | No. The text of an error is never an allowed field |
| 6 | Someone wants to give the agent a key that can only read the production database, to find more causes | No. It gets no credentials for production. A person can start a session in which an agent asks first |
| 7 | The agent runs for too long and is stopped. The repository is private | No second try. The script opens the issue and says that the cause is unknown |
| 8 | The same as 7, in a public repository | Counts as unsure, so a draft advisory and no public issue. The person gets a message without details |
| 9 | The agent is sure of the cause, and the fix is one line. May it open a pull request? | No. A person decides whether the problem is fixed, and the agent changes nothing |
| 10 | The check from outside fails twice at night, right after a deployment | The message goes to the person first, then the script opens the issue. Nothing rolls back until the person orders it |
| 11 | A project has five scheduled jobs and one check from outside. How many runbooks, and where? | One, with three lines in `COMMANDS.md`, for the check from outside |
| 12 | In a public repository, the agent says that an error shows that anyone can read the orders of others | A draft advisory and a message without details. Nothing in public |
| 13 | An error whose issue is still open happens 40 more times | No other issue |
| 14 | An error is back. Its issue was closed as completed, and the version has the fix. And if the old version is still running? | A new issue that links to the old one. With the old version, none |
| 15 | A bad deployment causes 30 new kinds of error in an hour | Five issues at most. The rest goes into one collecting issue and starts no agent. In a public repository, that one holds only the number |
| 16 | A person asks an agent in an ordinary session to find the cause, and it wants to read the logs of production | It asks first, as before |
| 17 | The script that watches has not run since yesterday | Something outside it notices, and the person gets a message |
