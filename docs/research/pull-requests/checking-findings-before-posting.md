# Checking findings before posting

How a reviewer can check a finding about code before posting it: by running the code or by reading its callers and tests, what each way confirms, misses and costs, how a run can mislead, and where a reviewer can run something without changing the files of the pull request. How many problems a review finds is in [pull-requests/code-review.md](code-review.md), and how serious they are is in [pull-requests/severity-of-findings.md](severity-of-findings.md).

## What the sources say

**How tools check a finding**

| Tool | How it checks | What happens to a finding that is not confirmed |
|---|---|---|
| pstack's `interrogate` skill | Every finding needs a run against the real code. This leaves out style, naming, structure and risks that need a future change. A lead agent repeats each command | Dropped. The report gives the number and the reasons |
| pstack's rules for findings of Bugbot | By reading. A plausible problem with correctness, security or a race is fixed without a run | A person is asked when in doubt |
| Claude Code Review | By reading only. A step compares the finding with the code, and the review does not build or run the code | Filtered out |
| `/code-review ultra` | Each finding is "independently reproduced and verified", in a cloud sandbox. How is not described | Not said |
| Anthropic's `/security-review` command | By reading only. It tells the agent not to run commands to reproduce a problem | Dropped if the confidence is low |
| Codex Security | By a run where possible | Kept. The documentation says to look closer before dismissing it |
| `code-review-and-quality` in agent-skills | Against the callers, guards and tests that reach the changed code | Dropped if these rule it out. For one that is neither confirmed nor ruled out, we found no rule |

**What a run confirms and misses**

- In a study of 76 alerts from a static analyser on C code, a valid run confirmed 18 of 30 real flaws and none of 27 false alarms. The authors call a missing run only weak evidence that an alert is false.
- In a study named AnyPoC, agents had to prove 96 true and 96 false bug reports about large systems such as Firefox:

  | Agent | False reports rejected | True reports with a valid proof | Cost of each report |
  |---|---|---|---|
  | Claude Code with Claude Opus 4.5 | 4 of 96 | 43 of 96 | $2.42 |
  | Codex with GPT-5.2-Codex | 14 of 96 | 47 of 96 | $1.26 |
  | AnyPoC with Claude Opus 4.5 | 82 of 96 | 62 of 96 | $5.02 |
  | AnyPoC with GPT-5.2-Codex | 92 of 96 | 61 of 96 | $2.61 |

- On SWT-bench Verified, where an agent writes a test that shows a known bug, Claude Code succeeded in 87.8% of the cases with Claude Opus 5.5 and in 75.8% with Claude Sonnet 5.5.
- c-CRAB is a benchmark made from 1,313 review comments by people. In the end, 234 comments had a validated test. Only 42 of these tests run the code. The other 192 inspect its text.

**How a run can mislead**

- In the AnyPoC study, Claude Code and Codex without its extra steps claimed a proof for 92 and 82 of the 96 false reports. About half of their proofs for true reports were invalid too.
- One study let a Codex reviewer run code in 300 reviews of small programs. It used commands in 171. In 168 of them, it replaced the program with its own repaired version and ran only that. It rejected 18.2% of the correct programs.
- In a study of exploits written by models, 116 looked valid when they ran, but 44% of these did not reach the known weak place in the code.

**What reading confirms and misses**

- In the AnyPoC study, 71.8% of the rejections of false reports came from a first step that only reads the code, on average over the two models. The variant that rejected more in this step also lost more true reports.
- Claude Sonnet 4 with SWE-agent judged 1,411 real weaknesses by reading and called 22.25% of them false alarms.
- In SWR-Bench, people sorted 100 of the 1,101 false alarms that one review tool gave with Gemini 2.5 Pro. In 48% of them, the tool had ignored logic in the code around the change.
- More context does not help by itself. In SWR-Bench, an agent that could explore the repository had an average precision of 9.11%, and a plain prompt 9.22%. In SWE-PRBench, all eight models scored lower when code around the change and test signatures were added to the prompt.
- GitHub gave Copilot code review better tools to explore a repository. Reviews first cost more and found fewer problems. New instructions told it to start from the diff, ask a narrow question, search for callers and read only the ranges that matter. The average cost then fell to about 20% below that of the old version, without a sign of lower quality that would have stopped the release.

**Where to run something**

- Git's manual suggests a throwaway worktree without a branch for tests that should not disturb other work. By default, all worktrees share their branches and the configuration of the repository.
- By default, Claude Code starts the worktree of a subagent from the default branch, not from the branch of a pull request.

**Code from someone else**

- GitHub Security Lab says to treat a pull request from outside as untrusted input. An attacker can hide code in a build script, in a new test or in an install script of an npm package.
- Anthropic's action for GitHub checks by default that the author of a pull request has write access before it runs.

## What we observed

**Our own reviews.** On 2026-12-30, we counted the labelled comments on lines and files in the pull requests of this repository, up to number 201:

