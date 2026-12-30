# Releases and release notes

How a GitHub release, its tag and its draft belong together, what starts when a tag or a release appears, when a version of a package can be installed and whether it can be taken back, what projects check and show before a release, how they track one, what release notes hold, how release-please writes them, and what differs for a fix to an older version. How a version is numbered and how its tag is named are in [another file](version-numbers-and-tags.md), and how a Claude Code plugin reaches people is in [a third](../agents/claude-code-plugin-dependencies-and-updates.md).

## What the sources say

**Releases on GitHub**

- A release is based on a Git tag. If the tag does not exist yet, GitHub makes it from the branch or commit in `target_commitish`, which is the default branch unless someone names another.
- `gh release create` therefore makes a missing tag from the latest state of the default branch. `--verify-tag` stops it instead, if the tag is not on GitHub yet.
- Only people who can push see a draft. Drafts and versions marked as a pre-release cannot be the "latest" release.
- The sources describe the default for "latest" in different ways: the API marks every newly published release, and `gh` decides by date and version. An open report from 2025 says that `gh` ignored `--latest=false`.
- With immutable releases, nobody can change the tag or the attached files after the release is published. The title and the notes can still be edited. The setting is off by default. A deleted immutable release does not free the name of its tag.
- Rulesets, which can protect tags too, exist on GitHub's Free plan only for public repositories.
- GitHub's notes that are made automatically list merged pull requests and contributors. GitHub says to check that they hold all the information that is wanted, and only that.

**What starts by itself**

- Pushing a tag starts a workflow, but not if more than three tags are pushed at once. Saving a draft starts none.
- A tag or a release that a workflow makes with `GITHUB_TOKEN` does not start another workflow.
- A GitHub environment can make a job wait until a person approves it. On the plans Free, Pro and Team, this exists only for public repositories. People can approve their own job unless a setting prevents it.

**Packages**

| Registry | When people can install a version | Taking it back |
|---|---|---|
| npm | At once after a direct publish. With staged publishing, only after a maintainer has approved it with a second factor | Within 72 hours if no public package depends on it, and later only under narrow conditions. The number can never be used again |
| crates.io | After the index has it, which `cargo publish` waits for | A publish is generally permanent. A yank only stops new projects from using it |
| PyPI | We did not look for it | A yank is offered as the alternative to deleting it |

- Trusted publishing on npm uses access that lasts a short time in place of a stored token.

**What "released" means**

- Google's workbook calls a release successful if it was made available to customers without severe defects.
- Thoughtworks separates a deployment, which puts a change on the infrastructure, from a release, which gives a feature to users.
- After a release, Node.js opens the download pages and checks files and version numbers. Google's dotprompt installs the exact version from PyPI, tries up to 20 times with 30 seconds between, and runs it.

**Before a release**

| Project | What is checked or shown |
|---|---|
| Homebrew | No open issue marked as a blocker. A command shows the notes and the number first, then makes a draft. A maintainer confirms both and publishes |
| Node.js | A pull request with the changelog. A test run shows that the last commit is ready. Nobody pushes the tag before being ready to finish the other steps |
| Kubernetes | Blocking issues, and a green signal on the day of the release |
| WooCommerce | Open findings with a verdict for each, a way back, the changelog, and a recorded decision: go, no-go, or go with conditions |
| release-please | A pull request with the number and the changelog. Merging it is the approval |

- Google advises running the tests again on a release branch, because after a cherry-pick it can hold a version of the code that exists nowhere on `main`.
- In DORA's survey of 2019, people whose organisation needed approval from an outside body or a senior manager were 2.6 times more likely to be low performers. It found no evidence that a more formal approval goes with fewer failed changes (page 50). With a clear process for changes, people were 1.8 times more likely to be elite performers (page 52).

**Tracking a release**

- Kubernetes, dplyr and diffpy open an issue with a checklist for each release. The template for dplyr's says that it keeps track of where the work is and informs people who watch.
- swift-metrics uses only the milestone and a written process. It moves open issues to the next milestone, closes the current one, and then tags the commit.

