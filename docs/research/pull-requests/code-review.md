# Code review

How humans and agents review a pull request: what an agent's review finds, what repeating it or splitting it by role adds and costs, what the human reads, how comments are written, who checks a fix and when the checking ends, what an author agent can find by itself before a review or when `main` moves, what `/code-review` in Claude Code does, and which tools read `REVIEW.md`. It also covers how one team matches human approval to risk, who merges, and what new commits do to an approval.

## What the sources say

**One human**

- On GitHub, authors cannot approve their own pull request. An agent that uses a person's account makes that person the author.
- In a study of 25,264 agent pull requests, the most common pattern was one developer who both reviewed and merged.

**An agent reviews first**

- Ten models judged code less accurately when it appeared as their own earlier output. The authors advise moving the review to a new context.
- Anthropic advises a reviewer that has not seen the author's conversation, and says a reviewer asked for problems will always find something. For security findings, it advises trying to disprove each one.
- In a 1,000-task benchmark, humans caught about 50% of defects, the best agent 71.9%, and both together 82.1%.
- With older tools, 0.9% to 19.2% of AI comments led to a change, against about 60% of human comments.
- In an experiment with 29 people, reading an AI review first did not find more serious problems or save time. It drew attention to the lines it flagged.

**Several reviews of the same change**

- Anthropic says that the same input can give different output, even at temperature 0.
- In a study that scanned the same code ten times with one model, each run reported 125 to 147 findings. Together they reported 243, of which 56 appeared in all ten runs and 55 in only one. Three runs found 75.8% of the 243 on average, and five found 85.7%.
- In a benchmark of 1,000 pull requests, merging ten reviews by the same model found 30.44% of the known problems, more than twice the share that one review found. The gains became smaller after five, while the cost kept growing at the same rate.
- GitHub saw smaller gains after the third run of the same model. Mixing two models found 66.2% of critical bugs instead of 61.3% at the same cost.
- More reviewers can add noise. In one study, going from one to three raised the key bugs found from 8.89% to 13.33%, and the false alarm rate from 86.15% to 96.74%. With a step that checks each finding, the three found 11.11%, with a false alarm rate of 90.11%.
- GitHub shows with an example that asking for more votes removes false findings, but can drop a real one. In its experiments, an agent that checks each finding gave better results than voting, at a higher cost.
- pstack's `interrogate` skill keeps every finding that a run proves, whichever reviewer found it, and drops the rest. More on checking a finding by a run or by reading is in [pull-requests/checking-findings-before-posting.md](checking-findings-before-posting.md).
- When Claude Code reviews a pull request again by itself, such as after a push, it focuses on what changed. It counts findings on unchanged code but does not post them. A person can ask for a full review instead.
- An article about a talk by Lauren Tan, who created pstack, says that the team looks for a check or an API change for each recurring correction, so that reviewers have less to look for.

**Reviewers split by role**

How tools do it, according to the companies that make them:

- Claude Code's `code-review` plugin starts four agents: two check the rules in `CLAUDE.md`, and two look for bugs. Security is part of what one of the bug agents looks for. Other agents then check the bugs that were found, and each problem gets one comment.
- Claude Code's `pr-review-toolkit` plugin always runs a general reviewer. It adds others when the change needs them, such as one for tests when test files changed.
- Cloudflare starts more agents for larger changes: one general reviewer for up to 10 lines, and all its specialists, including security, for more than 100 lines or any file that looks related to security. A coordinator keeps one copy of a problem that two agents found. In its first 30 days, a review cost $1.19 on average, from $0.20 for the smallest changes to $1.68 for a full review.

What was measured:

- One study compared agents split by role with one agent on 328 Java changes, in two pairs. In the first, one agent with the instructions of all 18 roles wrote more accurate comments than 18 agents, 55.8% against 48.6%. In the second, the split agents wrote more accurate comments, 74.9% against 63.6%, but fewer valid ones, 79.6% against 97.8%. They used about 29 and 10 times the tokens.
- Another study split the check of 300 code changes into correctness, security, performance and style. The four agents did not judge measurably better than one general agent with the same model. Three runs of the general agent did about as well as the four. The agents mostly noticed the same bugs, although each was told to look only at its own role.
- Kodus, which sells a review tool, ran nine specialists beside its general agent on 30 pull requests with 250 known bugs. On average over 21 models, the share of bugs found rose by 8.7 points, the share of comments that matched a known bug fell by 10 points, and the cost was about 2.4 times as high.
- On 265 changes that added a security flaw, Anthropic's "Defending Code reference harness" found 7.7 points more flaws than the same model reviewing directly, at about ten times the median cost. It is another tool than `/security-review`. The direct review was also told to look for security failures, so this does not show what a general review finds. The harness did not finish five of the changes, and those are left out. OpenAI's Codex Security found 8.3 points fewer. Each was run with only one model. More on security reviews is in [security/reviews-of-changes.md](../security/reviews-of-changes.md).
- In a study of a security reviewer on 144 commits, adding security rules and a list of known kinds of flaws raised the share of fully correct comments from 7.3% to 17.5%. The reviewer had one agent that detects flaws and one that checks them. The paper does not say whether the version without that knowledge already had both roles, so it does not show how much the roles added.

