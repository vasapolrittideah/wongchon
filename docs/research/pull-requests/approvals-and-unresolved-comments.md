# Pull request approvals and unresolved comments

What GitHub's ruleset settings for approvals, new commits after an approval, and unresolved comments do, and which of them still work when no approval is required.

## What the sources say

**With no approval required**

| Setting | What it does | With 0 approvals |
|---|---|---|
| `required_approving_review_count` | Sets how many approvals a merge needs | Changes still need a pull request, but nobody has to approve it |
| `dismiss_stale_reviews_on_push` | Cancels an approval when the diff changes | Nothing depends on the approval, so it does not affect the merge. This is our conclusion |
| `require_last_push_approval` | Someone other than the person who pushed last must approve | Probably still asks for that approval. GitHub's announcement from 2022 says so for classic branch protection |
| `required_review_thread_resolution` | Every conversation on code must be resolved | Still blocks the merge, see [below](#what-we-observed) |
| `require_extra_approval_for_unattributed_changes` | Asks for one more approval for some pull requests by Copilot | No effect, according to GitHub. See [tooling/github-actions-and-required-checks.md](../tooling/github-actions-and-required-checks.md) |

**Approvals**

- Authors cannot approve their own pull request. One person who works alone, with an agent on the same account, can therefore never meet a required approval.
- "Request changes" blocks a merge as soon as a rule requires a pull request, if the reviewer has write access. That reviewer must then approve, or someone with write access must dismiss the review.
- A person can be allowed to bypass a ruleset for pull requests only. This skips every rule in that ruleset, also the required check. An agent on the same account could use it too.

**New commits after an approval**

- With `dismiss_stale_reviews_on_push`, GitHub compares the diff with the one that was approved. It names new commits, the "Update branch" button and another merged pull request as things that can change it.

**Unresolved comments**

- GitHub's API describes the setting as covering "all conversations on code". The page on rulesets says "all comments".
- Whoever opened the pull request can resolve a conversation, and so can anyone with write access. GitHub does not check who wrote the comment, so an agent on a person's account can also resolve that person's comments.
- `gh` has no command for resolving. It takes the mutation `resolveReviewThread` in GitHub's GraphQL API, which a Claude Code cloud session cannot reach with `gh`.

## What we observed

On 2026-12-27 we read public pull requests through GitHub's API, and changed nothing:

- **Unresolved comments block with 0 approvals.** The repository `browseros-ai/BrowserOS` requires no approvals and no checks, but all conversations to be resolved. Pull requests [4083](https://github.com/browseros-ai/BrowserOS/pull/4083) and [4070](https://github.com/browseros-ai/BrowserOS/pull/4070) had passed their checks and were blocked, with one and two open conversations.
- **An outdated conversation seems to count too.** In the same repository, [4085](https://github.com/browseros-ai/BrowserOS/pull/4085) was blocked with only an outdated one open. [4100](https://github.com/browseros-ai/BrowserOS/pull/4100) had none open and was not blocked. A check had failed in both.
- **The extra approval for Copilot does not seem to cover other apps.** The setting is on in `PostHog/posthog` and `vitejs/vite`, which require one approval. The last ten merged pull requests by the `claude` app in the first, and by Renovate in the second, each had one approval.
- **Our own comments are nearly all resolved already.** In the 30 pull requests merged last in this repository, 97 conversations were on code. One was still open, and it was `(non-blocking)`.

## Limits of the evidence

- We tested no setting ourselves. We saw the rules as they are today, not as they were when each pull request was merged, and cannot see whether someone used a bypass.
- That an outdated conversation blocks comes from one pull request.
- We found no repository that combines `require_last_push_approval` with 0 approvals, so we do not know whether it blocks there.
- A research subagent compared a few approvals before and after "Update branch". They stayed when the diff was the same, and were cancelled when even nearby lines had moved. We did not check these cases again.
- We did not test whether the built-in GitHub tools of a cloud session can resolve a conversation. In [our test](../agents/claude-code-cloud-sessions.md#github-commands-in-a-cloud-session), the session reported no such tools, but resolved one through an address that Claude Code adds.

## Sources

Read on 2026-12-27. A research subagent found the pages, and the agent that wrote this file checked the claims against the text of the original pages.

- GitHub on rulesets: [the available rules](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets), [the API's description of each setting](https://github.com/github/docs/blob/main/src/webhooks/data/fpt/repository_ruleset.child-params.json), [bypassing for pull requests only](https://github.com/github/docs/blob/main/data/reusables/repositories/rulesets-branch-tag-bypass-optional-step.md) and [the announcement about the last push](https://github.blog/changelog/2022-10-20-new-branch-protections-last-pusher-and-locked-branch/)
- GitHub on reviews: [requesting changes and approving](https://github.com/github/docs/blob/main/data/reusables/repositories/request-changes-tips.md) and [resolving a conversation](https://github.com/github/docs/blob/main/content/pull-requests/how-tos/review-pull-requests/commenting-on-a-pull-request.md)
- Claude Code: [GraphQL in cloud environments](https://code.claude.com/docs/en/cloud-environments)

## Used by

- [The ruleset on `main`](../../../conventions/repository-settings.md#the-ruleset-on-main) and [before merging](../../../conventions/merging.md#before-merging)
- [Comments](../../../conventions/pull-requests.md#comments) in `conventions/pull-requests.md`
