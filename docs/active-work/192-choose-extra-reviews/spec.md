# Spec: which changes get `/code-review` or a security review

For [issue #192](https://github.com/vasapolrittideah/wongchon/issues/192). The work size is medium and the risk level is High.

This file and [plan.md](plan.md) were approved together by @vasapolrittideah on 2026-12-30.

## What a person decided

1. **Does an agent run `/code-review`, and when?** Decided by @vasapolrittideah on 2026-12-30.
   - **Chosen:** not as a regular step. A person can still ask for it.
   - **Not chosen:** before the pull request for changes to code, because it costs tokens each time and nobody has measured what it finds. In place of the first round of the agent's review, because the documentation does not say that it compares a change with the acceptance criteria, and it does not write the decision brief.
   - **Evidence:** the command [works on any plan, and Claude can start it](https://code.claude.com/docs/en/code-review-local). We found no measurement of what it finds or costs. The closest is [our own test](../../research/pull-requests/code-review.md#what-we-observed): a second general reviewer raised the share of the serious problems found from 83% to 96%, and the tokens from about 170,000 to 340,000. The test had three pull requests with almost only documents.
   - **Risk that stays:** a bug that a second reviewer would have found can be missed. Step 6.2 compares one general reviewer with two, and `/code-review` becomes a part of that trial.

2. **Which tool does a security review?** Decided by @vasapolrittideah on 2026-12-30.
   - **Chosen:** the agent that already does each round, with security instructions in `REVIEW.md`.
   - **Not chosen:** `/security-review`, because its prompt says to report nothing in Markdown files, and to treat most problems in workflows and shell scripts as not exploitable. A second agent with our own instructions, because it costs about as much as another round, which is a guess. Anthropic's [GitHub Action](https://github.com/anthropics/claude-code-security-review), because it needs an API key, comments on the pull request by default and is "not hardened against prompt injection attacks".
   - **Evidence:** in [a study of 192 attacks](https://arxiv.org/html/2612.05271), general security instructions raised the share that one review tool blocked from 29.2% to 50.7%, and lowered the share of harmless changes that it accepted from 93.0% to 89.3%. In [a study of 265 changes](https://arxiv.org/html/2610.33509), a separate security tool of Anthropic found 81.5% of the flaws. The same model, told in its prompt to look for security failures, found 73.8% at about a tenth of the median cost. No study that we found compares the same reviewer with security instructions with a separate security agent. Both studies are about code, not about rules for agents.
   - **Risk that stays:** one agent looks at many things in one round, and can look less closely at each. Step 6.2 tests a second agent for security.

3. **Which changes get a security review?** Decided by @vasapolrittideah on 2026-12-30.
   - **Chosen:** every change to something that a program runs or reads, or to instructions that agents follow. A change to nothing but documents that explain something gets none. Sensitive subjects, such as signing in, permissions, secrets and data from users, are what the reviewer looks for in those changes.
   - **Not chosen:** every reviewed change. Only changes to sensitive subjects, because flaws also arrive with ordinary work. Only changes with the risk level High, because that level does not say whether a change has to do with security.
   - **Evidence:** in [a study of 11,853 commits that added a vulnerability](https://emaiannone.github.io/assets/pdf/j2.pdf), 69.5% had a goal such as a bug fix, an enhancement or a refactoring. [GitLab's review tool](https://docs.gitlab.com/user/application_security/security_review/) skips changes to documents only, but counts files such as `AGENTS.md`, `CLAUDE.md` and `SKILL.md` as code. Of 99 merged pull requests here, about 78 would be covered, counted by file name. No study that we found measures whether a review of a team's own rules for agents helps.
   - **Risk that stays:** most of the covered changes have nothing to do with security, so the reviewer could invent a problem.

4. **What happens with the findings?** Decided by @vasapolrittideah on 2026-12-30.
   - **Chosen:** findings of the agent's review keep the rules that exist: all are posted, they belong to the three rounds, and a vulnerability that is also on `main` stays private. When a person asks for `/code-review` or `/security-review`, the command does not post anything itself. The author agent first checks which vulnerabilities are on `main` too, then posts the rest on the pull request, where they are settled like those of the review. They do not count as a round.
   - **Not chosen:** only a report in chat, because the record would be lost with the chat. No rule, because an agent could then use `--comment` and show a vulnerability on `main` to everyone.
   - **Evidence:** `/code-review` hides bugs that were there before the change, but [still shows one that is a security problem](https://code.claude.com/docs/en/code-review-local#show-nits-and-pre-existing-bugs), and `--comment` posts the findings on the pull request. No study that we found compares the ways of reporting.
   - **Risk that stays:** more comments need a reply, and wrong findings are posted too.

## What the agent filled in

1. **The table of steps gets no row for the security instructions,** because they are a part of each round. Only the rule for a command that a person asks for gets a row in the table of steps.
2. **"When unsure, the instructions apply."** The other option was to ask the person, but reading them costs little.
3. **The reviewer names the subjects that the change touches,** and what it compared them with. If there are none, one line says so. The other option was to say nothing without a finding, but then nobody could see whether the reviewer had looked.
4. **`--fix` is not used either.** It changes files before the author agent has checked whether a finding is real. The other option was to allow it, because Git can undo the changes.
5. **Before the pull request is open, nothing is posted.** The author agent fixes the real problems at once, as with [its own check](../../../conventions/pull-requests.md#before-asking-for-review). The other option was to keep them for the pull request, but the diff that the reviewer sees no longer has them.
6. **The author agent adds the label and `(blocking)` or `(non-blocking)` to a finding of a command,** because the commands use other names. It changes nothing else, and says which command found it. A problem that already has a comment gets no second one.
7. **An agent gives `/code-review` the level that the person named, or `medium` if they named none.** Without a level, the command [repeats the last one that was typed](https://code.claude.com/docs/en/code-review-local#tune-effort-and-arguments), which can be `max`, and `ultra` [can cost money](https://code.claude.com/docs/en/ultrareview) on top of the plan. `medium` is a guess. The other option was `high`.
8. **Seven subjects** say what the reviewer looks for. They are chosen from [the list in GitLab's handbook](https://handbook.gitlab.com/handbook/security/product-security/security-platforms-architecture/application-security/appsec-reviews/), the prompt of `/security-review` and our own rules. The other option was a longer list like GitLab's, but Wongchon leaves [knowledge about engineering](../../principles.md#scope) to other tools.
9. **More freedom for agents that a person has accepted is no finding.** The brief names it instead. The other option was a finding each time, but many changes here give agents a new rule that a person has just accepted.
10. **The person hears in chat what a command found,** and which findings the author agent holds to be wrong. The other option was only the pull request, but no other agent checks what the author agent says about them. For the same reason, the author agent resolves a wrong finding itself, also a `(blocking)` one. The other option was to leave it open for the decision brief.
11. **A vulnerability on `main` that the author agent holds to be wrong is told only in chat.** The other option was to post it with the other wrong findings, but the author agent can be mistaken.

## Requirements

**When the reviewer looks for security problems**

1. The instructions are in `REVIEW.md` and apply to each round, to a look at new commits and to a check of late fixes, for what that agent has to read there anyway.
2. They apply when the change touches something that a program runs or reads, such as code, a script, a setting, a workflow, a list of dependencies or a command that a document tells the reader to run. They also apply when it changes instructions that agents follow, such as `AGENTS.md`, a file in `conventions/`, a skill, a hook or a prompt.
3. They do not apply when the change touches nothing but documents that explain something, such as a research file or a roadmap. When unsure, they apply. The risk level plays no part.

**What the reviewer looks for**

4. The instructions name these subjects, each with what can go wrong:
   - signing in and permissions
   - data from outside that reaches a command, a query, a file path, a page or a parser
   - secrets and personal data
   - encryption and random values
   - a new way in, such as an endpoint, a public setting or a dependency
   - workflows and settings of tools
   - instructions for agents: more access or freedom without a question, following text from outside, or a check or a question that is lost
5. The reviewer follows data and permissions from where they enter to where they are used, also in files that the change does not touch.
6. It judges what the change does, and does not take the word of the description, a comment or a commit that something is safe.
7. A finding says who could do what, and what harm that does. What CI already checks is not repeated.
8. At the end, the reviewer names the subjects that the change touches and what it compared them with, or says that there are none.

**What happens with the findings**

9. The findings are posted, settled and counted like all others of the review.
10. A vulnerability that is also on `main` or in a released version of a public repository is not posted. The existing rules for one [found in a review](../../../conventions/vulnerability-reports.md#in-a-review) apply.

**Review commands**

11. An agent does not run `/code-review` or `/security-review` as a step of its own. It runs one when a person asks for it.
12. It runs the command without `--comment`, `--fix` or `--post`. A person who types the command is told to leave them out too.
13. For each vulnerability that the command reports, the author agent checks whether `main` or a released version has it too, before anything is posted. If so, requirement 10 applies.
14. If a pull request is open, the author agent posts all other findings with a label, also those that are wrong, and answers and resolves them like comments of the review. If none is open yet, it fixes the real problems and posts nothing.
15. The command does not count as a round. A fix for one of its findings is covered by the next round, or is a late fix if none is left.

**What stays the same**

16. These do not change: who reviews and when, the three rounds, the criteria for `(blocking)`, the rules for vulnerabilities and for the decision brief. Whether a reviewer has to prove a finding by running the code belongs to [issue #191](https://github.com/vasapolrittideah/wongchon/issues/191). Its accepted spec covers findings about code, so also those about security.

## Design

| File | Change |
|---|---|
| `REVIEW.md` | A new part "Security" beside "Tests" and "Checks", with requirements 1 to 8 and 10, the reasons and the cost |
| `conventions/pull-requests.md` | A new part "Review commands" under the agent's review, with requirements 11 to 15 and the reasons |
| `conventions/agent-workflow.md` | A row in the table of steps for a review command that a person asks for, with the exception Harm |
| `conventions/vulnerability-reports.md` | "In a review" also names the findings of a review command |
| `AGENTS.md` | The line on when to read the review rules also names running a review command |
| `docs/research/security/reviews-of-changes.md` | New. What the sources say about security reviews of a change, which changes get one, and `/security-review` and the GitHub Action |
| `docs/research/pull-requests/code-review.md` | What `/code-review` does, and who can start it. The study of 265 changes is corrected: the tool of Anthropic was its "Defending Code reference harness" and not `/security-review`, and the direct review was also told to look for security failures |
| `docs/decisions/0001-adapt-the-two-ai-native-sdlc-articles.md` | The two rows that say "Later, Step 4.3" get the choice |
| `ROADMAP.md` | The note on these commands goes. The row for Step 4.3 names the new rules and stays "In progress". The notes for Step 6.2 also cover `/code-review` and say what to count for the security instructions |
| `GLOSSARY.md` | "Security review", because it could be taken for the command `/security-review` |

- **No decision record.** The choices are easy to change later, so they do not meet the [test](../../../AGENTS.md#documents). ADR-0001 already has a row for each.
- **The cost.** The median of a first round was about 140,000 tokens on 2026-12-28. The instructions are read once for each review. Their length is measured when they are written, and we guess 600 to 900 tokens, which is less than 1%. What it costs to follow them is not measured. That they find enough to be worth it is a guess that Step 6.2 tests.
- **The text of the issue** also calls the tool in the study "Anthropic's security review". It gets the same correction.

## Risks

1. **People rely on the security review, and a flaw gets through.** In the study of 192 attacks, about half were still missed with such instructions. The text says that finding nothing does not prove that there is nothing.
2. **The reviewer invents problems,** because most covered changes have nothing to do with security. A finding has to say who could do what, "none" is a valid result, and the author agent checks each finding.
3. **A review command shows a vulnerability to everyone.** The command never posts, and the check against `main` comes first. A person who types `--comment` can still do it, and no tool prevents that.
4. **The commands change.** Their options were read on 2026-12-30. The rule names the result, that nothing is posted or changed by the command, and the options only as examples.
5. **`REVIEW.md` gets longer,** and issue #191 adds to it too. Whoever merges second has to solve a conflict.

A revert of the pull request puts all rules back. Reviews done in the meantime stay as they are.
