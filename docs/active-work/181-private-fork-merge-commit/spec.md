# Spec: the merge of a fix from a private fork

For [issue #181](https://github.com/vasapolrittideah/wongchon/issues/181). The other sections follow after the test below.

## What a prototype showed

**The question:** what happens when the maintainer merges a fix on the page of an advisory in a repository with our settings and our ruleset on `main`, and what does the commit on `main` then contain?

It goes beyond the [limits for prototypes](../../../conventions/prototypes.md#the-limits), because it uses GitHub, an outside service, and changes the settings of a repository. The repository is [wongchon-ruleset-test](https://github.com/vasapolrittideah/wongchon-ruleset-test), which we made for the [test of the ruleset](../../research/repository-settings/rulesets-force-pushes-merge-methods-and-api.md#what-we-observed) and which already has our ruleset. @vasapolrittideah said yes to this test on 2026-12-29: setting the merge and squash settings to ours, two made-up draft advisories with private forks, and the admin role on the bypass list for a short time. The maintainer presses the merge button.

What we know without it, on 2026-12-29:

- In a sample of public commits with the subject `Merge commit from fork`, every one in a repository that allows no merge commits today had one parent, as after a squash. In repositories with our squash settings, the body still held the messages of the commits.
- GitHub's documentation says that the rules of the branch are not enforced for such a merge. [One maintainer](https://github.com/ydafy/Selene-project/issues/967) with a ruleset like ours could not merge until the admin role could bypass it in the mode `always`. The mode `pull_request` did not help.

**What we try:**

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
