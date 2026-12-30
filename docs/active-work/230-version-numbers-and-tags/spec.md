# Version numbers and tags

The spec for [issue #230](https://github.com/vasapolrittideah/wongchon/issues/230). This is a draft: Requirements, Design and Risks follow when the questions under To confirm are answered. @vasapolrittideah answers them one at a time, in this order.

## To confirm

1. **How is the tag named, and what does a Claude Code plugin do?**
   - **Evidence:** Go modules need the `v`, and npm, semantic-release and cargo-release write it by default. We found nothing that breaks because of it. Claude Code uses tags named `<plugin>--v<version>` for two things: [the range of versions](https://code.claude.com/docs/en/plugins/dependencies) that another plugin asks for, and [an earlier release](https://code.claude.com/docs/en/plugins/publish#offer-an-earlier-compatible-release) for people whose Claude Code is too old for the newest one. Without a fitting tag, installing the other plugin fails if this one has a repository of its own. One commit can carry both tags, and a missing one can be added later.
   - **If the choice is wrong:** a tag that others use cannot be renamed safely.
   - **Proposal:** `v1.2.0` in every project, and the milestone has the same title. A Claude Code plugin gets a second tag on the same commit at every release, made with `claude plugin tag`.
   - **Not proposed:** the second tag only when someone needs it, only the plugin's own tag, and tags without `v`.
2. **Which number leads when the commits and the milestone disagree?**
   - **Evidence:** semantic-release allows no other number than the one it works out. release-please allows one, with a setting or a text in the pull request.
   - **If the choice is wrong:** a breaking change is released under a number that promises none, or Step 4.4 cannot choose some release tools.
   - **Proposal:** follows with the question.
3. **Who chooses the version that an issue goes into, and when?**
   - **Evidence:** Qubes OS and Go add an issue when the work is chosen, swift-metrics and react-admin at the merge. In trunk-based development, everything on `main` is in the next release anyway.
   - **If the choice is wrong:** the milestone does not show what a version still needs, or what was in it.
   - **Proposal:** follows with the question.

## What a person decided

| Question | Chosen | Not chosen | Who and when |
|---|---|---|---|
| Which scheme do version numbers follow? | Semantic Versioning for every project that releases versions | Calendar versions, because they do not show a breaking change. A choice for each project, because [one rule applies to every project](../../principles.md#1-one-rule-for-every-project) | @vasapolrittideah, 2026-12-30 |
| What counts as a breaking change, also in a product without an API? | One test for every project: someone who uses the product has to act after the update, or something that they use stops working. Examples for each kind of product help to apply it: a web page or an app, a command-line tool, a library or an API, and a Claude Code plugin. Wording, looks, additions and a fix that brings back the agreed behaviour do not count. The agent marks the change with `!`, and asks when it is not sure | A list of promises in each project, because each one would have to write and maintain another document. Counting only an API, because an app could then drop a feature without a warning | @vasapolrittideah, 2026-12-30 |
| What applies before version 1.0.0, and when does it come? | Start at `0.1.0`. A breaking change or a feature raises the second number, and a fix the third. A person decides when 1.0.0 comes, and the agent proposes it once real users rely on the product. A `!` alone never leads to 1.0.0 | Raising the second number only for a breaking change, because the rules before and after 1.0.0 would differ more. Starting at 1.0.0, because the first number would rise often while the product still changes a lot | @vasapolrittideah, 2026-12-30 |

## What the agent filled in

- A project [without releases](../../../conventions/handoffs.md#the-handoffs) has no version numbers, because the rules already treat it as a case of its own.
