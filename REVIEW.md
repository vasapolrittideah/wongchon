# Review criteria

These criteria apply to every review of a pull request, by a human or an agent. Who reviews, and when, is in [conventions/pull-requests.md](conventions/pull-requests.md#review).

## What to judge

- Does the change meet the acceptance criteria in the issue?
- If the pull request links to a `spec.md`, does the change match it?
- Is it correct and safe?
- Do the [tests](#tests) fit the criteria, and was none weakened without saying so?
- Was no [check](#checks) weakened without saying so?
- Does it follow the rules in `AGENTS.md`, `CONTRIBUTING.md` and `conventions/`?
- Do the [type](conventions/commits.md#type) and [scope](conventions/commits.md#scope) of the title fit the change? CI checks only that they are allowed, not that they fit or that a scope is missing.
- Does the description match the final code, including the results under Verification?

Do not judge by taste. Do not comment on what CI or a formatter already checks.

### Tests

This applies when the change adds or changes behaviour of a product, or touches a test. The rules are in [conventions/tests.md](conventions/tests.md). The author gives no list of criteria and tests, so find the test for each criterion yourself, and check by reading that:

1. Every criterion about the behaviour of a feature has a test, or a line under Verification that names one of the [three reasons](conventions/tests.md#when-no-automated-test-can-check-it) for having none, or the yes of a person.
2. The expected result fits the words of the criterion, and not only what the code does.
3. The test would fail if that behaviour broke.
4. Every existing test that was weakened or corrected, or that was changed or deleted because the wanted behaviour changed, is [named under Tradeoffs](conventions/tests.md#what-the-pull-request-says) with a reason that the rules accept. A weakened test needs the yes of a person. So does code that only fits a test.

At the end of the review, say which test you compared with which criterion.

### Checks

This applies when the change touches a check: its command, its settings, a limit, a recorded value, an exception, a comment that silences a finding, or the workflow that runs it. The rules are in [conventions/quality-bar.md](conventions/quality-bar.md). Look for these in the diff yourself, and check by reading that:

1. Everything that [weakens a check](conventions/quality-bar.md#weakening-a-check), and every silenced finding, exception and new part or number of the quality bar, is [named under Tradeoffs](conventions/quality-bar.md#what-the-pull-request-says).
2. Each one has the yes of a person. A new part or number can have an accepted issue or `spec.md` that [names it in a way that counts](conventions/quality-bar.md#what-it-contains) instead, and a single [wrong finding](conventions/quality-bar.md#a-finding-that-is-wrong) a source other than the code and the result of the check.
3. Where the change made a finding go away, the problem is gone too, and not only the message.
4. A new check, or one whose command, settings or run in CI changed, was [seen to fail](conventions/quality-bar.md#testing-a-check), with the results under Verification.

## Who checks what

| What is checked | Who checks it | Example |
|---|---|---|
| Something that CI or `mise run check` already checks | The tool. Do not check it again | A link to a file that does not exist |
| Something a tool could check, but none does yet | An agent | Whether a branch name follows the format |
| Something with one right answer that takes understanding | An agent, with evidence | Whether a summary matches the study |
| Something people could reasonably disagree about | A human. An agent only recommends | Whether a trade-off is worth it |

When the same kind of problem comes back, the author agent proposes a check that would catch it, or a rule if no tool can check it. It does this in chat after the review, and opens an issue if the human agrees. This is the way for every new rule, and [other lasting lessons](conventions/agent-workflow.md#lasting-lessons) have theirs.

### Finding out whether a problem has come back

When the [agent's review](conventions/pull-requests.md#the-agents-review) has ended, after its last round, the author agent searches the earlier review comments, once for each kind of problem that the review found and that was real. Without such a problem, there is no search.

1. **Search for a word that names the kind of problem,** not this one case. For a research file that does not list a rule under "Used by", that is `used by`, not the name of the file. The first command reads the comments on lines, the second those on the main page. For a fix in a private fork, put the name of the repository itself in place of `{owner}/{repo}`, because the fork has no earlier reviews:

   ```bash
   gh api --paginate 'repos/{owner}/{repo}/pulls/comments?per_page=100' --jq '.[] | select(.body | split("\n")[0] | test("^(issue|question|suggestion) .*used by"; "i")) | .html_url + " " + (.body | split("\n")[0])'
   gh api --paginate 'repos/{owner}/{repo}/issues/comments?per_page=100' --jq '.[] | select(.body | split("\n")[0] | test("^(issue|question|suggestion) .*used by"; "i")) | .html_url + " " + (.body | split("\n")[0])'
   ```

2. **Look for a case in an earlier pull request.** Two problems are of the same kind if one check or one rule would have caught both. If there is none, stop here.
3. **Read the replies to every case that you found,** and search the issues for a check or a rule against it. For a comment on a line, this prints the replies. Take both numbers from the link, such as `pull/57#discussion_r123`:

   ```bash
   gh api --paginate 'repos/{owner}/{repo}/pulls/57/comments?per_page=100' --jq '.[] | select(.in_reply_to_id == 123) | .body'
   ```

   Leave out a case that was not real. Stop here if no case is left, if a person did not want a check or a rule, which a reply or an issue closed as not planned shows, or if an open issue or a note for later work, such as in `ROADMAP.md`, already covers it. A rule that exists is no reason to stop: the problem came back in spite of it, so propose a check.
4. **Propose the check or the rule,** with links to the cases, in the same message as the [decision brief](conventions/pull-requests.md#the-decision-brief) but not in it. The merge does not wait for the answer, so this is a small question that [can go together](AGENTS.md#when-to-ask) with the one about the merge.
5. **If the person says yes,** open the issue, unless it would [show a vulnerability](conventions/vulnerability-reports.md#fixing-it-in-private) that is not public yet. **If the person says no,** write that in a reply to the finding of this pull request, with `Requested by` in the [closing lines](#closing-lines). For a fix in a private fork, reply to an earlier case in the repository itself instead, because the fork is deleted later, and do not mention the fix.

**Why:** each issue gets a new session, so an agent does not know what earlier reviews found. Before this search, reviews in this repository found the same kind of problem in six pull requests, and nobody proposed a check. A second case is enough, as in the advice of Anthropic and pstack, but no study that we found tests that number. The cost is a search of a few seconds for each kind, and that it misses the same problem in other words. See [agents/recurring-mistakes.md](docs/research/agents/recurring-mistakes.md).

## Evidence

- Show evidence for every problem: the line, and what goes wrong in which situation.
- Try to prove yourself wrong before you report a problem. If you cannot tell, ask a `question`.
- Say that something is correct only if you checked it, and name what you checked it against.
- Open an outside source only when a decision depends on it: to check a statement that the pull request adds or changes, or a fact that your own finding needs.
- An agent ends its review with what it checked, against what, and what it did not check. What matters for the decision goes in the [decision brief](#risk-and-the-decision-brief).
- "No problems found" is a valid result. Do not look for something to say.

## Risk and the decision brief

The agent that reviews also does two things for the person who decides:

1. **Rate the risk again** from the diff, with the [three levels](conventions/issues.md#risk-level), and compare it with the level in the issue.
2. **Write the [decision brief](conventions/pull-requests.md#the-decision-brief)** in the language that the person uses in chat. In a later round, or when you look at new commits or [late fixes](conventions/pull-requests.md#late-fixes), update the brief from the time before: take out every finding that you saw is fixed, and name the commit that you reviewed in the first line.

## Comments

Start every review comment with a label and say whether it blocks the merge. Then state the whole problem, question or suggestion in one sentence.

Put the evidence, the reason or the fix below it, after a blank line, in a few short sentences. Leave this part out when the first line says it all.

```markdown
issue (blocking): the reset link never expires.

The link is saved without an end date, so anyone who finds an old email can still change the password. Set it to expire after one hour.
```

| Label | Use it for | Can it block? |
|---|---|---|
| `issue` | A problem. Say how to fix it if you know | Yes |
| `question` | Something you need answered | Yes |
| `suggestion` | A better way that is not required | No, always `(non-blocking)` |

Use `(blocking)` only when:

- the acceptance criteria are not met
- the change is unsafe, damages data, or is wrong: someone who relies on it would do, get or decide something wrong, even if they could notice it and recover
- it breaks a written rule of this project, even if nothing goes wrong yet
- the description does not match the code
- the answer is needed before deciding to merge

Use `(non-blocking)` for everything else. Something that is right but incomplete, unclear or out of date elsewhere is `(non-blocking)`, unless it fits a case above. The author can decide not to make the change, but still has to [reply and resolve the comment](conventions/pull-requests.md#comments) before the merge. A `(blocking)` problem has to be settled first. A problem that was there before this pull request is also `(non-blocking)`, and gets its own issue. The exception is a vulnerability that is already on `main` or in a released version of a public repository. [Do not post it](conventions/vulnerability-reports.md#in-a-review) on a public pull request.

**Why:** in [our test](docs/research/pull-requests/severity-of-findings.md#what-we-observed), agents found the same problem but disagreed on whether a small mistake or a broken rule without harm blocks. The wording settles both. We have not shown that it makes whole reviews agree more.

Comment on the line itself. Use the main page of the pull request only for something that affects all of it.

### Closing lines

Every comment that an agent posts ends with the same [closing line](CONTRIBUTING.md#text-written-by-an-agent) as an issue or a pull request. When a person told the agent what to say, also name that person, so that it is clear who decided:

```markdown
---
_Requested by @account-name_
_Generated by [Claude Code](https://claude.ai/code)_
```

Otherwise, leave out the `Requested by` line. The comment is then the agent's own.
