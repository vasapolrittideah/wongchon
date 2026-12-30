# Spec: check the format of pull request descriptions

For [issue #225](https://github.com/vasapolrittideah/wongchon/issues/225). This is a draft: the requirements and the design follow once the points below are settled.

All counts are from 2026-12-30. A temporary script read all 113 merged pull requests, and the 308 versions of their descriptions that GitHub has kept. No pull request was closed without a merge, and none was opened by a bot.

## What a person decided

| Question | Chosen | Not chosen | Who and when |
|---|---|---|---|
| What does the check cover? | Every part in the table below: the `Closes` line, the sections, the results under Verification and the length of Summary | Only the link and the sections, as the roadmap says. Or these and the results, but not the length of Summary | @vasapolrittideah in chat, 2026-12-30 |
| How long may Summary be? | One to five sentences. The rule and the template change too | One to three, as the rule says now | @vasapolrittideah in chat, 2026-12-30 |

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

## To confirm

A person settles these one at a time, in this order.

### 1. How does a pull request without an issue pass?

- **From the name of the branch.** A branch such as `chore/225-check-descriptions` needs exactly `Closes #225`. A branch without a number needs no such line. This follows from the [rule for names](../../../conventions/branches.md#names) that exists, and the number in the branch fitted the `Closes` line, or both were missing, in all 113 merged pull requests. It does not find a line that is missing when the branch has no number either, such as `claude/<name>` in a cloud session.
- **A line in the description,** such as `No issue: corrects a typo`. This finds every missing line, but adds a rule.
- **A missing line always passes.** This finds only a line in the wrong place or without a number.

Proposed: the name of the branch.

### 2. How does a pull request from Renovate pass?

- **The check skips the description if Renovate opened the pull request.**
- **It skips it for every bot.**

Proposed: only Renovate, so that another bot is a choice that someone makes.

### 3. Does a draft have to pass?

- **Yes, like any other.** The check needs no further rule, and the author can write `NOT TESTED` for what is not done.
- **No, only once it is ready for review.** The workflow then also has to start when a draft becomes ready.

Proposed: yes.
