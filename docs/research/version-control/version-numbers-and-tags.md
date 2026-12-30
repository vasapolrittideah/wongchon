# Version numbers and tags

How a version number is chosen, what counts as a breaking change, what applies before version 1.0.0, how the Git tag of a version is named, and what tools do that work out the number from the commits. The tags of a Claude Code plugin are in [another file](../agents/claude-code-plugin-dependencies-and-updates.md).

## What the sources say

**Semantic Versioning 2.0.0**

- The first number rises for a change that is not compatible with the version before, the second for a new feature that is, and the third if there are only compatible fixes.
- It asks for a declared public API, and calls a change to that API breaking if it is not compatible. It gives no list of examples, and says nothing about a product without an API.
- A released version must never be modified. After a breaking change by mistake, it advises a new version that restores what worked.
- Below 1.0.0, anything may change at any time. It suggests starting at 0.1.0 and raising the second number for each release.
- Software that is used in production should probably be 1.0.0 already. So should an API that users have come to depend on.
- `v1.2.3` is not itself a version, but a common name for the tag of version 1.2.3.

**Calendar versions**

- calver.org recommends a version made from the date for a large or constantly changing scope, for people who should not have to know what a breaking change is, or when dates from outside decide about releases.
- It says that such a version deliberately does not show a breaking change, and asks for a changelog and a policy beside it.
- A calendar version with a zero in front, such as `2026.04`, does not fit the format of Semantic Versioning. One without, such as `2026.4.1`, does. This is our conclusion from the two formats.

**What products call breaking**

| Product | Breaking | Not breaking |
|---|---|---|
| GitLab | Customers have to act so that their workflows are not disrupted, whatever the cause | We found no list |
| Arduino CLI | A command or an option is removed, renamed or behaves differently, or an optional one becomes required. A key in the JSON output is renamed or removed, or a value changes its meaning or format | Text for people, a new command, a new key |
| Sentry CLI | A command or an argument is removed, an argument accepts fewer values, an existing server version is no longer supported | The wording of the output, anything marked as experimental or beta |
| Terraform 1.x | An existing configuration no longer works without changes | A later version may write stored data that an earlier one cannot read |

- Cargo's documentation says that an application has too many possible breaking changes to list, and that authors should decide what they promise.
- We found no written policy for a product that consists mostly of instructions for an agent, such as a Claude Code plugin.

**Before version 1.0.0**

- With the caret, the usual range in npm, `^0.2.3` accepts only a higher third number. Cargo treats the requirement `0.2.3` in the same way, and says that this differs from Semantic Versioning.
- npm's documentation calls breaking changes between 0.2.4 and 0.3.0 a common practice.
- Projects differ on features. In the beta phase of Arduino CLI, a breaking change raised the second number, and features and fixes the third.
- release-please goes to 1.0.0 at a breaking change by default. `bump-minor-pre-major` raises the second number instead, and `bump-patch-for-minor-pre-major` lets a feature raise only the third.
- semantic-release does not support rules of their own for versions below 1.0.0. It recommends versions before a release, such as a beta, for unstable projects.

**The name of the tag**

| Tool | Tag |
|---|---|
| Go modules | A version starts with `v`. A commit without a valid tag gets a pseudo-version, which Go makes up from the commit |
| `npm version` | `v1.0.0`. The documentation advises against changing it, because other tools may rely on it |
| semantic-release | `v1.0.0` by default |
| release-please | With `v` by default. The name of a component and the separator can be set |
| changesets | `v1.0.0` for one package, `name@1.0.0` for several |

**Tools that work out the number from the commits**

- semantic-release deliberately has no way to release a specific version.
- release-please takes another number from a line `Release-As` in the body of a commit, or from its configuration. An open issue reports that the line is ignored if the commit also has text from GitHub, such as co-authors. It can also read a replacement for the commit message from the description of the merged pull request.
- With changesets, the author of a change chooses its size, and the tool does not read commit types. Its authors find this clearer.

**Research**