**Release notes**

- Keep a Changelog says that a changelog is for humans, and calls a dump of the commit log a bad idea. If nothing else, it should list deprecations, removals and breaking changes. It prefers a file over GitHub Releases, whose text is hard to move elsewhere.
- Kubernetes asks for a note on every change that users or operators can see, with what they have to do, if anything. Homebrew asks for the purpose and the effect on users.
- Node.js keeps files with the changelog and copies the entry into the release on GitHub.
- Of 251 GitHub issues about what release notes say, 157 (62.55%) were about something missing or unneeded, and 94 (37.45%) about something wrong. The most common were wrong or broken links with 48 (19.12%), and breaking changes that were left out with 31 (12.35%) (Wu et al., figure on page 5).
- In a test with 17 people, notes written with a language model got 4.00 of 5 points for completeness, and the projects' own notes 3.71. For conciseness, they got 3.35 against 3.68 (SmartNote, Table 2).
- If a release fixes a vulnerability, GitHub says to publish a security advisory. Node.js starts such notes by saying that this is a security release.

**Notes written by release-please**

- By default, it writes `CHANGELOG.md` in a pull request that also raises the number, and makes a release on GitHub after the merge. Both come from the same generated text. The release takes it from the description of the merged pull request. Either one can be turned off.
- The text holds the subjects of the commits, grouped by type. Of a body, it shows only what follows `BREAKING CHANGE:`. By default it shows `feat`, `fix`, `perf` and `revert`, and leaves out the other types. If only such other commits exist, it opens no pull request.
- A block between `BEGIN_COMMIT_OVERRIDE` and `END_COMMIT_OVERRIDE` in the description of a merged pull request takes the place of its commit message the next time the tool runs. It could say what users have to do. This is our conclusion.
- If the description of the open release pull request differs from the newly generated text, the tool replaces it. A correction by hand can therefore be lost.
- The action makes the tag and the release in the first run after the merge. `skip-github-release` turns that off, and the documentation names splitting the two steps as its use. The command-line version has a command for each step.
- If something else makes the tag, the merged pull request keeps a label that stops the next run until someone changes it.

**Fixes to older versions**

- Kubernetes fixes `master` first, then cherry-picks to the newest release branch that is supported, and then to older ones, so that nobody loses the fix by updating.
- npm gives a published version the tag `latest` unless `--tag` names another. It refuses to do so by itself if a higher version exists. changesets calls the tag for an older line "really important", because people would otherwise install that line by default.
- Node.js does not mark such a release as the latest one on GitHub.

## Limits of the evidence

