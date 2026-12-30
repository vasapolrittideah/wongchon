# Places in sources for the results in `docs/research/`

The problem, the acceptance criteria and what is out of scope are in [issue #207](https://github.com/vasapolrittideah/wongchon/issues/207). This file is a draft: Requirements, Design and Risks follow when nothing is left under To confirm.

## To confirm

1. **What does an agent write if a source has no table, section or page to name?** Proposed: the nearest heading, and without one, a few exact words from the passage to search for.
2. **What does an agent write if a source contradicts itself?** Proposed: the value from the most detailed place, which is usually the table, and the other value with its place. In [pull request #205](https://github.com/vasapolrittideah/wongchon/pull/205#discussion_r5093671246), the number was corrected twice because the text and Table 6 of a study differ.
3. **Are existing research files changed, and when?** Looking up the places for one file with 14 rows took 139,308 tokens, and 59 of the 89 files hold measured figures. Proposed: only a statement that the work adds or changes.

## What a person decided

- **What does an agent write down for a result of a study?** The place in the source for each number, and what the number counts: which part of the study it covers and what it is compared with. The agent takes both from the part that reports the result, not from the abstract or the introduction. The same applies to a conclusion without a number. If the agent finds no place where the study says it, it leaves the conclusion out or says that it is our own. Not chosen: only the place, the same rule for numbers only, and no rule. Decided by @vasapolrittideah on 2026-12-30.
- **Where does an agent write the place?** Beside the statement, such as "(Table 6)". In a trial on 11 statements in `docs/research/agents/weakened-and-wrong-tests.md`, this added 131 characters (1.6%), and places in the Sources section added 265 (3.2%). Not chosen: the Sources section, and only the pull request. What a number counts always stands in the sentence itself. Decided by @vasapolrittideah on 2026-12-30.

## What the agent filled in

- **A link to a paper names the version that was read,** such as `https://arxiv.org/html/2603.18740v1`, because the number of a table can change in a later version. In [pull request #172](https://github.com/vasapolrittideah/wongchon/pull/172#discussion_r5083155901), a link opened a newer version with another number. The other option was to give only the date of reading, which does not bring the old version back.
