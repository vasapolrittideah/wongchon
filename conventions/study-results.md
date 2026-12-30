# Results of studies

This applies when you add a result of a study to a file in [docs/research/](../docs/research/), or change one there. A subagent that does the research reports its results in the same way.

A **study** is any outside source that reports what it measured or tested, such as a paper, a system card or an article with a company's own numbers. A **result** is a number that the source measured, or a conclusion that it draws. A version, a limit or a default value from documentation is not a result, and neither are advice and numbers that only describe the study, such as how many tasks it had.

## What to write

1. **Go to the part that reports the result,** such as the results section or its table. Do not take it from the abstract, the introduction or the conclusion, because they often leave out what the number covers.
2. **Say in the sentence what a number counts:** on which part of the study, such as one of two sets of tasks, and compared with what, if it is a comparison.
3. **Write a conclusion only if the source draws it.** If you find no place where it does, leave the conclusion out, or say that it is ours.
4. **Read the whole table or section around it.** Add a result there that would change what a reader concludes, such as a second setup that showed no gain.
5. **Write the place behind the statement,** in brackets: a table, a figure, a section or a page. One place can cover several numbers in a sentence. The link stays under Sources. If the text does not show which source is meant, name it too.
6. **Link to the version that you read,** if the source has versions, such as `https://arxiv.org/html/2604.10508v1`. The number of a table, and the result itself, can change in a later one. If another statement in the file rests on an older version, keep that link too, and say which statement it is for.

```markdown
Wrong: Wrong results were repaired about 45% of the time.
Right: Wrong results were repaired about 45% of the time on HumanEval and about 63% on MBPP (section V-E).
```

## Special cases

| Case | What to write |
|---|---|
| The source has no tables, sections or pages | The nearest heading. Without one, a few exact words from the passage, in quotation marks, so that a reader can search for them |
| Two places in the source give different values for the same thing. An abstract that only leaves out what a number covers does not count | The value from the most detailed place, which is usually the table, and the other value, each with its place. If you counted the value yourself, say so |
| You could read only the abstract | `(abstract)` as the place, and say so under Limits of the evidence |

## Results that are already there

All of these rules apply only to a result that your work adds or changes. Do not go through the others in the file. If you notice that one is wrong, [open an issue](issues.md#one-issue-in-each-session), because it is other work.

Other files, such as this one, need no place for a result. They link to the research file.

**Why:** a reader and a reviewer can see what a statement rests on, and the author has to look at that place before writing it. A place is no proof that the statement is right. In a trial with people, linking each item to its place did not lower the errors, and in our own test, a reviewer without places found the same five wrong statements with about as many tokens. So most of these steps are about the meaning, and not the place. In 9 of 25 earlier findings about studies, the number was right but not what it counts. In another 9, the text left out a result that changes the meaning. Conclusions are covered too, because 3 of the 25 were about one that the study does not support, and no number shows such a mistake. When an agent compared a file that had passed a review with its sources in this way, it found that five statements were too broad.

This file has about 4,600 characters, which we guess is 1,150 tokens, and is read only for work on such results. The places added 1.6% to the one file that we measured. Looking up 14 rows in 7 sources used 139,308 tokens, which is why existing results stay as they are. For a new result it costs less, because the author has to open the source anyway, but how much is not measured. In the first file written with these rules, two rounds of review still found five such mistakes, so the rules do not replace the comparison by a second agent. That these steps prevent more than they cost is a guess that the trial project will test. See [agents/misreported-results.md](../docs/research/agents/misreported-results.md).
