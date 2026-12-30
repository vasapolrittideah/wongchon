# Spec: check the format of pull request descriptions

For [issue #225](https://github.com/vasapolrittideah/wongchon/issues/225). This is a draft: the requirements and the design follow once the points below are settled.

All counts are from 2026-12-30. A temporary script read all 113 merged pull requests, and the 308 versions of their descriptions that GitHub has kept. No pull request was closed without a merge, and none was opened by a bot.

## What a person decided

| Question | Chosen | Not chosen | Who and when |
|---|---|---|---|
| What does the check cover? | Every part in the table below: the `Closes` line, the sections, the results under Verification and the length of Summary | Only the link and the sections, as the roadmap says. Or these and the results, but not the length of Summary | @vasapolrittideah in chat, 2026-12-30 |
| How long may Summary be? | One to five sentences. The rule and the template change too | One to three, as the rule says now | @vasapolrittideah in chat, 2026-12-30 |
| How does a pull request without an issue pass? | From the name of the branch. If it has the number of an issue, such as `chore/225-check-descriptions`, the first line must be `Closes` with the same number. If it has none, the line may be missing. No rule is added | A line in the description, such as `No issue: corrects a typo`, which would be a new rule. Or a missing line always passes, which would not find a forgotten one | @vasapolrittideah in chat, 2026-12-30 |
| How does a pull request from Renovate pass? | The check skips the description if `renovate[bot]` opened the pull request, and only then. The other checks still run | Skipping it for every bot, so that a new bot needs no change here, but an agent with the account of a bot would never be checked | @vasapolrittideah in chat, 2026-12-30 |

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

## To confirm

### Does a draft have to pass?

- **Yes, like any other.** The check needs no further rule, and the author can write `NOT TESTED` for what is not done.
- **No, only once it is ready for review.** The workflow then also has to start on `ready_for_review`, or the pass of the draft would stay until the next push or edit.

Proposed: yes.

## Facts for the design

A subagent read these sources on 2026-12-30.

- **The script should read the description from the file that `GITHUB_EVENT_PATH` names,** which [holds the whole event](https://docs.github.com/en/actions/reference/workflows-and-actions/variables). An environment variable, as the title uses, would be too small for some descriptions: Linux [allows 32 pages](https://man7.org/linux/man-pages/man2/execve.2.html) for one, which is 131,072 bytes with pages of 4 KiB. Users quote an [error of GitHub](https://github.com/orgs/community/discussions/27190) that names a maximum of 65,536 characters, and that many Thai characters take about 196,000 bytes. We found no documentation of the maximum.
- **An empty description can be `null`,** as the [description of GitHub's API](https://github.com/github/rest-api-description/blob/main/descriptions/api.github.com/api.github.com.json) allows. The script treats it like an empty text.
- **We found no tool that checks fixed headings in a fixed order,** in a short search. [nearform's check for linked issues](https://github.com/nearform-actions/github-action-check-linked-issues) lets a pull request pass by a label or by the name of its branch.