- Of 119,879 updates of Java libraries, 83.4% kept the promise of Semantic Versioning (Ochoa et al., section 5.1.2). 14.6% of the updates that raised only the third number, and 37.9% of those that raised the second, had a breaking change in the API (Table 3). Among updates that did not raise the first number, the share of breaking ones fell from 67.7% in 2005 to 16.0% in 2018 (section 5.2.2). In most cases, the clients did not use what had changed (section 5.3.3). In a sample, 7.9% of them would break with the next release (section 5.3.2).
- In a random sample of 384 npm packages, 11.7% had a failing test because of a breaking change in a package that they used, in at least one release (Venturini et al., Finding 1). Of 64 such changes, 28 came in a release that raised only the third number, 28 in one that raised the second, 3 in one that raised the first and 5 in a version before a release (Table 4). The text gives 26 instead of 28 for the second number (Finding 4), but only 28 adds up to 64.
- Agents with 12 models looked for breaking changes in commits of Python packages. The highest F1 scores were 86.8% for breaks in the form of the code and 60% for breaks in its behaviour (Kennesaw thesis, abstract).

## What we observed

On 2026-12-30, we ran `claude plugin tag` of Claude Code 2.1.358 on a small plugin in a new repository.

| `version` in `plugin.json` | Result with `--dry-run` |
|---|---|
| `1.2.0`, `0.1.0-beta.1`, `2026.12.30` | Accepted |
| `1.2`, `7`, `2026.12.03` | Refused as not valid |
| `v1.2.0` | Accepted, but the tag would be `demo--vv1.2.0` |

Without `--dry-run`, it made the tag `demo--v1.2.0` on a commit that already had the tag `v1.2.0`. Both stayed. `git describe` then showed only the tag of the plugin.

## Limits of the evidence

- The studies are about libraries. We found none on applications, or on whether version numbers help the people who use a product.
- We found no study that measures how well an agent chooses a version number.
- The first study counts changes that a tool can see in the API. It does not see a change in behaviour.
- We read only the abstract of the thesis on agents.
- The policies show what projects promise, not whether they keep it. We chose projects that publish one, and most are larger than the work of one person.
- We read what the release tools do in their documentation. Of them, we have run only release-please, for [release-tools.md](release-tools.md#what-we-observed).
- Our test of the tags was one run on one plugin.

## Sources

Read on 2026-12-30 by two research subagents. We then compared every statement above with the text of its source.

- Schemes: [Semantic Versioning](https://github.com/semver/semver/blob/master/semver.md) and [calver.org](https://calver.org/)
- Policies: [GitLab](https://docs.gitlab.com/development/deprecation_guidelines/), [Arduino CLI](https://docs.arduino.cc/arduino-cli/versioning), [Sentry CLI](https://github.com/getsentry/sentry-cli/blob/HEAD/VERSIONING.md), [Terraform](https://developer.hashicorp.com/terraform/language/v1-compatibility-promises) and [Cargo on applications](https://doc.rust-lang.org/cargo/reference/semver.html)
- Ranges: [npm](https://github.com/npm/node-semver/blob/main/README.md) and [Cargo](https://doc.rust-lang.org/cargo/reference/specifying-dependencies.html)
- Tags: [Go modules](https://go.dev/ref/mod) and [npm's settings](https://docs.npmjs.com/cli/v11/using-npm/config)
- semantic-release: [its questions and answers](https://semantic-release.org/support/faq/) and [its configuration](https://semantic-release.org/usage/configuration/)
- release-please: [its introduction](https://github.com/googleapis/release-please/blob/main/README.md), [its configuration](https://github.com/googleapis/release-please/blob/main/docs/manifest-releaser.md), [the list of its settings](https://github.com/googleapis/release-please/blob/main/schemas/config.json), [the code that chooses the number](https://github.com/googleapis/release-please/blob/main/src/versioning-strategies/default.ts) and [the issue on `Release-As`](https://github.com/googleapis/release-please-action/issues/952)
- changesets: [its design](https://github.com/changesets/changesets/blob/main/docs/guide/technical-decisions.md) and [its tags](https://github.com/changesets/changesets/blob/main/docs/guide/versioning-and-publishing.md)
- Research: [Java libraries](https://arxiv.org/html/2110.07889v1) (Ochoa et al.), [npm packages](https://arxiv.org/html/2301.04563v1) (Venturini et al.) and [agents that look for breaking changes](https://digitalcommons.kennesaw.edu/masterstheses/145) (Kennesaw thesis)

## Used by

- The rules for version numbers in [conventions/version-numbers.md](../../../conventions/version-numbers.md)
- [ADR-0006](../../decisions/0006-use-semantic-versioning-and-v-tags.md)
- The note for Step 6.2 on version numbers in [ROADMAP.md](../../../ROADMAP.md)
