# Version numbers and tags

The spec for [issue #230](https://github.com/vasapolrittideah/wongchon/issues/230). How it will be built is in [plan.md](plan.md).

`spec.md` and `plan.md` were approved by @vasapolrittideah on 2026-12-30.

## What a person decided

| Question | Chosen | Not chosen | Who and when |
|---|---|---|---|
| Which scheme do version numbers follow? | Semantic Versioning for every project that releases versions | Calendar versions, because they do not show a breaking change. A choice for each project, because [one rule applies to every project](../../principles.md#1-one-rule-for-every-project) | @vasapolrittideah, 2026-12-30 |
| What counts as a breaking change, also in a product without an API? | One test for every project: someone who uses the product has to act after the update, or something that they use stops working. Examples for each kind of product help to apply it: a web page or an app, a command-line tool, a library or an API, and a Claude Code plugin. Wording, looks, additions and a fix that brings back the agreed behaviour do not count. The agent marks the change with `!`, and asks when it is not sure | A list of promises in each project, because each one would have to write and maintain another document. Counting only an API, because an app could then drop a feature without a warning | @vasapolrittideah, 2026-12-30 |
| What applies before version 1.0.0, and when does it come? | Start at `0.1.0`. A breaking change or a feature raises the second number, and a fix the third. A person decides when 1.0.0 comes, and the agent proposes it once real users rely on the product. A `!` alone never leads to 1.0.0 | Raising the second number only for a breaking change, because the rules before and after 1.0.0 would differ more. Starting at 1.0.0, because the first number would rise often while the product still changes a lot | @vasapolrittideah, 2026-12-30 |
| How is the tag named, and what does a Claude Code plugin do? | `v1.2.0` in every project, and the milestone has the same title. A Claude Code plugin gets a second tag on the same commit at every release, `<plugin>--v1.2.0`, made with `claude plugin tag` | The second tag only when someone needs it, because the author may not know who depends on the plugin. Only the plugin's own tag, because tags and milestones would differ from other projects. Tags without `v`, because Go modules need it and other tools write it by default | @vasapolrittideah, 2026-12-30 |
| Which number leads when the commits and the milestone disagree? | What is merged. The agent renames the milestone as soon as a merge raises the number, compares the two again before the release, and tells the person each time. The person can have a breaking change taken out of `main` instead. If the new title belongs to a later milestone, that one is renamed first. The change itself counts, so a wrong type or a wrong `!` in a commit subject does not decide the number. The one exception is 1.0.0, which a person decides | The milestone leads, because it could hide a breaking change. The higher of the two leads, because the number would promise features that are not there, and semantic-release cannot do it | @vasapolrittideah, 2026-12-30 |
| Who chooses the version that an issue goes into, and when? | A person, when a version is planned or later. The agent may propose, but does not ask each time it opens an issue. An issue without a version has no milestone. When its work is merged, the agent adds it to the milestone of the next version in the clean-up, and checks before the release that none is missing | The version is chosen only at the merge, because the milestone would not show what is left. Every new issue goes into the next version, because the milestone would become a backlog | @vasapolrittideah, 2026-12-30 |

## What the agent filled in

- **No releases, no version numbers.** The rules already treat a project [without releases](../../../conventions/handoffs.md#the-handoffs) as a case of its own.
- **One version number for a whole repository.** The other option is a number for each package in it. That would need tags and milestones of another form, and no project needs it yet.
- **A change that is neither breaking, nor a feature, nor a fix raises the third number,** if a version is released only for such changes. The other option is no release at all, but an updated dependency can be worth one.
- **An issue that is merged earlier than planned moves too.** If its milestone is for a later version, the agent moves it to the next one, because the work is released with that one anyway.
- **No rule for versions before a release,** such as `1.3.0-rc.1`. Nobody needs one yet.
- **The rules get a file of their own,** `conventions/version-numbers.md`. The other option is a section in `CONTRIBUTING.md`, which holds only short rules and links.
- **A decision record for the scheme and the name of the tag only.** Both are hard to reverse, would puzzle someone who sees two tags on a plugin or an app that promises compatibility without an API, and had real alternatives. The other four choices can change for the next version, so their reasons go in the new file.

## Requirements

**The number**

1. Every project that releases versions uses Semantic Versioning, with one number for the whole repository.
2. The number follows from the difference between the last released version and what is released now. From 1.0.0 on, a breaking change raises the first number, a feature the second and anything else the third. The highest one counts. A change that was made and undone in between does not count.
3. Below 1.0.0, a breaking change or a feature raises the second number, and anything else the third. The first version is `0.1.0`.
4. A person decides when 1.0.0 comes. The agent proposes it once real users rely on the product. No change leads to 1.0.0 by itself.
5. A fix to an older version raises only its third number. If the fix is itself a breaking change, the agent asks.
6. A released number is never used again, and its tag is never moved. A mistake gets a new number.

**Breaking changes**

7. A change is breaking if someone who uses the product has to act after the update, or if something that they use stops working. The rules give examples for a web page or an app, a command-line tool, a library or an API, and a Claude Code plugin.
8. Wording, looks, additions and a fix that brings back the agreed behaviour are not breaking.
9. The agent marks a breaking change with `!`, and asks when it is not sure. The reviewer checks the mark.
10. The change itself decides the number. A wrong or missing type or `!` in a commit subject on `main` does not.

**The tag**

11. The tag is `v` and the number, such as `v1.2.0`, and the milestone has the same title. Files such as `package.json` hold the number without `v`.
12. Every release of a Claude Code plugin gets a second tag on the same commit, `<plugin>--v<version>`, made with `claude plugin tag`, also if no other plugin depends on it yet.

**The milestone and the merged work**

13. What is merged leads. When a merge raises the number, the agent renames the milestone in the clean-up. Before the release, it compares the two again, also for a number that is now lower. It tells the person each time.
14. If a later milestone already has the new title, the agent renames that one first.
15. The person can have a breaking change taken out of `main` instead of accepting the higher number.
16. A person chooses the version of an issue, when a version is planned or later. The agent may propose, and does not ask at every new issue. An issue without a version has no milestone.
17. After a merge, the agent adds the issue to the milestone of the next version if it has none or one for a later version. It skips this if no version is planned. Before the release, it checks that no merged issue is missing.

**What stays the same**

18. The commit format and its types, what a milestone looks like and which issues can be in one, and that a person allows every release do not change.

## Design

| File | Change |
|---|---|
| `conventions/version-numbers.md` | New. Requirements 1 to 12, and that what is merged leads (13 to 15) |
| `conventions/milestones.md` | Who chooses the version of an issue (16). At a release: compare the number and look for missing issues (13, 17). The rule for renaming links to the new file |
| `conventions/merging.md` | One step in the clean-up: add the issue to the milestone and rename the milestone (13, 17) |
| `conventions/commits.md` | The line on `!` links to the definition of a breaking change |
| `REVIEW.md` | The question about the title also asks whether a breaking change has its `!` (9) |
| `CONTRIBUTING.md` | A row in the table, a link under releases, and "Not decided yet" names only the release process |
| `AGENTS.md` | A line under "Read before you start" |
| `GLOSSARY.md` | The term "Breaking change" |
| `ROADMAP.md` | The notes for Step 4.4 on these choices go. The note on release tools says that a tool must support the numbers below 1.0.0, which semantic-release does not. Step 4.4 becomes "In progress". A new note for Step 6.2 says what to test |
| `docs/decisions/0006-use-semantic-versioning-and-v-tags.md` | New. The scheme and the name of the tag |
| `docs/research/version-control/version-numbers-and-tags.md` | New. The outside facts on schemes, breaking changes, numbers below 1.0.0, tags, and tools that compute a number |
| `docs/research/agents/claude-code-plugin-dependencies-and-updates.md`, `docs/research/work-tracking/milestones.md` | What we found on the tags of plugins, and on who adds an issue to a milestone and when |

The steps of a release are left to [issue #231](https://github.com/vasapolrittideah/wongchon/issues/231), which can link to the new file.

## Risks

1. **A breaking change is not noticed, and people update without a warning.** The examples, the question when the agent is not sure, the look of the reviewer and the approval of each release reduce this. In one study, a language model found breaks in behaviour less well than breaks in the form of the code, so some will still be missed. Then a new version restores what worked.
2. **A published number or tag cannot be taken back.** No project has a version with these rules yet, so a revert of this pull request undoes everything until the first release.
3. **A milestone gets a new title while another session uses the old one.** `gh issue list` then shows an empty list without an error, which `milestones.md` already warns about. The issues stay in the milestone.
4. **Claude Code changes the form of its tags.** The rule names the command that makes the tag, and not only the form.
5. **More to read.** The new file is read only for work on versions. We guess about 1,500 tokens for it, and about 100 more for each clean-up.
