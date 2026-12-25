# Issues

An issue describes one piece of work: why it is needed, and how we will know it is done. Humans and agents start work from it, so it must make sense on its own.

## When an issue is required

Open an issue before starting any change. There are only two exceptions:

- Fixing typos, broken links or formatting, when the meaning and behaviour stay the same.
- Dependency updates that a bot opens as a pull request.

When unsure, open an issue.

## Type

Give every issue one of GitHub's issue types.

| Issue type | Use it when | Template |
|---|---|---|
| `Bug` | Something that exists does not work as agreed | Bug report |
| `Feature` | The work adds or changes something that people who use the product can see | Work item |
| `Task` | Any other work, such as documents, tools, refactoring or research | Work item |

The bug template sets the type. For any other work, set it yourself.

Do not add, rename or delete a type. Types are managed for a whole account, so a change affects every repository in it.

## Title

- For a bug, state the problem: `Local branch stays after a squash merge`.
- For any other work, start with a verb and say what will be done: `Define the issue title format`.
- Make the work clear, and leave only one way to read it. This matters more than keeping the title short.
- Do not add a prefix such as `[Bug]`. The [issue type](#type) already shows it.

## Content

Start from a template. Each one explains its own sections.

- [Bug report](../.github/ISSUE_TEMPLATE/1-bug-report.md): something does not work as agreed.
- [Work item](../.github/ISSUE_TEMPLATE/2-work-item.md): any other work.

## Size

- One issue leads to one pull request.
- Split the work if it will not fit within the [branch time limit](branches.md), or if the title needs "and" to join two pieces of work.
- Make each issue something that can be checked on its own.

## Large work

Work that needs several pull requests gets a parent issue with sub-issues, one level deep. The parent states the overall goal and has no branch or pull request of its own.

Large work also gets an `intent.md`, which holds what is wanted and why. The parent issue sums it up briefly and links to it. Smaller work does not need one, because the Context section does that job.

**Until Step 4.1 of the [roadmap](../ROADMAP.md) is done, large work does not need an `intent.md`,** because its format is not chosen yet. Write what is wanted and why in the Context section of the parent issue, then go straight to splitting the work into sub-issues.

1. Open the parent issue, and a first sub-issue for writing `intent.md`.
2. When `intent.md` is merged, split the rest of the work into sub-issues.
3. Give each sub-issue its own branch and pull request.
4. When every sub-issue is closed, a human checks the parent's acceptance criteria and then closes it.

## Work that waits for other work

Record it with GitHub's **Blocked by** relationship. Do not only mention it in the text.

## Creating an issue with `gh`

`gh issue create` does not read the templates when you pass a body. Copy the sections from the template into a file, fill them in, and pass that file with an [issue type](#type):

```bash
gh issue create --title "Let customers set a new password from a reset link" --body-file issue.md --type Feature --parent 40 --blocked-by 42
```

Leave out `--parent` and `--blocked-by` when they do not apply. When an agent writes the issue, add the [closing line](../CONTRIBUTING.md#text-written-by-an-agent) at the end of the file.

If the command fails, check whether the issue exists before running it again. `gh` creates the issue first, then sets its type and links, so a second run can create a duplicate.

**Why:** one issue for each pull request keeps a clear path from a commit back to the reason for it. Clear criteria tell an agent when to stop and a reviewer what to check. GitHub allows only one type for each issue, so an issue cannot be marked as two sorts of work.
