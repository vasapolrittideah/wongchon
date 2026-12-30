# Evidence that a change works

Evidence shows that a finished change does what it should. This file says what counts, when an agent has to use the product, and what it shows. It does not say [how to write the lines](pull-requests.md#verification) or [which tests a feature needs](tests.md).

Collect the evidence when the change is finished, [before you ask for review](pull-requests.md#before-asking-for-review).

## What counts

**Evidence is a result that you saw when you checked the finished change.** It says what was done and what was seen, so that someone else can repeat it. A [proof](work-documents.md#planmd) that `plan.md` names becomes evidence once you have carried it out on the finished change.

These never count:

- **Code that only compiles,** or passes a check of its types.
- **A result from before the last change that could affect it.** Check again, also after a fix during the review.
- **A statement without what was done and seen,** such as "everything works". This covers your own statements and the report of a subagent. A subagent's report that does say both counts like a result that you saw.

| What changed | Evidence |
|---|---|
| Any code except comments, or a setting of the product | A test that covers the behaviour that the change could affect, even if nothing should change, and [use of the product](#using-the-product) where the next section asks for it |
| A number that is the goal of the work, such as the speed of a page | Also the [last measurement](measured-goals.md#the-finished-work) of the old and the new version in turn |
| Documents, and comments in code | A comparison with a source that you name, such as the code, the official documentation or the text that a person approved. Run each command that the text tells the reader to run, in [every case that the text names](#commands-in-a-text) |
| Settings of a tool, such as a linter | What the [proof](work-documents.md#planmd) of such a settings file asks for, also in work without a `plan.md`. For a tool that can stop a change, that is the [test of a check](quality-bar.md#testing-a-check) |
| Rules and instructions that agents follow | The same as for documents. If their meaning changes in work that has a `plan.md`, also the trial by a new agent that a [proof](work-documents.md#planmd) asks for |

### Commands in a text

Run each command that the text tells the reader to run. This covers each command that the change adds or changes, and each one whose result or cases the change could affect. If the result of a command depends on the case, run the command in every case that the text names. Under [Verification](pull-requests.md#verification), write `NOT TESTED`, with the reason, for each command or case that you did not try, such as one that you cannot or [may not](risky-commands.md) run.

**A case that the text names** is a situation or a value that can differ when a reader runs the command, and that the file gives in one of these two places:

1. **At the command:** the step or paragraph that introduces it, the comments in its block, and the text after it up to the next step or block. The opposite counts too, so "if the database is new" names two cases: a new one and an existing one.
2. **In the settings of a tool,** anywhere in the file. This applies when the command uses something that the tool makes, such as a file or a branch, and the file says that a setting of the tool depends on the project or the person. Every value that the file gives for that setting counts, also one that is only an example.

These are not cases:

- a situation for which the text sends the reader to another step
- a difference that changes only what the reader writes in a file
- something that happens only after the command has finished
- a name or a number that only stands for the reader's own, such as the `42` in the name of a branch

For example, a step says: "Run `./load.sh build/data.csv`. If the database is new, run `./create.sh` first." Another paragraph of the file says that the tool that makes `build/data.csv` has a setting for the region, which depends on the customer, "such as `eu`". The sample settings have `us`. The cases for `./load.sh` are a new database, an existing one, `us` and `eu`. The region `asia` is not a case, because the file does not name it.

How to try them:

- **You do not have to try combinations,** and one run can cover several cases.
- **If the words are wide,** such as "the branch already exists", try one example, and say under Verification which one.
- **If the reader has to do something between two commands of a block,** such as change a file, run the commands before and after it in separate shells. An agent runs them in separate calls, and a variable from the first is [then lost](../docs/research/agents/evidence-that-a-change-works.md#what-the-sources-say).
- **You do not have to look for cases that the text does not name,** such as another state of the files. If you know one that changes the result, name it in the text and try it. The others are left to the [review](pull-requests.md#the-agents-review).

## Using the product

The product is what a user or another system uses: a page, a command, an API or a library. To use it means to do what they do, such as opening the page, running the command, sending the request, or calling the library from outside.

**Start the product and use it when a change to it has a [risk level](issues.md#risk-level) other than Low.** The product could then behave differently, even by mistake.

- **Use only the paths that the change affects,** not the whole product.
- **Leave out a path that an automated test already takes** through the real product, in the way a user does. Name that test in a line under Verification. A test that calls a function directly does not take its place.
- **Use test data.** Never use production or real data to get evidence.
- **Which tool you use is up to you.** No step asks for Claude Code's `/verify`, which only a person can start. A person may start it at any time.

### When you cannot

If you cannot start the product, or cannot use the whole path:

1. If a person can give you what is missing, such as a permission or a test key, [ask](agent-workflow.md#when-a-problem-does-not-give-way) before you write `NOT TESTED` for it. If nobody can, such as when an outside service was shut down, tell the person in chat. If an acceptance criterion depends on it, ask at once [what happens to that criterion](issues.md#ticking-the-acceptance-criteria).
2. Check what you can, also while you wait. You may use a stand-in for an outside service, such as a local mailbox. Name it in the line.
3. Write `NOT TESTED` for the rest, with where you stopped and what was missing. If you asked a person for it, do this only once that person says no, or says to go on without it. A no does not yet accept an open criterion, so ask [what happens to it](issues.md#ticking-the-acceptance-criteria). What needs the real service stays `NOT TESTED`, even if the stand-in worked. The person then decides at the [merge](merging.md#what-the-person-decides).

### Notes on starting the product

If you had to find out something about starting or using the product that no file of the project says, such as a database that has to run first, write it down in the same pull request. Put it in `COMMANDS.md`, under the heading "Using the product". Add the heading if it is not there yet:

- the command that starts the product, and what has to be there first
- how to see that it is ready
- how to use it with test data
- how to stop it

Write only what you tried and saw working, and never a secret. If a note leads you wrong, correct it in the same pull request. A product that starts in a way that the project already describes needs no notes.

`/verify` can save what worked as a project skill in `.claude/skills/verify/`. If that file appears during your work, move what is useful to `COMMANDS.md` and delete the file. Do not commit it, because Claude would then be told to run it before almost every commit.

## Screens

This applies when the change affects what people see on a screen. If the screen exists already, take a picture of it before you change it, because you have to [show both](#what-to-show). If you forgot, run the version from `main` in a temporary worktree.

**With a design,** open the design and compare the running screen with it in two ways:

1. **Look at a screenshot next to the design** for missing or extra parts, text and layout.
2. **Read the values from the running screen,** such as colours, sizes, spacing and fonts, and compare them with those that the design gives. If the design is only a picture, it gives no values, so leave this out and say so.

Cover the states and sizes that the design shows and those that the change affects, such as an empty list, an error or a narrow screen.

| Difference | What to do |
|---|---|
| A missing or extra part, wrong text, a wrong layout, or a value that differs from the design, unless a row below applies | Fix it |
| The project's design system has another value than the design | Use the value of the design system, and name the difference under Verification |
| A small difference that comes from the computer or the browser, such as smoother letters | Accept it |
| Any other difference that you have a reason to keep, such as a text colour in the design that is too pale to read | Name it under [Tradeoffs](pull-requests.md#description), with the reason. You do not have to ask before the build, because the person decides at the merge |

**Without a design,** compare the screen with a similar one in the project, with the project's design system if it has one, and with the criteria in the issue. If these do not say how it should look, such as for the first screen of a project, ask the person before you build it. Then compare the finished screen with the answer and with the criteria.

In the line under Verification, name the design, the screen or the answer of the person that you compared with, and what you compared. "It looks the same" does not count.

## What to show

Write the evidence under [Verification](pull-requests.md#verification). Give the command or the action, and the part of the result that decides. Do not paste a whole log. What CI shows, such as passing tests, needs no line, except a test that took the place of using the product.

**When a change affects what people see on a screen, also attach pictures** to the description of the pull request: one from after the change, and one from before if the screen existed. A picture does not replace the line, because it does not show that something was saved.

1. **Look at every picture before you upload it.** It must show no secret and no data about real people. If it does, take a new one with test data instead of covering a part. Everyone can open a picture in a public repository, and removing the link may not delete the file.
2. Attach it with `gh pr create` or `gh pr edit`. If the text already names the file, as in `![The empty list](./after.png)`, `gh` puts the uploaded picture there:

   ```bash
   gh pr edit 57 --body-file pr.md --attach ./before.png --attach ./after.png
   ```

3. **If the screen changes later,** also because of a fix during the review, replace the picture.

In a cloud session, [`gh pr` does not work](cloud-sessions.md). Show the pictures in chat, and say in the line under Verification that they are not attached.

**Why:** the checks that run by themselves cover only what someone wrote a test for, and an agent that writes both the code and its tests can make the same mistake in both. In one study, 79.2% of the runs ended with all of the agent's own tests passing, but delivered only 60% of what was asked. In another, which was built to provoke this, agents left files unread in 67.9% of the runs, and most of those reports were misleading. Statements therefore do not count without what was done and seen. The risk level decides when the product is used, because it already covers mistakes that nobody meant to make, and because agents would otherwise judge by themselves whether a test is enough. We found no test with a current Claude model that compares using the product with only running tests. In a study of web tasks with other models, observations from the running app helped little over all tasks. The result of a stronger model was lower with them, but the authors say that this could be chance.

Notes are written only when they are needed and only after something worked, because a tested recipe for setting up a repository saved a quarter of the tokens in one study, while instructions that an agent wrote before the work made results worse in another. Notes can go out of date, and agents tend to follow them anyway. `/verify` is not a step because it would make the work wait for a person, and we found no measurement of what it adds.

A command is tried in each case that the text names because reviews found [four commands](../docs/research/agents/evidence-that-a-change-works.md#what-we-observed) that failed in a case that their author had probably not tried. In our trial on the old texts, the rule led to two of the four: a value that the same file gave as an example, and a variable that was lost between two calls. It missed a branch that was only on GitHub, because one that is also on the computer is an example of the same wide words, and a new file in an untracked or ignored folder, which the text did not name. Such cases are left to the review, because a list of all states of the files has no end, and we guess that two agents would write different ones. The review found all four. Only two places count because, with an earlier text that counted every value in the file, two agents listed more cases and agreed less. The cost is about 3,900 characters more to read for each issue, which we guess is 980 tokens, and the time for the extra runs, which we have not measured. That this saves more than it costs is a guess that the trial project will test.

A screen is compared in two ways because models that only look miss much: in one test with pairs of pictures, the best model found 40.7% of the changes. That reading values finds more is our conclusion from separate studies. Pictures are attached only for screens, because they help a person to judge how something looks, and each one can show private data.

The cost is one more file to read for each issue, and the tokens for using the product, which we have not measured. Small work that changes a rule for agents needs no trial by a new agent, because our first trials took about [71,000 to 105,000 tokens](../docs/research/documents/what-helps-in-a-plan.md#what-we-observed). The table, the limit to the affected paths and the list of differences are our own design, and the trial project will test them. See [agents/evidence-that-a-change-works.md](../docs/research/agents/evidence-that-a-change-works.md), [agents/comparing-screens-with-designs.md](../docs/research/agents/comparing-screens-with-designs.md) and [pull-requests/evidence-and-pictures.md](../docs/research/pull-requests/evidence-and-pictures.md).
