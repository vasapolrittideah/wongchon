# Cancelled work

What happens when work is cancelled after a part of it is done: what GitHub does with the sub-issues and with the commits of a deleted branch, what other processes do with an accepted design document, and what is known about documents and code that are left behind.

## What the sources say

**Parent issues and sub-issues**

- GitHub's pages on [adding](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/adding-sub-issues) and [browsing](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/browsing-sub-issues) sub-issues describe no automatic closing, neither of the sub-issues with the parent nor of the parent with its sub-issues.

**Commits of a deleted branch**

- GitHub [keeps the commits of a pull request](https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/checking-out-pull-requests-locally) under `refs/pull/`, which nobody can change. The branch of a closed pull request [can be restored](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-branches-in-your-repository/deleting-and-restoring-branches-in-a-pull-request).
- Without a pull request, nothing promises that a commit stays. An [article by GitHub from 2022](https://github.blog/engineering/architecture-optimization/scaling-gits-garbage-collection/) says that GitHub normally does not remove the commits of a branch that was deleted without a merge, but sometimes does.

**Design documents that were accepted and then dropped**

| Process | What happens to the document | Where the reason is |
|---|---|---|
| [Kubernetes enhancement proposals](https://github.com/kubernetes/enhancements/blob/master/keps/sig-architecture/0000-kep-process/README.md) | It stays, with the status `withdrawn` | We found no field that has to hold it |
| [Python enhancement proposals](https://peps.python.org/pep-0001/) | It stays, with a new status | A header links to the decision |
| [Rust RFCs](https://github.com/rust-lang/rfcs/blob/master/README.md) | The process names no such state | In [one case](https://github.com/rust-lang/rfcs/blob/master/text/2115-argument-lifetimes.md), a note at the top links to the reasons in an issue |
| [OpenSpec](https://github.com/Fission-AI/OpenSpec/blob/main/docs/cli.md) | It can be archived without being applied | Nowhere. A [user asks](https://github.com/Fission-AI/OpenSpec/issues/2202) for a state of its own with a reason, because dropped changes look finished |
| [spec-kit](https://github.com/github/spec-kit/blob/main/docs/how-to/persisting-specs.md) | The page covers only finished work | The page says to save lasting decisions elsewhere first |

**Parts that were already merged**

- Kubernetes withdrew [KEP-3063](https://github.com/kubernetes/enhancements/blob/master/keps/sig-node/3063-dynamic-resource-allocation/README.md) after a part was built, and removed all its code.
- Rust dropped one part of an accepted RFC and kept the rest. The issue for it [stayed open while the code was still there](https://github.com/rust-lang/rust/issues/44524#issuecomment-1034094520).
- Code that nobody uses can do harm much later. At Knight Capital, a deployment in 2012 started a function that had not been used since 2003, and the [loss was over $460 million](https://www.sec.gov/litigation/admin/2013/34-70694.pdf). That function was retired, not cancelled halfway.

What a document that is out of date does to an agent is in [documents/requirements-after-a-merge.md](../documents/requirements-after-a-merge.md).

## What we observed

A research subagent read public repositories through GitHub's API on 2026-12-29, and changed nothing:

- Of 30 parent issues that were closed as completed, 7 still had open sub-issues, such as [one in `microsoft/aspire`](https://github.com/microsoft/aspire/issues/21060). Closing a parent therefore does not close them.
- In all 13 parents where it could be checked, the progress counted a sub-issue closed as not planned as completed. In [one in `grafana/grafana`](https://github.com/grafana/grafana/issues/135460), 13 of 18 count as completed, and 8 of those 13 were not planned.
- Three pull requests in `cli/cli` that were closed without a merge in 2019 still have their commits.
- For branches deleted without a pull request, the result was mixed. In `vercel/next.js`, 21 of 25 old commits were gone. In three other repositories, the commits that were tried were still there.

## Limits of the evidence

- We found no study on documents of cancelled work that misled people or agents, or on what happens to merged code when a feature is cancelled halfway. A few searches were made.
- No parent that was closed as not planned and had open sub-issues was found, so that this case also closes nothing is a guess.
- The three processes that keep the document use it as a permanent archive. Ours are deleted when the work is done, so their choice does not carry over by itself.
- We do not know why the commits in `vercel/next.js` were gone, or whether a fork kept the others.

## Sources

Read on 2026-12-29 by a research subagent. The author agent checked the counts for `microsoft/aspire` and `grafana/grafana`, the three pull requests in `cli/cli`, the note in KEP-3063, the comment on the Rust issue, the page on restoring a branch and the article on garbage collection. It did not check the other pages again. The links are beside the statements.

## Used by

- The rules for cancelled work, which [issue #174](https://github.com/vasapolrittideah/wongchon/issues/174) adds