**What the human reads**

- Google asks reviewers to understand every line they are assigned, starting with whether the change should exist, then the main parts.
- The AI-native SDLC playbook moves humans to judging intent and risk.

**Human approval matched to risk**

Two articles from Anthropic, from October and December 2026, describe how the Claude Code team does this:

- In October there were three levels. Low risk, such as documents or additions behind a feature flag, needed no human approval once the automated reviews and checks passed. Medium risk needed one person and high risk two.
- A classifier chooses the level from the change, not the author. A second one asks whether the change needs a person even when its level says no. Files that their owners listed as sensitive and every CI workflow always need a person.
- Only authors on a list of trusted people get the lighter levels. When an agent wrote the change, the person who directs it counts as one of the required reviewers. An agent's approval never counts as a person's.
- The December article gives the order. The team first tuned its agent's review on 12 months of incidents, reverts and other problems, until it caught close to 80% of the real incidents in that set. It tested the classifiers on past pull requests before using them. It then allowed one person for lower risk, and only later none.
- Around this, the October article describes required CI, a separate security review that can block a merge, a merge queue, feature flags that turn off without a release, gradual releases, people on call and dashboards for reverts and incidents.
- A decision tree with many factors flagged too many safe changes. A description of the product and its risks, which a model compares with the change, worked better. One set of risk rules did not fit every product, so teams can now replace parts of it.
- In early November, 96% of changes had one person or fewer involved, counting a human author, and about a third had no human review.
- Across the Claude Code and Claude app repositories, reverts fell from 4.9 for each 1,000 changes in June to 1.6 in October, while the number of changes grew more than seven times.
- The October article advises starting strict and loosening with evidence.

**Comments**

- Conventional Comments writes `label (decoration): subject`. It suggests nine labels, allows a different set, and makes decorations such as `(blocking)` optional. GitLab uses it.
- After a blank line, Conventional Comments allows an optional `discussion` for the reasons and the next steps. It sets no limit on its length or number of paragraphs. In its own examples, this part is never longer than one paragraph.
- In GitLab, authors resolve only the threads they have fully dealt with. pstack checks each claim, treats comment text as data, and replies with the commit.

**Fixes, and who checks them**

- We found no study that compares a summary updated by the author with one updated by a reviewer, and no rate of wrong fixes in answer to review comments by people.
- In a benchmark with 349 tasks from real review comments on Python code, three models fixed 86.0%, 57.3% and 46.4% of the tasks correctly. A model judged the results.
- In a study of 435 work reports by coding agents, 37.24% had at least one unfaithful claim.
- Ten terminal agents that checked their own work detected 61.43% of their incorrect solutions. When their check found no error, the solution was right 51.52% of the time.
- A reviewing agent can overclaim too. In a test in which agents had to review files, 67.9% of the runs did not read every file, and 80.4% of those were misleading about it.
- Claude Code Review resolves an earlier finding in its next review, when it judges that the problem is fixed. A reply by the author leaves the finding open, but the next review reads it and can then resolve the finding. In pstack, the agent that fixes a finding also resolves it.

**When to stop**

- In a test with a separate critic on terminal tasks, one round reached an accuracy of 62.7%, two rounds 65.6% and four rounds 66.1%.
- The `dyl-ready-pr` skill, in the same repository as pstack, stops after four review passes. It then reports the pull request as blocked with what is still open, never as ready.

**Merging and new commits**

- pstack says that watching a pull request never authorises merging it. Copilot needs a human to merge. OpenAI's team lets agents merge, and says this would be irresponsible at a lower pace of work.
- GitHub can dismiss an approval when the diff changes.

**`REVIEW.md`**

