# Places in sources for the results in `docs/research/`

`spec.md` and `plan.md` approved by @vasapolrittideah on 2026-12-30, in the version of commit a77feba262f763415768478b03f32af38b856ffa.

The problem, the acceptance criteria and what is out of scope are in [issue #207](https://github.com/vasapolrittideah/wongchon/issues/207).

## What a person decided

- **What does an agent write down for a result of a study?** The place in the source for each number, and what the number counts: which part of the study it covers and what it is compared with. The agent takes both from the part that reports the result, not from the abstract or the introduction. The same applies to a conclusion without a number. If the agent finds no place where the study says it, it leaves the conclusion out or says that it is our own. Not chosen: only the place, the same rule for numbers only, and no rule. Decided by @vasapolrittideah on 2026-12-30.
- **Where does an agent write the place?** Beside the statement, such as "(Table 6)". In a trial on 11 statements in `docs/research/agents/weakened-and-wrong-tests.md`, this added 131 characters (1.6%), and places in the Sources section added 265 (3.2%). Not chosen: the Sources section, and only the pull request. What a number counts always stands in the sentence itself. Decided by @vasapolrittideah on 2026-12-30.
- **What does an agent write if a source has no table, section or page to name?** The nearest heading, and without one, a few exact words from the passage to search for. Not chosen: only saying that there is no place. Decided by @vasapolrittideah on 2026-12-30.
- **What does an agent write if a source contradicts itself?** The value from the most detailed place, which is usually the table, and the other value with its place. Not chosen: leaving the number out. Decided by @vasapolrittideah on 2026-12-30.
- **Are existing research files changed, and when?** Only a result that the work adds or changes. Not chosen: the whole file as soon as work touches it, and leaving out the place even for a result that is changed. Decided by @vasapolrittideah on 2026-12-30.

## What the agent filled in

- **A link to a paper names the version that was read,** such as `https://arxiv.org/html/2603.18740v1`, because the number of a table can change in a later version. In [pull request #172](https://github.com/vasapolrittideah/wongchon/pull/172#discussion_r5083155901), a link opened a newer version with another number. The other option was to give only the date of reading, which does not bring the old version back.
- **The agent reads the whole table or section** and adds a result there that would change what a reader concludes. In 9 of 25 earlier findings about studies, the text had left out such a result, and a place alone does not show that. The other option was to leave this to the reviewer, who then has to send the text back.
- **If only the abstract could be read,** the place is the abstract, and Limits of the evidence says so. The other option was to forbid such a result, which would rule out studies that are not free to read.
- **"Study" means any outside source that reports what it measured or tested,** such as a paper, a system card or an article with a company's own numbers. A limit or a default value from documentation is not a result. The other option was papers only, but the numbers of companies need the limits even more.
- **The rules get a file of their own,** `conventions/study-results.md`, and `AGENTS.md` only one line that points to it. The other option was to put them in `AGENTS.md`, which every session loads although most sessions report no study.
- **No decision record,** because a revert undoes the rule and the places that were written stay harmless.

## Requirements

What must be true:

1. Each result of a study that the work adds to a file in `docs/research/`, or changes there, has its place in the source beside it. A result is a number that the source measured, or a conclusion that it draws.
2. The sentence with a number says what it counts, on which part of the study, and compared with what if it is a comparison.
3. The place and the meaning come from the part of the source that reports the result, such as the results section or its table, and not from the abstract, the introduction or the conclusion.
4. The agent reads the whole table or section around the result, and adds what would change the conclusion of a reader.
5. A link to a source with versions names the version that was read.
6. The reviewing agent opens the place of each such result and compares four things: the number, what it counts, whether the source draws the conclusion, and whether something else there changes the meaning. A place alone is no proof.
7. The rules say what was measured, what is a guess, and what the rule costs.

What must not happen:

8. A conclusion that the source does not state is not written as its result. It is left out, or the text says that it is ours.
9. No agent goes through existing results that its work does not change, because of this rule.

Which behaviour must not change:

10. The sections, names and introductions of research files, the rules on which sources may be used, and the rule that every other file only links to the research file stay as they are.

Edge cases:

11. Without a table, a figure, a section or a page, the place is the nearest heading. Without a heading, it is a few exact words from the passage, in quotation marks.
12. If two places in a source disagree, the text gives the value from the most detailed place and the other value, each with its place. If the agent counted the value itself, it says so.
13. If only the abstract could be read, the place is the abstract, and Limits of the evidence says so.

## Design

- **`conventions/study-results.md`** (new): what counts as a result, what to write, the edge cases, existing files, one good and one bad example, and the reasons with the costs.
- **`AGENTS.md`:** one line under Read before you start. The bullet on `docs/research/` stays as it is.
- **`REVIEW.md`:** one bullet under Evidence that says what the reviewing agent compares with the place, with a link to the new file.
- **`CONTRIBUTING.md`:** the new file in the table of conventions.
- **`docs/research/agents/misreported-results.md`** (new): how often people and models misreport a source, whether places or quotes help, and what we measured here. It follows the new rules itself.
- **`ROADMAP.md`:** a note for step 6.2 with what to count in the trial.

No existing research file is changed for its results. If the new findings make a statement in an existing file wrong, that statement is corrected.

## Risks

1. **A place makes a wrong statement look checked.** In one study, exact quotes supported only a part of the claims. Reduced by requirement 6, and by the sentence in the rules that a place is no proof.
2. **The rule may prevent little.** A trial with people found no fewer errors with places. In our own trial, reviewers found the same mistakes without them. The gain that we expect comes from looking at what a number counts, and that is a guess. Step 6.2 counts it, and the rule can then be removed.
3. **It costs the author tokens.** One look-up of 14 rows took 139,308 tokens, although an agent that adds a result has to open the source anyway. Reduced by requirement 9.
4. **An agent applies it to every number,** such as a version or a limit in documentation. Reduced by saying what is not a result, and by a case in the trial of the new text.

A revert of the pull request takes the rule back. Places that were written until then can stay.
