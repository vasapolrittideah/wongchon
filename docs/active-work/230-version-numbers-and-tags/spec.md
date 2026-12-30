# Version numbers and tags

The spec for [issue #230](https://github.com/vasapolrittideah/wongchon/issues/230). This is a draft: Requirements, Design and Risks follow when the questions under To confirm are answered. @vasapolrittideah answers them one at a time, in this order.

## To confirm

1. **What counts as a breaking change, also in a product without an API?**
   - **Evidence:** Semantic Versioning asks for a declared API and gives no list. Written policies of products such as GitLab, Arduino CLI and Terraform share one idea: someone who uses the product has to act, or something that worked stops working.
   - **If the choice is wrong:** people update without a warning and their work breaks, or every version becomes a major one.
   - **Proposal:** one test for every project. A change is breaking if someone who uses the product has to act after the update, or if something that they use stops working. A list for each kind of product, such as a command that is removed or saved data that can no longer be read, helps to apply it. Wording, looks and additions do not count. The agent marks the change with `!`, and asks when it is not sure.
   - **Not proposed:** a written list of promises in each project, and counting only an API.
2. **What applies before version 1.0.0, and when does it come?**
   - **Evidence:** Semantic Versioning allows any change below 1.0.0. npm and Cargo treat a new second number there as breaking, and a new third number as safe.
   - **If the choice is wrong:** a project stays below 1.0.0 for good, or a release tool jumps to 1.0.0 by itself.
   - **Proposal:** follows with the question.
3. **How is the tag named, and what does a Claude Code plugin do?**
   - **Evidence:** Go modules need the `v`, and npm, semantic-release and cargo-release write it by default. We found nothing that breaks because of it. Claude Code looks for `<plugin>--v<version>`, and one commit can carry both tags.
   - **If the choice is wrong:** a tag that others use cannot be renamed safely.
   - **Proposal:** follows with the question.
4. **Which number leads when the commits and the milestone disagree?**
   - **Evidence:** semantic-release allows no other number than the one it works out. release-please allows one, with a setting or a text in the pull request.
   - **If the choice is wrong:** a breaking change is released under a number that promises none, or Step 4.4 cannot choose some release tools.
   - **Proposal:** follows with the question.
5. **Who chooses the version that an issue goes into, and when?**
   - **Evidence:** Qubes OS and Go add an issue when the work is chosen, swift-metrics and react-admin at the merge. In trunk-based development, everything on `main` is in the next release anyway.
   - **If the choice is wrong:** the milestone does not show what a version still needs, or what was in it.
   - **Proposal:** follows with the question.

## What a person decided

| Question | Chosen | Not chosen | Who and when |
|---|---|---|---|
| Which scheme do version numbers follow? | Semantic Versioning for every project that releases versions | Calendar versions, because they do not show a breaking change. A choice for each project, because [one rule applies to every project](../../principles.md#1-one-rule-for-every-project) | @vasapolrittideah, 2026-12-30 |

## What the agent filled in

- A project [without releases](../../../conventions/handoffs.md#the-handoffs) has no version numbers, because the rules already treat it as a case of its own.