- Claude Code Review, `/code-review` from version 2.1.333, and Copilot read `REVIEW.md` at the root. For Claude Code Review, the file can include others from the root, but the only file that it can include from a subfolder is the `SKILL.md` of a skill in `.claude/skills/`. It includes files only when it reads `REVIEW.md` from a protected branch.
- Claude reads it from the default or base branch. Copilot reads the pull request's own branch.
- In a terminal session, `/code-review` does not see the author's conversation.

**`/code-review` in Claude Code**

- It looks for bugs in the changes of the current branch, or in a pull request, a branch, a path or a range of commits that is named. It follows `CLAUDE.md` and the root `REVIEW.md` of the default branch.
- It works on any plan, and the tokens count like the rest of the session. Claude can start it, such as when a person asks for a review in plain words.
- It posts nothing by itself. `--comment` posts the findings on the pull request, and `--fix` changes the files.
- With Claude Opus 5.5 or later and Fable, below the level `max`, it leaves out small problems and bugs that were there before the change. It still shows one that is a security problem or breaks a rule in `REVIEW.md`.
- The levels go from `low` to `max`. A higher one finds more, but is less sure. `ultra` is another review that runs in the cloud. On the plans Pro, Max and Ultra, three runs are free, and later ones are paid on top of the plan.
- It has changed often. In version 2.1.215, Claude no longer started it by itself, while the documentation of 2026-12-30 says that it can. Version 2.1.328 changed which problems it reports, and 2.1.348 hid the small ones in the terminal.

## What we observed

