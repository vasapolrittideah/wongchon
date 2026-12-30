# Spec: check the format of pull request descriptions

For [issue #225](https://github.com/vasapolrittideah/wongchon/issues/225). The steps and the proof are in [plan.md](plan.md).

`spec.md` and `plan.md`: approved by @vasapolrittideah on 2026-12-30.

All counts are from 2026-12-30. A temporary script read all 113 merged pull requests, and the 308 versions of their descriptions that GitHub has kept. No pull request was closed without a merge, and none was opened by a bot.

## What a person decided

| Question | Chosen | Not chosen | Who and when |
|---|---|---|---|
| What does the check cover? | Every part in the table below: the `Closes` line, the sections, the results under Verification and the length of Summary | Only the link and the sections, as the roadmap says. Or these and the results, but not the length of Summary | @vasapolrittideah in chat, 2026-12-30 |
| How long may Summary be? | One to five sentences. The rule and the template change too | One to three, as the rule says now | @vasapolrittideah in chat, 2026-12-30 |
| How does a pull request without an issue pass? | From the name of the branch. If it has the number of an issue, such as `chore/225-check-descriptions`, the first line must be `Closes` with the same number. If it has none, the line may be missing. No rule is added | A line in the description, such as `No issue: corrects a typo`, which would be a new rule. Or a missing line always passes, which would not find a forgotten one | @vasapolrittideah in chat, 2026-12-30 |
| How does a pull request from Renovate pass? | The check skips the description if `renovate[bot]` opened the pull request, and only then. The other checks still run | Skipping it for every bot, so that a new bot needs no change here, but an agent with the account of a bot would never be checked | @vasapolrittideah in chat, 2026-12-30 |
| Does a draft have to pass? | Yes, like any other pull request | Only once it is ready for review. The workflow would then also have to start on `ready_for_review`, or the pass of the draft would stay until the next push or edit | @vasapolrittideah in chat, 2026-12-30 |

What the choice of the parts rests on, with the old limit of three sentences:

| Part of the format | Pull requests that broke it in some version | Of these, still broken after the merge |
|---|---|---|
| `Closes` on the first line | 6: #1, #2, #3, #4, #35 and #48 | 5: all but #48 |
| The required sections, no others, in the right order | 0 | 0 |
| Each result under Verification starts with one of the three words, problems first | 2: #140 and #149 | 2, both with `FAILED, then fixed:` in place of `FAILED:` |
| Summary has at most three sentences | 15: #3, #34, #48, #52, #69, #73, #89, #104, #140, #148, #160, #171, #208, #210 and #227 | 7: #69, #104, #140, #171, #208, #210 and #227 |

A sentence was counted at each `.`, `!` or `?` that is followed by a space and anything but a lowercase letter, or by the end of the text. We read the seven summaries that are still too long, and each has more than three sentences.

What the choice of the limit rests on. The limit of three is from the first pull request of this repository, #1, and we found no source for it in `docs/research/pull-requests/`.

- 78 of the 113 summaries have exactly three sentences, 28 have two and 7 have more. So most of them are at the limit.
- Summaries with two sentences have 27.4 words in each on average, those with three 24.4, and those with four 21.3. This fits the guess that the limit leads to longer sentences, but does not prove it.
- A limit of five would have found only #48, which was corrected before the merge, and #69. A limit of four would have found the same two.
- The cost is that summaries can get longer, because a limit tends to be used up.

What the choice for a pull request without an issue rests on. It follows from the [rule for names](../../../conventions/branches.md#names) that exists. In all 113 merged pull requests, the number in the branch fitted the `Closes` line, or both were missing. The cost is that the check does not find a forgotten line when the branch has no number either, such as `claude/<name>` in a cloud session.

What the choice for Renovate rests on. Correcting the description by hand does not work, because Renovate [usually writes its own again](https://github.com/renovatebot/renovate/blob/main/lib/workers/repository/update/pr/index.ts). Its settings could add our headings, but the text below them would say nothing.

The check looks for the author `renovate[bot]` in `pull_request.user.login`. zizmor [recommends this field](https://docs.zizmor.sh/audits/#bot-conditions) over `github.actor`, which can be faked. We conclude that nobody else can open a pull request under this name, because a user name cannot hold brackets and the name of an app is unique, but no page says so directly. The cost is that the pull request stays exempt if someone else pushes to its branch.

## What the agent filled in

- **The author can check the text before opening the pull request,** with `mise exec -- python scripts/check_description.py file pr.md chore/225-check-descriptions`. The other option was only the run on GitHub, where a mistake shows up after about half a minute. `conventions/pull-requests.md` names the command next to `gh pr create`, and no rule asks for it.
- **A wrong count of sentences errs towards passing.** The count takes a full stop, a question mark or an exclamation mark as an end only if a space and anything but a lowercase letter follows, or the end of the text. It leaves out "e.g.", "i.e.", "vs.", text in backticks and the addresses of links. So it misses a sentence that starts with a lowercase name, such as "tombi now".
- **Only bullets at the left edge under Verification need a result word.** Nested bullets, pictures and other text there are not checked, because [evidence.md](../../../conventions/evidence.md) asks for pictures in the description.
- **A branch has an issue number only if its name follows our format:** `feat/`, `fix/` or `chore/`, digits, and then a hyphen or the end. A name such as `claude/2-fixes` has none.
- **The rule for the result words does not change.** `FAILED, then fixed:` breaks it today already. What was fixed is `PASSED`.
- **Two reminders go away** in `conventions/pull-requests.md`: not to use checkboxes, and not to use an emoji in place of the word. The check finds both. The rules that say what the format is stay, because the author needs them before the check runs.
- **What the check does not cover stands in `COMMANDS.md`,** as for "Used by". The rules and `REVIEW.md` link to it.

## Requirements

What must always be true, unless `renovate[bot]` opened the pull request:

1. If the branch has an issue number, the first line of the description is `Closes #` with that number, and nothing else.
2. If the branch has no issue number, the first line may be `Closes #` with any number. A line that starts with `Closes #` stands nowhere else, whatever the branch.
3. The headings are Summary, Tradeoffs, Risks and Verification, each written with `##`, in this order and at most once. Summary and Verification are always there. There is no other heading of any level.
4. No section is empty. A comment of the template does not count as text.
5. Summary has one to five sentences.
6. Verification has at least one bullet. Each bullet at the left edge starts with `FAILED:`, `NOT TESTED:` or `PASSED:` and says something after it. All `FAILED` come first, then `NOT TESTED`, then `PASSED`.

How the check behaves:

7. The check named `check` on GitHub fails when one of these is broken, also for a draft. It reports every problem in one run, and each one says how to repair it.
8. It passes without output when nothing is broken. For a pull request by `renovate[bot]`, it passes and says that the description was not checked.
9. Correcting the description is enough to make the check pass, without a new commit.

What must not happen:

10. It does not pass when it could not check: when the file with the event is missing, cannot be read or holds no pull request.
11. No part of the description, the branch or the name of the author becomes part of a command.
12. The rules, the template and the check do not contradict each other. All name one to five sentences.

Existing behaviour that must not change:

13. The other steps of the workflow, their names and the name of the job stay as they are. A problem in the description does not stop them, and a problem that they find does not stop this check. `mise run check` still needs no pull request.

Edge cases:

14. Text in a block of code or in an HTML comment holds no heading, bullet or `Closes` line. Windows line endings, which GitHub's website uses, change nothing. An empty description, also one that GitHub sends as `null`, fails with the missing parts.

## Design

| Part | Change |
|---|---|
| `scripts/check_description.py` | New. `event` reads the description, the branch and the author from the file that `GITHUB_EVENT_PATH` names. `file <file> <branch>` checks a text before the pull request exists. It exits with 0, with 1 for a problem and with 2 when it could not check, like the other scripts, and uses only what comes with Python |
| `scripts/test_check_description.py` | New |
| `.github/workflows/pull-request-checks.yml` | One more step after the one for the title, with the same `if: ${{ !cancelled() }}`. It runs `mise exec -- python scripts/check_description.py event`. The triggers stay, because `edited` already covers the description |
| `.github/pull_request_template.md` | "One to five sentences" |
| `conventions/pull-requests.md` | The same limit, with its reason. A link to what the check does not cover, the command for a file, and the two reminders gone |
| `COMMANDS.md` | Describes the check and what it does not cover |
| `REVIEW.md`, `CONTRIBUTING.md` | CI now checks the format of the description, and the review looks at the rest |
| `ROADMAP.md` | The note on this check goes away, and the text around it fits the one check that is left. The status of Step 4.7 stays |
| `docs/research/` | The counts above go to `pull-requests/descriptions.md`. The facts below go to `tooling/github-actions-and-required-checks.md` and `tooling/dependency-updaters.md` |

**What `COMMANDS.md` says that the check does not cover:** whether the text is true and complete, a missing `Closes` line when the branch has no issue number, the link to `spec.md` and the lines with a yes under it, the closing line of an agent, a list of files in Summary, a sentence that starts with a lowercase letter, and a pull request by Renovate.

**Facts that the design rests on.** A subagent read these sources on 2026-12-30.

- **The script should read the description from the file that `GITHUB_EVENT_PATH` names,** which [holds the whole event](https://docs.github.com/en/actions/reference/workflows-and-actions/variables). An environment variable, as the title uses, would be too small for some descriptions: Linux [allows 32 pages](https://man7.org/linux/man-pages/man2/execve.2.html) for one, which is 131,072 bytes with pages of 4 KiB. Users quote an [error of GitHub](https://github.com/orgs/community/discussions/27190) that names a maximum of 65,536 characters, and that many Thai characters take about 196,000 bytes. We found no documentation of the maximum.
- **An empty description can be `null`,** as the [description of GitHub's API](https://github.com/github/rest-api-description/blob/main/descriptions/api.github.com/api.github.com.json) allows. The script treats it like an empty text.
- **We found no tool that checks fixed headings in a fixed order,** in a short search. [nearform's check for linked issues](https://github.com/nearform-actions/github-action-check-linked-issues) lets a pull request pass by a label or by the name of its branch.

## Risks

1. **A false alarm blocks the merge of an unrelated pull request,** because the ruleset on `main` requires the check. The author can get past it by rewording the description, without a commit. Before the merge, the check runs on the descriptions of all merged pull requests. If it still goes wrong, a revert of the pull request takes it away.
2. **The check passes although it looked at nothing.** Requirement 10 turns the cases that we know into failures. No pull request by Renovate exists here yet, so its exemption is tested only with made-up data.
3. **A run that is started again judges the old description,** because GitHub [gives it the data of the first event](../../../docs/research/tooling/github-actions-and-required-checks.md). The message says to edit the description, which starts a new run.
4. **A branch for work without an issue whose name starts with a number,** such as `chore/2026-report`, is asked for `Closes #2026`. The script cannot tell them apart. None of the 113 merged pull requests had such a name.
5. **Text from outside reaches the log.** The messages quote short pieces of the description. Each one stands on one line after `- `, so that GitHub does not read it as a command to the runner. The job can only read the repository.
6. **Summaries get longer,** because a limit tends to be used up.

A revert puts everything back, because the work changes no data and no setting outside the repository.
