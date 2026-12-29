# Spec: the merge of a fix from a private fork

For [issue #181](https://github.com/vasapolrittideah/wongchon/issues/181). The plan is in [plan.md](plan.md).

## To confirm

1. **How does the maintainer get past the ruleset?** Our ruleset on `main` blocks the merge, because the check named `check` can never run in a private fork and nobody may bypass the ruleset. It must be possible to merge a real fix. If the choice is wrong, either `main` is open for longer than needed, or attackers see a fix before it is merged.

   | Option | For | Against |
   |---|---|---|
   | **A. A short bypass.** The agent asks, puts the admin role on the bypass list, the maintainer merges, and the same command empties the list again after the merge or after 15 minutes | Worked in our test. The fix stays private until the merge, and the rest of the ruleset stays as it is | For some minutes, the account of the maintainer, which the agents use too, can push to `main` without a check |
   | **B. Admins can always bypass** | Nothing to do at the merge | Every agent that uses the account of an admin could always bypass every rule on `main` |
   | **C. A public pull request** with the finished fix | The check runs, and `main` gets our usual commit | Everyone can read the fix while the check runs, before it is merged |

   Proposed: A.

2. **What happens to the commits of the branch before the merge?** The whole message of every commit goes into the body of the commit on `main`, also of a `wip:` commit, and everyone can open the commits themselves by their ID after the merge. If the choice is wrong, notes about the weakness become public for good.

   | Option | For | Against |
   |---|---|---|
   | **A. One clean commit.** After the review, the agent makes one commit of the branch and force pushes it in the private fork | `main` gets one readable message. The replaced commit could not be opened in the public repository in our test | An exception to the rule never to rewrite a pushed commit, and three more commands |
   | **B. Leave the commits,** and write each message so that it can be public | No force push | One careless message is public for good, and the message on `main` is long and holds `wip:` |

   Proposed: A.

## What the agent filled in

- **The first line of the body repeats the subject.** GitHub drops the subject of a single commit, so `main` would not say what changed in our format. The other option was to accept that.
- **The agent runs the command for the bypass, and the maintainer presses the button.** The maintainer decides the merge in any case, and the command closes the bypass even if nobody comes back to the page. The other option was to have the maintainer change the ruleset on the website, where it is easy to forget to change it back.
- **The command waits 15 minutes.** This is a guess. Our merges took one to three minutes.
- **The commit on `main` stays as GitHub made it.** Correcting its subject would need a force push to `main`.
- **No script in `scripts/`.** That folder only checks the rules of this repository, and the structure of the plugin is not decided yet. The command is in the rules, as the other settings are.

## What a prototype showed

**The question:** what happens when the maintainer merges a fix on the page of an advisory in a repository with our settings and our ruleset on `main`, and what does the commit on `main` then contain?

It goes beyond the [limits for prototypes](../../../conventions/prototypes.md#the-limits), because it uses GitHub, an outside service, and changes the settings of a repository. The repository is [wongchon-ruleset-test](https://github.com/vasapolrittideah/wongchon-ruleset-test), which we made for the [test of the ruleset](../../research/repository-settings/rulesets-force-pushes-merge-methods-and-api.md#what-we-observed) and which already has our ruleset. @vasapolrittideah said yes to this test on 2026-12-29: setting the merge and squash settings to ours, two made-up draft advisories with private forks, and the admin role on the bypass list for a short time. The maintainer presses the merge button.

What we knew before it, on 2026-12-29:

- In a sample of 164 public commits with the subject `Merge commit from fork`, all 55 in the 32 repositories that allow no merge commits today had one parent, as after a squash. In repositories with our squash settings, the body still held the messages of the commits.
- GitHub's documentation says that the rules of the branch are not enforced for such a merge. [One maintainer](https://github.com/ydafy/Selene-project/issues/967) with a ruleset like ours could not merge until the admin role could bypass it in the mode `always`. The mode `pull_request` did not help.

**What we planned to try:**

1. A fix with several commits, one of them `wip:`, while nobody can bypass the ruleset.
2. The same fix with the admin role on the bypass list, first in the mode `pull_request`, then `always`.
3. A second fix whose branch has only one commit.

| Result | Choice |
|---|---|
| The merge is blocked in 1 | The normal steps include a short bypass, with the narrowest mode that works |
| The merge works in 1 | The bypass is only a way out for when GitHub blocks the merge |
| The body on `main` has every message of the branch in 2 | The agent makes the branch one clean commit before the merge, or keeps every message fit to be public. The person chooses |
| The commit from 3 has the message of the one commit, with or without its subject | It decides how that one commit is written, so that `main` says what changed |
| `main` gets a merge commit with two parents | The rules say that every commit of the branch becomes public on `main` |

**What was tried and what came out,** on 2026-12-29, with the settings and the ruleset of this repository. The maintainer pressed the button:

| Bypass list | Page of the advisory | Result |
|---|---|---|
| Empty | The button is disabled: "These changes may only be merged by someone that can bypass branch protections." | Blocked |
| Admin role, mode `pull_request` | The same, after a reload | Blocked |
| Admin role, mode `always` | A checkbox "Merge and bypass branch protections" | Merged. The record of the ruleset says that `required_status_checks` failed and the other three rules passed |

| Branch | Commit on `main` | Which commits of the branch can be opened in the public repository without signing in |
|---|---|---|
| Three commits, one of them `wip:` | [c875daf](https://github.com/vasapolrittideah/wongchon-ruleset-test/commit/c875daf79d0b1405c239a2dddd9d34523d682e61): one parent, subject `Merge commit from fork`. The body has the whole message of all three. The title and the text of the pull request are not used | The two that we tried, with `wip:` among them |
| One commit, after a force push that replaced two | [af50635](https://github.com/vasapolrittideah/wongchon-ruleset-test/commit/af50635968f332e32dfcb6aab02f8187f1cd060c): one parent, the same subject. The body has the body of the one commit, without its subject | The one commit, but only after the merge. The last of the replaced commits could not be opened |

- The page offered no choice of a merge method and no field for the message.
- `gh pr create`, `gh pr view` and a force push work in the private fork.
- A `PUT` to the ruleset with only `bypass_actors` changed the list and left the rules as they were.
- The code was only made-up text in files. The important line, for the bypass, was `{"bypass_actors":[{"actor_id":5,"actor_type":"RepositoryRole","bypass_mode":"always"}]}`. The ruleset and the settings of the test repository are back to what they were.

**What the result does not prove:** what happens in an organisation, in a repository with other settings, or after GitHub changes this page. We did not see whether a replaced commit becomes public later, such as when the advisory is published.

## Requirements

1. The rules say that `main` gets one squashed commit with the subject `Merge commit from fork`, what is in its body, and that this comes from our test on 2026-12-29.
2. The rules say that the messages and the commits of the branch become public with the merge.
3. After the review and before the merge, the agent makes one commit of the branch. It contains the latest `main`, has the same content as the reviewed branch with that `main`, and its body starts with the subject.
4. `mise run check` and the scan for secrets pass on that commit, except for a failure that `main` has too.
5. The rules say that the ruleset blocks the merge, and give the steps with a command for a short bypass. The agent asks the maintainer before it opens the bypass.
6. The bypass closes by itself after the merge, after 15 minutes, or when the command is stopped. The agent checks that the list is empty and that only the fix was added to `main`. If the list cannot be emptied, it tells the maintainer at once.
7. What must not happen: the bypass is never opened for any other merge, nobody pushes to `main` while it is open, and it is never left open while the agent waits for an answer.
8. What must not change: the ruleset has an empty bypass list at all other times, no pushed commit is rewritten anywhere else, and a public pull request still gives our usual commit.
9. Edge cases: the maintainer is not ready in time, the bypass was already open, `main` moves before the merge, and the merge gives a commit with two parents.
10. No rule or research file still says that we do not know which commit the merge gives, or that GitHub does not apply the ruleset to it.

## Design

- **`conventions/vulnerability-reports.md`:** correct steps 4 to 6 of "Fixing it in private". Two new sections hold the details: "One commit before the merge" and "Merging past the ruleset". The paragraph that says that we have not tried the steps says what we have tried instead.
- **`conventions/merging.md`, `conventions/commits.md` and `conventions/repository-settings.md`:** one short exception each, with a link to those sections.
- **`docs/research/security/private-vulnerability-reporting.md`:** the test, the sample, the reports of others, and the corrected limits.
- **`docs/research/repository-settings/rulesets-force-pushes-merge-methods-and-api.md`:** that a `PUT` with only `bypass_actors` keeps the rules.

## Risks

- **The bypass stays open,** such as when the computer goes to sleep or loses its connection. Every agent with the account of the maintainer could then push to `main`. The command closes it in every way that it can end by itself, the agent checks the list afterwards, and the maintainer gets the command to close it by hand.
- **Something else reaches `main` while it is open.** The agent compares the parent of the new commit with the last commit before.
- **The force push loses work.** The agent keeps the ID of the old commit and compares the two, which must show no difference.
- **GitHub changes how the merge works.** The rules say when and how we tested it, and what to do if a commit has two parents.
- A revert of this change puts the old rules back. It does not take back what a merge under these rules has made public.