- 395 comments started a thread with a label, and 114 of them were `(blocking)`.
- Ten were about a file that is not Markdown: scripts, their tests and settings, in pull requests 30, 48, 50, 58, 68 and 69. For eight of them, the reviewer described a run that showed the problem. No rule had asked for it. All ten led to a fix.
- Six of these ten were `(blocking)`. At least six more `(blocking)` comments were about a command in a document that gave a wrong or incomplete result, in pull requests 60, 102, 123, 180 and 182. We did not sort all comments on documents, so there can be more.
- Reviewers also ran commands from documents, mostly in a copy or a made-up repository. In [pull request 180](https://github.com/vasapolrittideah/wongchon/pull/180), such a run showed that a check in `conventions/vulnerability-reports.md` missed a commit in three cases.

**Copies in a temporary folder.** On the same day, with Git 2.54.0 on macOS:

- All 34 tests of this repository passed in a clone made with `git clone --shared`, and in a folder made with `git archive`. Making the clone took less than a second. A new file in the clone did not show up in the original worktree.
- In a made-up repository, a stash, a branch and a setting that were made in a second worktree appeared in the original too. We did not see this with a clone or with `git archive`.
- A second worktree had none of the installed packages, and `git worktree remove` needed `--force` once it held a new file.

**A trial of our rules.** On the same day, one new agent with Claude Opus 5.6 reviewed a made-up pull request with the first version of the rules in `REVIEW.md`. The change had three short Python files, one real fault and one apparent fault that a caller prevents:

- It showed the real fault with a test in a copy made with `git archive`, and gave the command, the result and the expected result from the issue. It dropped the apparent one after it had read the caller. The made-up repository was unchanged afterwards, and the copy was gone.
- The whole review used about 99,000 tokens and made 8 calls of a tool, some with several commands. Reading the rules is part of this. The share of the run is not known.

## Limits of the evidence

- We found no study that compares the same reviewer with and without a rule to run each finding, none that measures reading the callers and the tests by itself, and none that compares what to do with a finding that a run cannot show.
- The study of alerts is small, and its alerts came from a static analyser and not from a review. AnyPoC gave its agents finished bug reports about large systems. Half of its false reports came from ones that AnyPoC had rejected before, which favours it. Its costs do not show what a run costs in a review of a small change.
- SWT-bench starts from a written issue and uses well-known Python projects that a model may have seen in training. It judges a test with the real fix, which a reviewer does not have.
- c-CRAB left out comments for several reasons, so its numbers do not show which share of all review comments a run could confirm.
- The study with a Codex reviewer used one agent and short programs. The studies of exploits and of weaknesses are about security, with older models.
- The largest group of false alarms in SWR-Bench is wider than callers that already prevent a problem. The scores in SWE-PRBench come from a model as the judge, and the context was put in the prompt instead of being looked up.
- The companies describe their own tools. GitHub gives no rate of false alarms.
- We read only the parts of the studies and pages that these statements rely on.
- Our trial was a single review of a change made for it, so it shows that an agent can follow the rules and not what they bring. The fault was easy to find and to run, and the code needed no packages.
- Our count covers one repository with almost only documents. One agent sorted the comments. That each finding was real is taken from the reply that says it was fixed.

## Sources

Read on 2026-12-30 by two research subagents. The agent that wrote this file compared the statements with the text of the original pages.

- Tools: pstack's [`interrogate` skill](https://github.com/cursor/plugins/blob/main/pstack/skills/interrogate/SKILL.md) and [rules for findings](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/references/bugbot-triage.md), [Claude Code Review](https://code.claude.com/docs/en/code-review), [`/code-review ultra`](https://code.claude.com/docs/en/ultrareview), [the `/security-review` command](https://github.com/anthropics/claude-code-security-review/blob/main/.claude/commands/security-review.md), [Codex Security](https://learn.chatgpt.com/docs/security/faq), [`code-review-and-quality`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/code-review-and-quality/SKILL.md), and [GitHub on the tools of Copilot code review](https://github.blog/ai-and-ml/github-copilot/better-tools-made-copilot-code-review-worse-heres-how-we-actually-improved-it/)
- Studies: [alerts of a static analyser](https://arxiv.org/abs/2607.09979), [AnyPoC](https://arxiv.org/abs/2604.11950), [SWT-bench](https://swtbench.com), [c-CRAB](https://arxiv.org/abs/2603.23448), [reviewers of small programs](https://arxiv.org/abs/2611.39209), [exploits written by models](https://arxiv.org/abs/2602.04165), [real weaknesses called false alarms](https://arxiv.org/abs/2601.22952), [SWR-Bench](https://arxiv.org/abs/2509.01494), [SWE-PRBench](https://arxiv.org/abs/2603.26130)
- Copies and code from others: [Git worktrees](https://git-scm.com/docs/git-worktree), [worktrees in Claude Code](https://code.claude.com/docs/en/worktrees), [GitHub Security Lab on pull requests from outside](https://securitylab.github.com/resources/github-actions-preventing-pwn-requests/), [Anthropic's action for GitHub](https://github.com/anthropics/claude-code-action/blob/main/docs/security.md)

## Used by

- [Proving a finding about code](../../../REVIEW.md#proving-a-finding-about-code) in `REVIEW.md`
- The notes for step 6.2 in [ROADMAP.md](../../../ROADMAP.md)
- [ADR-0003](../../decisions/0003-adapt-parts-of-agent-skills.md#an-idea-for-the-review)
