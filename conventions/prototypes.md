# Prototypes

A prototype is code that is built quickly to answer one question about the design, before a person has accepted `spec.md`. It is thrown away afterwards. No work needs one: use it only when nothing cheaper gives the answer.

A prototype belongs to the stage Design. It never replaces the yes to [`spec.md`](work-documents.md#writing-them) or `plan.md`, and it does not start the build. In large work, it belongs to the sub-issue that writes `spec.md`.

## The limits

An agent may build a prototype without asking only if all four are true:

1. **The work is medium or large.** Small work has no Design stage, so there you just build. If a question turns out to be about the design, the work [is not small](issues.md#work-size).
2. **It answers one question.** The answer would change the design, and reading, research or asking the person cannot give it. Several versions that answer the same question, such as three layouts of a page, are one prototype.
3. **It runs only on the computer where you work,** which can be the machine of a cloud session. It uses no real data, no secrets, no new account, no outside service, even a free one, and no package that the project does not have yet. Installing the packages that the project already names is fine.
4. **It stops at the answer.** Leave out tests, error handling and everything else that the question does not need.

**For anything beyond the limits, ask first.** Say which limit it goes beyond, what you want to build and why. A yes covers only that prototype. Write it [under the question in `spec.md`](work-documents.md#recording-a-yes). The rules on [risky commands](risky-commands.md) still apply after it.

In a new project without packages, a prototype with a framework is beyond the limits. After a yes, the person still chooses every point of the [tech stack](tech-stack.md#how-it-is-approved).

## The steps

1. **Write the question first.** Start `spec.md` with the section [What a prototype showed](#what-a-prototype-showed). Write the question, and which result would lead to which choice. Commit it before the code of the prototype.
2. **Build it on the work branch,** in the folder `prototype/` inside the [folder of the work](work-documents.md#where-they-live), such as `docs/active-work/42-reset-password-link/prototype/`. Commit it. It needs no branch and no worktree of its own, so nothing more counts towards the [limit on open branches](branches.md).
3. **Write down the result** in `spec.md`, and finish the rest of the file. Tell the person in chat what you tried and what came out when you ask for the yes to `spec.md`. In large work, do so when you ask for the merge.
4. **Delete the folder `prototype/`** without asking, and revert every change that the prototype made to other files:
   - **Medium work:** after the yes, and before the first change of the real build. Until then, the person can open the prototype while reading the spec. If the [risk level](issues.md#risk-level) is High, the yes is the one to `spec.md` and `plan.md` together.
   - **Large work:** before the pull request with `spec.md` is ready for review, so that the code never reaches `main`.
5. **Write the real build anew** from `spec.md`.

**A small part may move into the real build** if the accepted `spec.md` names it and it gets a test. A small part works by itself, such as one function or one query. A screen is always written anew. Take the part from the commit that `spec.md` links to.

## What a prototype showed

`spec.md` has this section only if the work had a prototype. If there were several, each with a question of its own, write the four points for each:

1. **The question,** and which result would lead to which choice. Written before the code. A yes to go beyond the limits stands here too.
2. **What was tried and what came out,** with a link to the commit that still has the code, by its full ID.
3. **What the result does not prove,** such as how it behaves with real data.
4. **The small parts that will move** into the real build. Leave this point out if there are none.

## Special cases

- **The result does not settle the question.** Do not build a second prototype for it. Put the question under To confirm in `spec.md`, with what you saw.
- **The result ends the work.** Tell the person. If they agree to stop, sum up the question and the result in a comment on the issue before it is closed, because there will be no pull request that links to `spec.md`.
- **The prototype has to change a real file,** such as an existing page. Do that in a commit of its own, so that it can be reverted with `git revert`.
- **A short script that needs nothing from the project** and is finished in the same session may be in a temporary folder outside the repository. `spec.md` then holds the script itself in place of the link.
- **The question comes up during the build.** If the answer would change the accepted `spec.md`, [go back to Design](handoffs.md#going-back-to-an-earlier-stage) for that part. The same limits and steps apply. Delete the folder before you go on with the build of that part, or, if the change to `spec.md` [needs a yes](work-documents.md#departing-from-them), after that yes.
- **A vulnerability that is fixed in private.** Never commit the prototype, not even in the private fork. Write the question in a file outside the repository before you build. The section goes in the [comment that holds the spec](vulnerability-reports.md#work-size-risk-and-documents), with the important lines of the code in place of the link.

**Why:** some questions about a design can only be answered by trying something, and a guess in `spec.md` is found out late. The agent does not ask each time, because code that runs only on its own computer and is thrown away is easy to undo, and the person sees the result before the build. The tools that we compared do not agree on this: superpowers asks first, and we found no such question in pstack. The limits name things that can be checked, because agents [do not reliably notice danger](../docs/research/agents/when-to-ask.md) themselves. The meaning of each result is written first, because a bar that is set afterwards makes the result look better. The code is on the work branch, because it can then use the code and the packages of the project, and work can go on from another computer. It is thrown away because it skips tests and error handling on purpose, and because code that agents keep extending got worse in most runs of one test. It is deleted before the build because agents that were shown existing code considered fewer options in some design tasks. Small parts may move, because writing the same function twice brings nothing. The cost is a longer `spec.md`, tokens that nobody has measured, and code that stays readable in the commits of the pull request, in a public repository for everyone. No study that we found compares an agent that builds a prototype first with one that writes the spec first, or tests any of these limits. They are guesses, as is the rule of one prototype for each question, and the trial project will test them. See [agents/prototypes.md](../docs/research/agents/prototypes.md).
