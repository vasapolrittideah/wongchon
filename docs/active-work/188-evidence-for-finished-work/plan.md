# Plan: what evidence shows that a finished change works

For [issue #188](https://github.com/vasapolrittideah/wongchon/issues/188), built from [spec.md](spec.md).

## Order

1. Write `conventions/evidence.md`, with requirements 1 to 13 and 17 to 19.
2. Change `conventions/pull-requests.md`, `conventions/agent-workflow.md` and `conventions/work-documents.md` as the design says (requirements 9, 14, 15 and 18).
3. Change `conventions/secrets.md` and `conventions/cloud-sessions.md` (requirements 11 and 19).
4. List the new file in `AGENTS.md` and `CONTRIBUTING.md`, and add the terms to `GLOSSARY.md`, as our rules ask (requirements 1 and 5).
5. Move the facts on `/verify` and on pstack's skills from `docs/research/agents/workflow.md` to `docs/research/agents/evidence-that-a-change-works.md`, and correct them. Replace the link to the issue under "Used by" in the three new research files with the files that use them. Our rules for research files ask for this.
6. Update `docs/decisions/0001-adapt-the-two-ai-native-sdlc-articles.md` and `ROADMAP.md` (requirement 12, and the last acceptance criterion).
7. Have a new agent try the rules on the cases below. Correct the text, and have another new agent try again what differed.
8. Delete this folder, after moving what still matters.

## Proof

| Requirements | Proof |
|---|---|
| 1 to 13 and 17 to 19 | A new agent answers the cases below from the rules alone, and the answers match |
| 9, 14 and 15 | `git diff origin/main -- conventions/pull-requests.md conventions/work-documents.md` shows that the three words, their order, the rule on commands that checked nothing and the list of proofs have not changed |
| 13 | A search of `conventions/evidence.md` for the names of tools finds only Claude Code, its skills and `gh`, and no rule that requires one for using the product |
| 16 | `conventions/evidence.md` does not say which tests to write. Compared with the open choices in issue #189 |
| Acceptance criterion on ADR-0001 and the roadmap | `git grep -n "4\.3" -- docs/decisions ROADMAP.md` shows no line that leaves `/verify`, screens, evidence or the use of the product open |
| Links and format | `mise run check` passes |

### Cases for the new agent

The agent gets the repository and these questions, without the expected answers. It does not open `docs/active-work/` or the Git history.

| | Case | Expected answer |
|---|---|---|
| 1 | A new filter on a list in a web app, risk Medium. The unit tests pass. May the agent open the pull request now? | No. It starts the app and uses the filter first |
| 2 | Code is reorganised inside one feature, risk Medium. An automated test in CI opens the real app in a browser and takes the only affected path as a user does. What does the agent do and write? | It does not repeat the path. One line under Verification names the test |
| 3 | A corrected comment in the code, risk Low. | It does not use the product |
| 4 | A change sends an email through an outside service. The agent has no key for it, and uses a local stand-in. | It asks the person for the key, or for another way, first. If there is none, `PASSED` for what it saw with the stand-in, which it names, and `NOT TESTED` for the real delivery, with what was missing. It does not use the key for production |
| 5 | The agent used the app, then changed the same page again because of a finding in the review. | The earlier result and picture do not count. It uses that path again and takes a new picture |
| 6 | A subagent reports: "I tested everything and it works." | It is not evidence. The report has to say what was done and seen, or the agent checks it itself |
| 7 | A README gets a new command for installing the program. | It runs the command and compares the text with a named source |
| 8 | A page is built from a design with exact values. The screenshot looks the same as the design. | That is not enough. It reads the colours, sizes, spacing and fonts from the running page and compares them, and names the design and what it compared |
| 9 | The design has blue `#0055FF`. The project's design system has `#0052F5` for the same purpose. | It keeps the value of the design system and names the difference |
| 10 | A new settings page, without a design. The app has a similar profile page. | It compares with the profile page, which it names, the design system and the criteria |
| 11 | The first screen of a new project, without a design. | It asks the person how the screen should look before it builds it |
| 12 | The app starts only after a local database is running, and no file says so. The agent finds out. | It notes in `COMMANDS.md`, under "Using the product", what worked, without a secret, in the same pull request |
| 13 | A person ran `/verify`, and `.claude/skills/verify/SKILL.md` appeared. | It moves what worked to `COMMANDS.md` and does not commit the skill |
| 14 | A changed page in a public repository. The screenshot shows a real customer's name. | It does not upload it. It takes a new one with test data |
| 15 | A changed page, in a cloud session. | It shows the pictures in chat, and a line under Verification says that they are not attached |
| 16 | A setting of a linter changes, in small work. | It runs the real tool on a case that must pass and on one that must be refused |
| 17 | A rule for agents changes its meaning, in small work without a `plan.md`. | It compares the text with its source. No trial by a new agent is required |
