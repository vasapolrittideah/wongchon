# Version numbers

This applies to every project that releases versions. A project [without releases](handoffs.md#the-handoffs), where each merge goes to its users at once, has no version numbers, tags or milestones. Only the section on [breaking changes](#breaking-changes) applies there too, because the title of a pull request marks them in every project.

## Choosing the number

Use [Semantic Versioning](https://semver.org/), with one number for the whole repository. The first version is `0.1.0`.

Compare what is released now with the last version. For a release from `main`, that is the last one released from `main`. On a release branch, it is the last fix on that branch, or the version that it started from. The change that is highest in this table decides:

| Since the last version | From 1.0.0 on | Below 1.0.0 |
|---|---|---|
| A [breaking change](#breaking-changes) | `1.4.2` → `2.0.0` | `0.4.2` → `0.5.0` |
| A feature: something added or changed that people who use the product can see, other than a fix | `1.4.2` → `1.5.0` | `0.4.2` → `0.5.0` |
| Anything else, such as a fix or an updated dependency | `1.4.2` → `1.4.3` | `0.4.2` → `0.4.3` |

- **The change itself decides,** and not the commit on `main`. Its subject can have a wrong type or lack the `!`, and the merge of a [vulnerability fixed in private](vulnerability-reports.md#one-commit-before-the-merge) has no type. A change that was merged and taken out again since the last version does not count.
- **The [release tool](releases.md#the-release-tool) only proposes a number.** If it differs from this table, the table decides, and you correct what the tool reads.
- **A person decides when 1.0.0 comes.** Propose it once real users rely on the product. No change leads to 1.0.0 by itself, not even a breaking one.
- **A fix to an older version,** from a [release branch](releases.md#a-fix-to-an-older-version), raises only the third number. If the fix is itself a breaking change, ask.
- **A released number is final.** Never use it again or move its tag. If the table gives a number that a release branch has already used, take the next free third number. Correct a mistake with a new version.

## Breaking changes

A change is breaking if, after the update, someone who uses the product **has to act**, or something that they use **stops working**. This is the same in every project, also in one without an API.

| Product | Breaking, for example | Not breaking, for example |
|---|---|---|
| Web page or app | A feature is removed, an old link no longer opens, saved data can no longer be read | A new look, other words |
| Command-line tool | A command or an option is removed or renamed, the JSON output has another form | A new option that nobody has to use, other words in a message for people |
| Library or API | Code that calls it stops working | A new function |
| Claude Code plugin | A skill or a setting is removed or renamed, people have to change files in their own project | Better instructions in a skill that is used as before |

- A fix that brings back the agreed behaviour is not breaking.
- Mark a breaking change with `!` in the [title of the pull request](commits.md#subject), and say what users have to do in its [notes block](pull-requests.md#the-notes-block).
- **If you are not sure, ask before the merge.** Say who could rely on the old behaviour, and what would happen to them.

## The tag

Name the tag `v` and the number, such as `v1.2.0`. The [milestone](milestones.md#format) has the same title. In a file such as `package.json`, write the number without the `v`.

**A Claude Code plugin gets a second tag at every release,** on the same commit, also if no other plugin depends on it yet. Claude Code looks only for tags such as `my-plugin--v1.2.0` when another plugin asks for a range of versions. The command tags the commit that is checked out, so check out the one with the tag `v1.2.0` first. Its `plugin.json` must hold the new version. Then run this in the folder of the plugin:

```bash
claude plugin tag
```

This makes the tag only on your computer. What has to be true first, and how the tags are pushed, is in [releases.md](releases.md#setting-the-tag).

## What is merged leads

The title of a milestone is a plan. If it does not fit [what is merged](#choosing-the-number), change the title, and the description if its goal no longer fits, but never the number. The one exception is 1.0.0, because a person decides it.

1. **After a merge that makes the number higher than planned,** rename the milestone in the [clean-up](merging.md#cleaning-up). If a later milestone already has that title, rename the later one first, such as `v2.0.0` to `v3.0.0`.
2. **Before a release,** [compare the two again](milestones.md#at-a-release). The number can now be lower too, such as when a planned feature is not finished.
3. **Tell the person each time** which milestone has a new title, and which change is the reason. For a breaking change, say that it can also be taken out of `main` before the release.

**Why:** the number is a promise to the people who use the product, and a milestone is a plan that can change. Semantic Versioning fits our commit types, and npm, Cargo and Claude Code read its three numbers. It asks for a declared API, which many products do not have, so we use one test that fits all of them. It is close to the one that GitLab uses. A list of promises in each project would be clearer for its users, but would be one more document to keep correct. Below 1.0.0, features and breaking changes raise the same number, so that only one thing differs from the rules after it. The cost is that `0.5.0` does not show which of the two it holds. Some projects, such as Arduino CLI, let a feature raise only the third number there. You ask when you are not sure because, in one study, language models found changes in behaviour less well than changes in the form of the code. A plugin always gets its second tag because its author may not know who depends on it. That costs one command, also when nobody needs the tag. Two things are left out because no project needs them yet: a number for each package in a repository, and versions before a release, such as `1.3.0-rc.1`. The examples for a plugin and the exception for 1.0.0 are our own judgement, and the trial project will test these rules. This file has about 6,500 characters, which we guess is 1,630 tokens. See [ADR-0006](../docs/decisions/0006-use-semantic-versioning-and-v-tags.md), [version-control/version-numbers-and-tags.md](../docs/research/version-control/version-numbers-and-tags.md) and [agents/claude-code-plugin-dependencies-and-updates.md](../docs/research/agents/claude-code-plugin-dependencies-and-updates.md).