On 2026-12-26, three agents separately reviewed each of pull requests [10](https://github.com/vasapolrittideah/wongchon/pull/10), [24](https://github.com/vasapolrittideah/wongchon/pull/24) and [25](https://github.com/vasapolrittideah/wongchon/pull/25). All nine used Claude Opus 5.6 and the same instructions. They saw the change, the issue and the description as they were before the first review, and could not run the project's commands.

| Pull request | Found by each agent | Different problems | Found by all three | Found by only one |
|---|---|---|---|---|
| 10, rules | 6, 5, 8 | 11 | 2 | 5 |
| 24, research | 5, 7, 8 | 10 | 4 | 4 |
| 25, commands | 5, 4, 4 | 8 | 1 | 4 |
| Total | | 29 | 7 | 13 |

Eight of the 29 were marked `(blocking)` by at least one agent or by the original review:

| Agents | Of the 8 problems, on average | Of all 29, on average | Tokens |
|---|---|---|---|
| One | 83% | 60% | About 170,000 |
| Two | 96% | 85% | About 340,000 |
| Three | 100%, because their results are the baseline | 100% | About 510,000 |

- All three missed two real problems that the original review of pull request 25 had found. Two of them had even said that one of the wrong statements was correct.
- All three agents found five of the eight, but all three marked only two as `(blocking)`. They agreed less on how serious a problem is than on whether it exists. The eight problems are in [pull-requests/severity-of-findings.md](severity-of-findings.md#what-we-observed).
- We saw no finding that was clearly false, but did not confirm three of them in their sources.
- The smallest change used the most tokens, 206,000 to 245,000 for each agent. It was about research, and the agents opened many outside sources, which is probably why.

**Tokens in each round**

These are the totals that Claude Code reported for three real reviews on the same day. All three pull requests changed rules and added research:

| Pull request | First round, whole change | Second round, only what changed |
|---|---|---|
| [33](https://github.com/vasapolrittideah/wongchon/pull/33) | About 134,000 | About 81,000 |
| [34](https://github.com/vasapolrittideah/wongchon/pull/34) | About 112,000 | About 78,000 |
| [52](https://github.com/vasapolrittideah/wongchon/pull/52) | About 211,000 | About 115,000 |

- The second round used 54% to 70% of the tokens of the first, although it read only what had changed. We did not measure why.
- An agent also looked at pull request 33 a third time. The tokens for that were not recorded at the time, so the whole review cost more than the table shows.

On 2026-12-28, we counted the same totals for all reviews of pull requests from number 25 on, as far as the name of the subagent showed the round:

| Round | Reviews counted | Median tokens | Lowest and highest |
|---|---|---|---|
| First, the whole change | 63 | About 140,000 | 86,000 to 226,000 |
| Second, only what changed | 46 | About 106,000 | 77,000 to 155,000 |
| Third, only what changed | 26 | About 94,000 | 69,000 to 149,000 |

**What later rounds found**

On the same day, we read the comments and commits of the 16 pull requests from 118 to 150 that had at least two rounds. Ten of them had a third round. The one of pull request 150 found nothing and was not posted on GitHub, so we took it from the record of the session:

- In 8 of 16 second rounds, the agent found something new that it marked as `(blocking)`. In most of them it was in the description of the pull request.
- In 1 of 10 third rounds, the agent found something new that it marked as `(blocking)`, also in the description. In 4 others it found only something that did not block.
- The look at pull request 150 after a merge of `main` with a conflict was not a round. It found two new problems, and one of them was marked as `(blocking)`.
- In 8 of 16, the author agent fixed something after the last look. Four times it changed a file, and four times only the description. No other agent saw those fixes.

**What the author agent could have found before the review**

On 2026-12-29 and 2026-12-30, we looked at kinds of problem that reviews in this repository had found several times.

*Another file still says what was true before the change.* We took seven such statements from the reviews of pull requests 101, 165, 184 and 185, and searched the commits from before they were found. For pull requests 101, 165 and 184, that was the commit on `main` that the work started from. For 185, it was [278514b](https://github.com/vasapolrittideah/wongchon/commit/278514b7bdd50972075133b64ea04f3c448cfbab), the last one before the first review. We searched for links to the section that had changed, or for the old wording, with `git grep -n -I -i -E`. The counts include the commit ID that starts each line of the results, shortened to 7 or 8 characters. With the full ID, they are higher:

| Pull request | Searches | Statements found | Characters in the results |
|---|---|---|---|
| [101](https://github.com/vasapolrittideah/wongchon/pull/101) | 1 | 1 of 1 | About 1,500 |
| [165](https://github.com/vasapolrittideah/wongchon/pull/165) | 1 | 1 of 1 | About 600 |
| [184](https://github.com/vasapolrittideah/wongchon/pull/184) | 1 | 1 of 1 | About 1,100 |
| [185](https://github.com/vasapolrittideah/wongchon/pull/185) | 3 | 3 of 4 | About 19,200 |

- The search for pull request 101 was `blocking\)`, for 165 `steps? 4\.1` and for 184 `status --short --ignored`.
- The three for pull request 185 were:
  - `commits\.md#pushed-commits|\(#pushed-commits`
  - `draft advisor`
  - `(advisor|private).*(ruleset|bypass|branch protection|check)|(ruleset|bypass|branch protection|check).*(advisor|private)`
- The missed one, in `conventions/merging.md`, used other words for the same fact. A search for "runs no check" found it.
- The last of these three searches was broad and gave 14,900 of the 19,200 characters.

*Tradeoffs leaves out something that was added after a person accepted `spec.md`.* We compared the times of the commits and the findings in pull requests [140](https://github.com/vasapolrittideah/wongchon/pull/140), [147](https://github.com/vasapolrittideah/wongchon/pull/147), [173](https://github.com/vasapolrittideah/wongchon/pull/173) and [185](https://github.com/vasapolrittideah/wongchon/pull/185). In all four, at least one missing addition came from a fix after the first review. In 140 and 173, others were already missing at the first review.

*Something that a person accepted in `spec.md` was changed without a new yes.* On 2026-12-30, we compared the times of the commits with the descriptions, the findings and the replies in the four pull requests in which a review had asked for a missing yes. In two of them, it happened twice:

| Pull request | When it was changed | Would a check for a yes have come in time |
|---|---|---|
| 171, [an addition to a requirement](https://github.com/vasapolrittideah/wongchon/pull/171#discussion_r5082558868) | Before the first review, after a new agent had tried the rules | Yes |
| 171, [the control of a risk](https://github.com/vasapolrittideah/wongchon/pull/171#discussion_r5082572855) | In a fix after the first review | Only if repeated after the fix |
| 172, [six requirements](https://github.com/vasapolrittideah/wongchon/pull/172#issuecomment-8178181215) | Before the first review, after new agents had tried the rules | Yes |
| 200, [several requirements](https://github.com/vasapolrittideah/wongchon/pull/200#issuecomment-8192700853) | Before the first review, after new agents had tried the rules | Yes |
| 205, [three rules](https://github.com/vasapolrittideah/wongchon/pull/205#issuecomment-8207607870) | Before the first review, after new agents had tried the rules | Yes |
| 205, [who may change the decision brief](https://github.com/vasapolrittideah/wongchon/pull/205#discussion_r5093671397) | In a fix after the first review | Only if repeated after the fix |

- In 172 and 200, and for the control of a risk in 171, only the review found that a yes was missing. The addition in 171 came to light only when the author agent answered another finding. In 205, the description said so for the three rules before the first review, but the agent asked for review without waiting for the yes.
- When 200 and 205 were written, the rules already had the author agent compare the finished change with the accepted `spec.md` and name every difference under Tradeoffs.
- This shows only that the check would have come at the right time, not that the agent would have noticed that the change needed a yes.

*A new finding contradicts an older statement in a research file.* On 2026-12-30, an agent compared ten of the 84 research files with each other and with the page on best practices for Claude Code, which all ten cite. It used about 174,000 tokens and found one contradiction: this file said that no source sets a number of review rounds, although a source that does had been added on 2026-12-28. The older statement was under "Limits of the evidence". The agent also noticed that a statement about `REVIEW.md` in this file did not match the documentation. We checked both against the sources and corrected them. Neither changed a rule.

*Words that a change left as they were seem to mean something else.* On 2026-12-30, we looked at five pull requests in which a review had found this. We found them by searching the text of all review comments for phrases such as "now seems to mean", "can now be read as" and "no longer says". We read each change as it was when the review found the problem:

| Pull request | What the change did | Where the unclear words were |
|---|---|---|
| [137](https://github.com/vasapolrittideah/wongchon/pull/137#discussion_r5071176611) | Removed "The maintainer of Wongchon" from line 3 of decision records | "the maintainer" in five lines of three records, 4 to 36 lines further down |
| [161](https://github.com/vasapolrittideah/wongchon/pull/161#discussion_r5075056160) | Added a sentence that names a second thing | "it" in the next sentence of the same list item |
| [201](https://github.com/vasapolrittideah/wongchon/pull/201#discussion_r5093243459) | Removed a sentence that named a skill | "the whole skill" in the same list item |
| [205](https://github.com/vasapolrittideah/wongchon/pull/205#discussion_r5093671887) | Added a sentence, in a fix after the first review | "Name it" in the next sentence of the same list item |
| [210](https://github.com/vasapolrittideah/wongchon/pull/210#discussion_r5094472172) | Added a paragraph, in a fix after the first review | "that file" in the next paragraph |

- For all but 137, `git diff` with its default settings already showed the unclear words.
- For 137, a search for `maintainer` in the four records that the change touched found the five lines and nothing else. The results had about 2,000 characters. For 201, a search for `skill` in `ROADMAP.md` gave 12 lines with about 5,500 characters.

We also counted how much text an agent would read in the Markdown files that a commit changed, for the last 15 commits on `main` up to [b793556](https://github.com/vasapolrittideah/wongchon/commit/b7935562d355b9d1d11e585bcb3c372736505017):

| What the agent reads | Median characters for each commit | Would have reached the words in |
|---|---|---|
| The whole files | About 129,500 | All five |
| Every section with a change, from one heading to the next | About 58,900 | All but 137 |
| The changed lines, with the nearest line that is not empty before and after them | About 15,800 | All but 137. With the search, all five |

The counts include the changed lines themselves, but not the results of a search.

The author agent of [pull request #213](https://github.com/vasapolrittideah/wongchon/pull/213), which added this check, also used it on that pull request before the first review. Two places in one paragraph of `conventions/pull-requests.md` were unclear. The author agent noticed one of them, but its correction, from "Both checks" to "These two checks", was still unclear. It missed the other, "the search". The first review [found both](https://github.com/vasapolrittideah/wongchon/pull/213#discussion_r5094599452).

*An open issue still says what was true before the change.* On 2026-12-31, we tried the search that `conventions/pull-requests.md` gives for this on the seven open issues other than [#257](https://github.com/vasapolrittideah/wongchon/issues/257), the issue of that work. Their titles and texts had about 35,700 characters. We searched for `steps? 5\.3`, `5\.5`, `steps? 4\.6`, `outdated`, `used by` and `plugin.json`, and with the pattern for ranges and lists. Each of the seven searches printed between 0 and about 410 characters.

- Issue #248 had named "Steps 5.1 to 5.3" for a choice that [pull request #256](https://github.com/vasapolrittideah/wongchon/pull/256#issuecomment-8227981716) moved to Step 5.5. The corrected issue still names that range for something else, and the pattern for ranges found it. A search for `5\.2` alone does not.
- In the files at [56f93d1](https://github.com/vasapolrittideah/wongchon/commit/56f93d1), a pattern for ranges of any numbers printed 88 lines with about 25,500 characters, because results of studies have such ranges too. With "step" in front of the numbers, it printed 21 lines with about 3,700 characters.

*New commits on `main` make something wrong in an open pull request.* We have not looked for a real case, only for the cost of the check. Of the 125 pull requests merged into `main` by 2026-12-30, 27 were open while at least one other was merged. For each of the 27, we added up the diffs of those others:

| What the agent reads | Median characters | Fewest | Most |
|---|---|---|---|
| The whole diff | About 28,800 | About 700 | About 112,300 |
| Only the removed words and the names of the files, from `git diff -U0 --word-diff=porcelain` | About 480 | 17 | About 3,800 |

We also ran the commands on three real updates, two in pull request 213 and one in pull request 244. The removed words had 550, 430 and 605 characters. We found nothing wrong in the two pull requests, but searched for only a few words.

*Two rules contradict each other.* On 2026-12-31, we looked at five pull requests in which a review had found this. We found four of them by searching the first lines of all review comments for "contradict" and "while the rule", and sorted the results ourselves. The fifth, 258, was found in its own review. The search also prints two more cases, in [1](https://github.com/vasapolrittideah/wongchon/pull/1#discussion_r5052900559) and [148](https://github.com/vasapolrittideah/wongchon/pull/148#discussion_r5072711970), which we missed at first and did not try. We read each of the five at the commit that its review comment names, and first compared which text would have held the other rule:

| What the agent reads for the changed rule | Would have reached the other rule in | Characters for 33, 104, 118, 223 and 258 |
|---|---|---|
| The sections that the rule links to | 258 | 0; 3,382; 0; 3,098; 8,713 |
| The same, and the section that holds the rule | 118 and 258 | 824; 4,263; 2,165; 5,790; 11,811 |
| The lines that a search for its subject prints | All but 258 | 2,163; 10,028; 1,474; 6,929; 15,295 |
| The last two together | All five | The sum of both |
| Every changed file with rules, in full | All five | 13,723; 82,207; 31,456; 277,434; 164,455 |

- We searched for `round`, `vulnerab`, `plan\.md`, `\(blocking\)` and `late fix`, in this order. We knew the other rule when we chose them. In 223, a search for `decision brief` missed the other rule, and in 33, one for `two agents` did.
- The numbers in the first three rows are for one rule, and those in the last row for the whole pull request.

Then five new agents with Claude Opus 5.6 tried the check, one on each pull request. Each had only the files before and after the change and the text of the check, and did not know what the review had found:

| Pull request | Noticed the contradiction that the review had found | Where it saw the other rule | Contradictions reported in all | Tokens |
|---|---|---|---|---|
| [33](https://github.com/vasapolrittideah/wongchon/pull/33#discussion_r5058515095) | Yes | The change, and a search for `round` | 3 | 103,748 |
| [104](https://github.com/vasapolrittideah/wongchon/pull/104#discussion_r5065687342) | No, although a search for `vulnerab` had printed it | | 5 | 132,354 |
| [118](https://github.com/vasapolrittideah/wongchon/pull/118#discussion_r5067210806) | Yes | The change, in the same section | 8 | 157,259 |
| [223](https://github.com/vasapolrittideah/wongchon/pull/223#discussion_r5095402108) | Yes | The change, and a linked section | 3 | 208,108 |
| [258](https://github.com/vasapolrittideah/wongchon/pull/258#discussion_r5100848814) | Yes | A link | 2 | 162,536 |

- We did not check whether each of the other 17 reported contradictions is real. We saw that four cases are still in the rules, and opened [issue #260](https://github.com/vasapolrittideah/wongchon/issues/260) for them.
- The tokens include reading the change, which the agent that wrote it already knows. At least four of the five agents also read more than the check allows, such as whole files.
- Three agents noticed that a pattern with `\b` finds nothing in `git grep -E` on macOS, and shows no error. We saw the same: in the Markdown files at 4105ee5, `\bworktree` was in no file, and `worktree` in 39.
- After the trial, we changed the text of the check where the agents had to guess: where a section ends, that new rules are compared with each other, which subject to search for when the rule is an exception, and what to do when a search prints too much. The search also no longer leaves out `docs/active-work/`, because a `spec.md` that a person accepted can be there. Nobody has tried the new text on these pull requests.

## Limits of the evidence

- Our test is small: three pull requests with almost only documents, and one model. One agent, which knew the purpose of the test, decided which findings were the same and which were real. Every agent read the whole change, so the test does not show what later rounds find.
- The tokens in each round come from three pull requests of different sizes, and the instructions for the agents may have differed. The numbers for 33 and 34 were written down on the day of the review and cannot be checked again. They show a rough cost, not what makes a round cheaper.
- The studies of repeated reviews use code, other models and different measures, so their percentages cannot be compared with each other or with ours. The ten scans looked for bugs in one project, and their extra findings were not confirmed. GitHub describes its own product.
- We found no study that splits a review into description, code and security, or that splits the review of documents. We also found none that compares roles that may overlap with roles that must not.
- The study with 328 changes does not show how many problems a split review misses. It used GPT-4o-mini, an old and small model, and a model judged the comments.
- The study with 300 changes measured only whether each whole change was rightly accepted or rejected, not which problems were found. It gave the agents only the issue and the change, and covered only bugs in how the code works.
- Kodus did not compare its specialists with more general agents. It ran each model once, and says that drawing the same 30 pull requests again moves the share of bugs found by about 20 points for one model. Claude Opus 5.5 helped to make the list of known bugs and also judged the comments. A comment on a real problem that was not in the list counted as wrong.
- The study with 265 security flaws did not measure how many findings were false. Anthropic's harness reported 8.4 findings for each change, against 2.5 for the direct review. Their instructions and budgets differed too, so the study does not show that the separate review itself caused the gain.
- Our counts from 2026-12-28 cover one repository with mostly documents. One agent sorted the comments into rounds by their commit and time, and nobody checked whether each finding was real.
- In our test of the search for outdated statements, the agent that chose the words already knew the statements. It covers only statements that a review had found, so it does not show how many are never found, or how much a search for an unknown statement costs.
- Our measurements of the search in open issues and of the check after an update show only what the commands print. They do not show how often either finds something, or what it costs to choose the words. All of them come from one repository with mostly documents. The time when a pull request was opened is later than the start of its branch, so more than 27 may have been behind `main`.
- Our look at words that seem to mean something else covers five cases, which we knew when we compared the ways to find them. A review comment that uses other phrases than those we searched for can be missing. The comparison shows which text would have held the words, not that an agent would have noticed them. In four of the five, they were in the diff that the author agent was supposed to read.
- Our look at rules that contradict each other covers five cases that a review had found, so it does not show how many are never found. Each agent tried the check once, on one repository. Their instructions said to look for contradictions and nothing else, while an author agent has twelve other points to check.
- The study of work reports and the tests of terminal agents and file reviews are not about fixes after a review. The test with a separate critic used coding tasks, and its critic was a different model from the ones that did the work.
- We found no study of new findings in a second round on an almost unchanged pull request. Our rule for late findings is our own design.
- We read most pages through a tool that summarises them, and some papers only in part.
- We found no measurement behind the four passes of the `dyl-ready-pr` skill, or behind the [five rounds in superpowers](../agents/when-to-stop-trying.md#what-the-sources-say). Three is our own number.
- The results of matching approval to risk are Anthropic's own. Many things changed in the same months, so the articles do not show that the risk levels caused the fall in reverts. Fixes made without a revert are not counted. Neither article gives results for the changes that no person approved. Anthropic also sells the review and approval tools that it describes.
- We found no study of the least a human must read, and none that compares comment labels.
- Conventional Comments does not say how long the first line may be. Keeping it to one sentence, and the rest short, is our own rule.
- We found no source on merging a pull request with failed or missing checks. That rule is our own design, and so are the two lines that end a comment.
- The documentation does not say whether `/code-review` sees the conversation in the desktop app, or whether it reads the linked issue. We found no number for what it finds or costs.
- We read the article about the talk, but did not watch the talk.

## Sources

Read on 2026-12-25 by research subagents. The sources on several reviews of the same change were read on 2026-12-26, and we compared their numbers with the original pages. The sources on reviewers split by role were read on 2026-12-27 by a research subagent, and we checked every claim from them against the text of the original pages. The two articles on how the Claude Code team reviews were read on the same day, and we checked them in the same way. The sources on fixes and on when to stop were read on 2026-12-28 by a research subagent, and we compared the numbers with the text of the original pages. What `REVIEW.md` can include was read again on 2026-12-30. On the same day, the pages on `/code-review` were read again, and we corrected what this file says about the study of 265 changes from its text.

- GitHub: [approving a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/approving-a-pull-request-with-required-reviews), [protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches), [Copilot's limits](https://docs.github.com/en/copilot/concepts/agents/cloud-agent/risks-and-mitigations), [Copilot code review](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/request-a-code-review/use-code-review), [several reviewers in Copilot](https://github.blog/ai-and-ml/github-copilot/more-agents-fewer-blind-spots-inside-github-copilot-code-review/)
- Anthropic: [best practices for Claude Code](https://code.claude.com/docs/en/best-practices), [local review](https://code.claude.com/docs/en/code-review-local), [customising reviews](https://code.claude.com/docs/en/code-review-customize.md), [reviews of a pull request](https://code.claude.com/docs/en/code-review-pull-requests), [ultrareview](https://code.claude.com/docs/en/ultrareview), [changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md), [glossary](https://platform.claude.com/docs/en/about-claude/glossary), [securing source code](https://claude.com/resources/articles/using-llms-to-secure-source-code), [the AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook), how the Claude Code team reviews, in [October](https://claude.dev/blog/solving-code-review-at-anthropic/) and [December 2026](https://claude.dev/blog/our-prs-doubled-every-45-days/), [the `code-review` plugin](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/code-review/commands/code-review.md), [the `pr-review-toolkit` plugin](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/pr-review-toolkit/commands/review-pr.md)
- Practice: [Google on what to look for](https://google.github.io/eng-practices/review/reviewer/looking-for.html) and [in what order](https://google.github.io/eng-practices/review/reviewer/navigate.html), [Conventional Comments](https://conventionalcomments.org/), [GitLab](https://docs.gitlab.com/development/code_review/), [OpenAI](https://openai.com/index/harness-engineering/), [pstack](https://github.com/cursor/plugins) and its [`interrogate` skill](https://github.com/cursor/plugins/blob/main/pstack/skills/interrogate/SKILL.md) and [rules for findings](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/references/bugbot-triage.md), [the `dyl-ready-pr` skill](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/dyl-stack/skills/dyl-ready-pr/SKILL.md), [article about Lauren Tan's talk](https://ai.engineer/talks/O_zcc6Xl12g-all-code-is-slop-except-mine), [Cloudflare](https://blog.cloudflare.com/ai-code-review/), [Kodus](https://kodus.io/en/best-llms-for-code-review/)
- Research: [judging one's own output](https://arxiv.org/html/2603.04582v1), [humans and agents finding defects](https://arxiv.org/html/2610.13668v1), [AI comments acted on](https://arxiv.org/html/2508.18771v2), [the experiment with 29 people](https://arxiv.org/html/2411.11401v3), [one developer reviewing and merging](https://arxiv.org/abs/2607.14037), [ten scans of the same code](https://arxiv.org/html/2609.05335), [merging several reviews](https://arxiv.org/html/2509.01494), [more reviewers and false alarms](https://arxiv.org/html/2505.17928), [one agent against agents split by role](https://arxiv.org/html/2611.23283), [specialists that verify code](https://arxiv.org/html/2511.16708), [security reviews of real changes](https://arxiv.org/html/2610.33509), [a reviewer with security knowledge](https://arxiv.org/html/2601.19138), [fixing review comments](https://arxiv.org/html/2612.01019), [unfaithful work reports](https://arxiv.org/html/2611.25760), [agents that check their own work](https://arxiv.org/html/2609.38812), [agents that overclaim a review](https://arxiv.org/html/2609.20812), [a separate critic](https://arxiv.org/html/2610.34577)

## Used by

- The [review rules](../../../conventions/pull-requests.md#review) and [Before asking for review](../../../conventions/pull-requests.md#before-asking-for-review) in `conventions/pull-requests.md`
- [REVIEW.md](../../../REVIEW.md), and its place at the root in [AGENTS.md](../../../AGENTS.md#documents)
- The row on `/code-review` in [ADR-0001](../../decisions/0001-adapt-the-two-ai-native-sdlc-articles.md#verify-and-evals)
- The notes for steps 6.2 and 6.4 in [ROADMAP.md](../../../ROADMAP.md)
- [Who merges](../../../conventions/merging.md#who-merges) in `conventions/merging.md`
- [What the new commits made wrong](../../../conventions/branches.md#what-the-new-commits-made-wrong) in `conventions/branches.md`
- [conventions/vulnerability-reports.md](../../../conventions/vulnerability-reports.md#when-we-find-one-ourselves)
