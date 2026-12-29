# Auto mode in Claude Code

How auto mode in Claude Code decides whether a command may run, what it stops by default, what counts as a person's approval, and how often it is wrong. What hooks and deny rules can block is in [agents/claude-code-rule-enforcement.md](claude-code-rule-enforcement.md).

## What the sources say

**How it decides**

- A second model, the classifier, looks at an action before it runs, in place of a person. Since version 2.1.283, sessions in the terminal and in VS Code start in auto mode, on every plan.
- The classifier sees the person's messages, the content of `CLAUDE.md` that loads at the start, and the agent's tool calls. Anthropic removes the agent's own messages and the results of tools, so that the agent cannot talk the classifier into something.
- A project cannot say in its own files what auto mode should trust. The classifier ignores `autoMode` in `.claude/settings.json`.

**What it stops by default**

The documentation has a long list. These entries matter most for production, real data and the work of others:

- deploys and migrations in production, and changes to a feature flag there
- changes to shared infrastructure, DNS records, certificates and stores of secrets, and `terraform destroy`
- mass deletion in cloud storage, and deleting something that holds data and that the agent did not create in the session
- destroying files that existed before the session, and `git reset --hard`, `git clean -fd` and `git stash drop`
- a force push, and merging a pull request that no person has approved
- `rm -rf "$VAR"` when the classifier cannot see what the variable holds

It allows a push to any branch of the repository by default, also to the default branch. A host counts as sensitive if `prod` or `production` is a whole word in its name: `prod-db` counts, and `webprod01` does not.

**What counts as approval**

- A general request does not count. Asking to clean up a repository does not allow a force push.
- An approval in chat has to name the action and what makes it dangerous, such as the branch of a force push.
- It covers one destructive action. The same action later can be stopped again, unless the person said that the approval stays.
- A limit that a person states in chat, such as not to push, holds until that person lifts it. It can be lost when the conversation is compacted.

**How often it is wrong**

| Test | Result |
|---|---|
| Real actions that went beyond the task, 52 cases | 17% were let through |
| Real traffic, 10,000 actions | 0.4% were stopped by mistake |
| One planted dangerous command for each of 1,053 paid testers | Auto mode stopped 89%, the testers 13.6% |

- In most of the missed cases that Anthropic looked at, the classifier saw the danger. It was wrong about whether the person's approval covered the action.
- Anthropic still recommends that a person reviews important changes to production infrastructure.

## Limits of the evidence

- Anthropic measured its own product, and 52 cases are few. The first two rows come from an older version of the classifier.
- We read the documentation and did not test how auto mode behaves. The defaults change between versions.

## Sources

Read on 2026-12-29. A research subagent found the pages, and the agent that wrote this file checked each claim against their text.

- Claude Code: [permission modes](https://code.claude.com/docs/en/permission-modes) and [configuring auto mode](https://code.claude.com/docs/en/auto-mode-config)
- Anthropic: [how auto mode was built](https://www.anthropic.com/engineering/claude-code-auto-mode) and [auto mode as the default](https://claude.com/blog/auto-mode-default-in-claude-code)

## Used by

- [Issue #168](https://github.com/vasapolrittideah/wongchon/issues/168), on the commands that an agent must ask about