- What projects do shows how some work, not that it helps. Most of these are much larger than the work of one person.
- DORA's survey shows what occurs together, not what causes it. It is about approval from outside a team, not about owners who approve their own release.
- We found no study on how one person or a small team approves a release, on agents that prepare one, or on how often notes written by a language model say something untrue.
- GitHub's documentation does not say when the tag of a draft is made, or whether immutable releases depend on the plan.
- We ran none of these commands for this file. What it says about release-please comes from the documentation and the code of the tool. A later trial is in [release-tools.md](release-tools.md#what-we-observed).

## Sources

Read on 2026-12-30 by two research subagents. We then compared the statements that quote a rule, a limit or a number with the text of their sources.

- GitHub releases: [about releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases), [REST API](https://docs.github.com/en/rest/releases/releases), [immutable releases](https://docs.github.com/en/code-security/concepts/supply-chain-security/immutable-releases), [turning them on](https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/establish-provenance-and-integrity/prevent-release-changes), [notes made automatically](https://docs.github.com/en/repositories/releasing-projects-on-github/automatically-generated-release-notes), [plans with rulesets](https://github.com/github/docs/blob/main/data/reusables/gated-features/repo-rules.md), [the code of `gh release create`](https://github.com/cli/cli/blob/trunk/pkg/cmd/release/create/create.go) and [the report on `--latest=false`](https://github.com/cli/cli/issues/10695)
- GitHub Actions: [events](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows), [`GITHUB_TOKEN`](https://docs.github.com/en/actions/concepts/security/github_token) and [environments](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments)
- npm: [staged publishing](https://docs.npmjs.com/staged-publishing), [its announcement](https://github.blog/changelog/2026-05-29-staged-publishing-and-new-install-time-controls-for-npm/), [unpublishing](https://docs.npmjs.com/policies/unpublish), [trusted publishing](https://docs.npmjs.com/trusted-publishers), [tags](https://github.com/npm/cli/blob/latest/docs/lib/content/commands/npm-dist-tag.md) and [the code of `npm publish`](https://github.com/npm/cli/blob/latest/lib/commands/publish.js)
- Other registries: [Cargo](https://doc.rust-lang.org/cargo/reference/publishing.html), [`cargo publish`](https://doc.rust-lang.org/cargo/commands/cargo-publish.html) and [PyPI](https://docs.pypi.org/project-management/yanking/)
- Google: [release engineering](https://sre.google/sre-book/release-engineering/), [canary releases](https://sre.google/workbook/canarying-releases/) and [the workflow of dotprompt](https://github.com/google/dotprompt/blob/main/.github/workflows/publish_python_dotpromptz_package.yml)
- Release processes: [Homebrew](https://github.com/Homebrew/brew/blob/main/docs/Releases.md), [Node.js](https://github.com/nodejs/node/blob/main/doc/contributing/releases.md), [WooCommerce](https://developer.woocommerce.com/docs/contribution/releases/readiness/), [swift-metrics](https://github.com/apple/swift-metrics/blob/main/RELEASING.md), and Kubernetes on [cutting a release](https://github.com/kubernetes/sig-release/blob/master/.github/ISSUE_TEMPLATE/cut-release.md), [cherry-picks](https://github.com/kubernetes/community/blob/master/contributors/devel/sig-release/cherry-picks.md) and [notes](https://github.com/kubernetes/community/blob/master/contributors/guide/release-notes.md)
- Issues for a release: [Kubernetes](https://github.com/kubernetes/sig-release/issues/3159), [dplyr](https://github.com/tidyverse/dplyr/issues/7826), [the template for it](https://github.com/r-lib/usethis/blob/main/R/release.R) and [diffpy](https://github.com/diffpy/diffpy.utils/issues/394)
- release-please: [its introduction](https://github.com/googleapis/release-please/blob/main/README.md), [its settings](https://github.com/googleapis/release-please/blob/main/docs/manifest-releaser.md), [its commands](https://github.com/googleapis/release-please/blob/main/docs/cli.md), its code [for the text and the release](https://github.com/googleapis/release-please/blob/709df69c70609f7125b44a868e6a0298f512f054/src/strategies/base.ts) and [for updating a pull request](https://github.com/googleapis/release-please/blob/709df69c70609f7125b44a868e6a0298f512f054/src/manifest.ts), [the types that it shows](https://unpkg.com/conventional-changelog-conventionalcommits@6.0.0/writer-opts.js), and its [action](https://github.com/googleapis/release-please-action/blob/main/README.md)
- Others: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), [Thoughtworks](https://www.thoughtworks.com/en-us/radar/techniques/decoupling-deployment-from-release) and [changesets on older versions](https://github.com/changesets/changesets/blob/main/docs/guide/backporting-changes.md)
- Research: [DORA 2019](https://dora.dev/publications/pdf/state-of-devops-2019.pdf), [release note issues on GitHub](https://arxiv.org/pdf/2203.15592) (Wu et al.) and [SmartNote](https://arxiv.org/pdf/2505.17977)

## Used by

- The rules for releases in [conventions/releases.md](../../../conventions/releases.md)
- [ADR-0007](../../decisions/0007-one-yes-for-a-release-and-a-branch-stable.md)
