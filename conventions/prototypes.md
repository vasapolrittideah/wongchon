# Prototypes

A prototype is code that is built quickly to answer one question about the design, before the design that depends on the answer is settled. It is thrown away afterwards. No work needs one: use it only when nothing cheaper gives the answer.

A prototype belongs to the stage Design. It never replaces the yes to [`spec.md`](work-documents.md#writing-them) or `plan.md`, and it does not start the build. In large work, it usually belongs to the sub-issue that writes `spec.md`.

## The limits

An agent may build a prototype without asking only if all four are true:

1. **The work is medium or large.** Small work has no Design stage. There is no prototype to ask about, and you build as usual, under the rules for all work. If a question turns out to be about the design, the work [is not small](issues.md#work-size).
2. **It answers one question.** The answer would change the design, and reading, research or asking the person cannot give it. Several versions that answer the same question, such as three layouts of a page, are one prototype.
3. **It runs only on the computer where you work,** which can be the machine of a cloud session. It uses:
   - no real data and no secrets
   - no new account and no service that costs money
   - no outside service at all, even a free one or one that the project already uses
   - no package, and no other program such as a database, that the project does not have yet. Installing what the project already names is fine.
4. **It stops at the answer.** Leave out tests, error handling and everything else that the question does not need.

**For anything beyond the limits, ask first.** Say which limit it goes beyond, what you want to build and why. A yes covers only that prototype. The rules on [risky commands](risky-commands.md) still apply after it. If the yes is for a package, install it for the prototype only, inside its folder if possible. Whether the real build uses it is decided in `spec.md`.

In a new project without packages, a prototype with a framework is beyond the limits. After a yes, the person still chooses every point of the [tech stack](tech-stack.md#how-it-is-approved).

## The steps

1. **Write the question first.** Put it in the section [What a prototype showed](#what-a-prototype-showed) of `spec.md`, with which result would lead to which choice. The other sections can still be missing. Commit it before the code of the prototype. If you have to ask for a yes, ask now, and [write the yes](work-documents.md#recording-a-yes) under the question before you go on.
2. **Build it on the work branch,** in the folder `prototype/` inside the [folder of the work](work-documents.md#where-they-live), such as `docs/active-work/42-reset-password-link/prototype/`. It needs no branch and no worktree of its own, so nothing more counts towards the [limit on open branches](branches.md).
3. **Commit and push it.** The code does not have to pass `mise run check`, so do not polish it for that. As long as the check fails because of it, the last commit of every push is a [`wip:`](commits.md#unfinished-work) commit, also when you push something else, such as the result or `plan.md`. The check before a push would stop any other.
4. **Write down the result** in `spec.md`, and finish the rest of the file. Tell the person in chat what you tried and what came out, at the latest when you ask for the yes to `spec.md` or for its merge. If they cannot run the prototype, such as in a cloud session, show pictures or its output.
5. **Delete the folder `prototype/`** without asking, and revert every change that the prototype made to other files:
   - **Medium work:** after the yes to `spec.md`, and before the first change of the real build. Until then, the person can open the prototype while reading the spec. The commit that records the yes can also delete the folder. If the [risk level](issues.md#risk-level) is High, the yes is the one to `spec.md` and `plan.md` together.
   - **Large work:** before the pull request with `spec.md` is ready for review, so that the code never reaches `main`.
6. **Write the real build anew** from `spec.md`.

**A small part may move into the real build** if the accepted `spec.md` names it and it gets a test. A small part works by itself, such as one function or one query. A screen is always written anew. Take the part from the commit that `spec.md` links to. If your clone does not have that commit, get it with `git fetch origin <full-commit-id>`.

## What a prototype showed

`spec.md` has this section only if the work had a prototype. If there were several, each with a question of its own, write the four points for each:

1. **The question,** and which result would lead to which choice. Written before the code. A yes to go beyond the limits stands here too.
2. **What was tried and what came out,** with a link to the commit that still has the code, by its full ID.
3. **What the result does not prove,** such as how it behaves with real data.
4. **The small parts that will move** into the real build. Leave this point out if there are none.

## Special cases

- **The prototype does not run yet, or does not show what it should.** Changing it and running it again is still the same prototype. Stop after [three attempts without progress](agent-workflow.md#when-a-problem-does-not-give-way), as with any problem.
- **The result does not settle the question.** Do not build another prototype for that question, unless the person asks for one. Put the question under To confirm in `spec.md`, with what you saw.
- **The result ends the work.** Tell the person, and ask in one question whether to close the issue and to delete the branch with its worktree, because [both need a yes](../AGENTS.md#when-to-ask). After a yes to closing, sum up the question and the result in a comment on the issue, then close it [as not planned](labels.md#instead-of-githubs-default-labels). Put the important lines of the code in the comment instead of a link, because no pull request keeps the commit once the branch is deleted.
- **The prototype has to change a real file,** such as an existing page. Do that in commits of their own, so that `git revert` can take them back. Change the subject that Git writes to [`revert: …`](commits.md#subject), and [scan for secrets](secrets.md) afterwards.
- **A short script that needs nothing from the project** and is finished in the same session may be in a temporary folder outside the repository. The question still comes first. `spec.md` then holds the script itself in place of the link.
- **The question comes up during the build.** If the answer would change the accepted `spec.md`, [go back to Design](handoffs.md#going-back-to-an-earlier-stage) for that part, also in a sub-issue of large work. The same limits and steps apply. If the change to `spec.md` [needs a yes](work-documents.md#departing-from-them), keep the prototype until you have it. Then delete the prototype, and only after that go on with the build of that part.
- **A vulnerability that is fixed in private.** A prototype for it is a part of the fix, so the [maintainer's yes to start](vulnerability-reports.md#recording-it-in-a-draft-advisory) and the comment with the size and the risk come first. Never commit the prototype, not even in the private fork. Keep it on your computer, in a temporary copy of the project outside the repository, and accept that it can be lost. Write the question in a file there before you build. The section goes in the [comment that holds the spec](vulnerability-reports.md#work-size-risk-and-documents), with the important lines of the code in place of the link. Delete the copy after the yes.

**Why:** some questions about a design can only be answered by trying something, and a guess in `spec.md` is found out late. The agent does not ask each time, because code that runs only on its own computer and is thrown away is easy to undo, and the person sees the result before the build. The tools that we compared do not agree on this: superpowers asks first, and we found no such question in pstack. The limits name things that can be checked, because agents [do not reliably notice danger](../docs/research/agents/when-to-ask.md) themselves. The meaning of each result is written first, because a bar that is set afterwards makes the result look better. The code is on the work branch, because it can then use the code and the packages of the project, and work can go on from another computer. It is thrown away because it skips tests and error handling on purpose, and because code that agents keep extending got worse in most runs of one test. It is deleted before the build because agents that were shown existing code considered fewer options in some design tasks. Small parts may move, because writing the same function twice brings nothing. The cost is a longer `spec.md`, tokens that nobody has measured, and code that stays readable in the commits of the pull request, in a public repository for everyone. No study that we found compares an agent that builds a prototype first with one that writes the spec first, or tests any of these limits. They are guesses, as is the rule of one prototype for each question, and the trial project will test them. See [agents/prototypes.md](../docs/research/agents/prototypes.md).
