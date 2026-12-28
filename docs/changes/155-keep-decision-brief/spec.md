# What an issue says about a problem after a merge

The spec for [issue #155](https://github.com/vasapolrittideah/wongchon/issues/155).

## Problem

When a problem appears after a merge, its issue has to say what the [decision brief](../../../conventions/pull-requests.md#the-decision-brief) said about it, or that it said nothing. For one person who works alone, the brief is only in a chat, which may be archived by then. The rule can then not be followed.

## Decision

@vasapolrittideah decided on 2026-12-28 that the brief of a person who works alone is not kept. The issue for the later problem relies on the pull request instead.

@vasapolrittideah accepted this spec and the plan on 2026-12-28.

The option that was not chosen is to post the brief on every pull request, as in a team. It would keep the words of the reviewing agent and let the trial count what the brief missed. It would cost tokens for each pull request, about one to two thousand by a guess that nobody measured, and in a public repository everyone could read the brief.

The second open choice in the issue, where a kept brief goes and in which language, falls away.

## Requirements

1. The issue for a problem after a merge quotes what the pull request that caused it says about the problem under Risks and Verification, or says that neither section mentions it.
2. The rule is the same in a team and for one person. In a team, the brief is still posted on the pull request, because the person who reviews needs it there. The later issue does not have to quote it.
3. If the pull request is not known, cannot be read or has neither section, the issue says so. A pull request that was merged before this change needs nothing special, because its description is still there.
4. The trial counts the problems that Risks and Verification did not mention, in place of those that the brief did not mention.

## Wording

In `conventions/pull-requests.md`, under The human's review:

> **When a problem appears after the merge,** its issue quotes what the pull request that caused it says about the problem under Risks and Verification, or says that neither mentions it. If that pull request is not known, cannot be read or has neither section, the issue says so instead.

In the same file, under The decision brief, after the point on teams:

> **For one person who works alone,** the brief is only in the chat, and nothing later may rely on it.

In `ROADMAP.md`, in the note for Step 6.2 on the decision brief:

> Count the problems found after a merge that neither Risks nor Verification in the pull request mentioned. This measures the pull request and not the brief, which is not kept when one person works alone.

At the end of the same note, because the risk level that the reviewing agent gives is only in the brief too:

> Write down each number that comes from the brief at the merge, such as the two risk levels, because the chat may be gone later.

## Other changes

- `conventions/pull-requests.md`: the reason and the cost, in the paragraph that starts with Why.
- `conventions/handoffs.md`: the rule on opening a new issue after the merge links to the rule above, because an agent that opens such an issue reads that file and may not read the section on the human's review.
- ADR-0005: one consequence, that a warning which only the brief gave is lost when one person works alone.
- `ROADMAP.md`: Step 3.4 is done and Step 4.1 is the current step. No other issue has to be closed first: issue #155 was the only open one on 2026-12-28.
- `REVIEW.md`: no change. It says who writes the brief and in which language, not where it is kept.

## What could go wrong

- The author agent writes Risks and Verification, and the reviewing agent writes the brief. A warning that only the brief gave is lost, so an issue can say that nothing was mentioned although the person was warned in chat.
- The trial can no longer tell whether the brief itself misses problems when one person works alone.
