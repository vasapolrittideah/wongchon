# Version numbers and tags

The spec for [issue #230](https://github.com/vasapolrittideah/wongchon/issues/230). This is a draft: Requirements, Design and Risks follow when the questions under To confirm are answered. @vasapolrittideah answers them one at a time, in this order.

## To confirm

1. **Which scheme do version numbers follow?**
   - **Evidence:** npm, Cargo and `claude plugin tag` in Claude Code 2.1.358 accept only numbers in the format of Semantic Versioning. A calendar version without leading zeros, such as `2026.12.30`, fits that format too, but not its meaning. Our commit types `feat` and `fix` and the mark `!` fit its three numbers. Calendar versions do not show a breaking change, as [calver.org](https://calver.org/) says itself. Studies of libraries found breaking changes in many releases that promised none, so the number is a promise and not a proof.
   - **If the choice is wrong:** published versions cannot be renumbered, and going back to a lower number confuses every tool that sorts versions.
   - **Proposal:** Semantic Versioning for every project that releases versions. A project without releases has no version numbers.
2. **What counts as a breaking change, also in a product without an API?**
   - **Evidence:** Semantic Versioning asks for a declared API and gives no list. Written policies of products such as GitLab, Arduino CLI and Terraform share one idea: someone who uses the product has to act, or something that worked stops working.
   - **If the choice is wrong:** people update without a warning and their work breaks, or every version becomes a major one.
   - **Proposal:** follows with the question.
3. **What applies before version 1.0.0, and when does it come?**
   - **Evidence:** Semantic Versioning allows any change below 1.0.0. npm and Cargo treat a new second number there as breaking, and a new third number as safe.
   - **If the choice is wrong:** a project stays below 1.0.0 for good, or a release tool jumps to 1.0.0 by itself.
   - **Proposal:** follows with the question.
4. **How is the tag named, and what does a Claude Code plugin do?**
   - **Evidence:** Go modules need the `v`, and npm, semantic-release and cargo-release write it by default. We found nothing that breaks because of it. Claude Code looks for `<plugin>--v<version>`, and one commit can carry both tags.
   - **If the choice is wrong:** a tag that others use cannot be renamed safely.
   - **Proposal:** follows with the question.
5. **Which number leads when the commits and the milestone disagree?**
   - **Evidence:** semantic-release allows no other number than the one it works out. release-please allows one, with a setting or a text in the pull request.
   - **If the choice is wrong:** a breaking change is released under a number that promises none, or Step 4.4 cannot choose some release tools.
   - **Proposal:** follows with the question.
6. **Who chooses the version that an issue goes into, and when?**
   - **Evidence:** Qubes OS and Go add an issue when the work is chosen, swift-metrics and react-admin at the merge. In trunk-based development, everything on `main` is in the next release anyway.
   - **If the choice is wrong:** the milestone does not show what a version still needs, or what was in it.
   - **Proposal:** follows with the question.
