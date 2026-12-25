# Cloud sessions

Claude Code can run on a person's computer or in the cloud. This file covers the differences that affect our Git and GitHub rules.

## What the sources say

**Posting on GitHub**

- When a GitHub App acts for a person, GitHub shows that person's avatar with the app's badge.
- In 30 recent public pull requests with the closing line of a cloud session, GitHub recorded the `claude` app every time. In 30 with the closing line of a local session, it recorded no app.
- A person can register an app of their own and let it act for them. Its tokens last 8 hours and have to be renewed.

**Commands**

- `gh pr` and `gh issue` do not work in a cloud session. `gh api` does.
- A cloud session cannot delete a branch or push a tag.

**What a cloud session can see**

- It starts from a fresh clone of the repository on GitHub, so it does not see work that was not pushed.
- It reads settings, skills and hooks from the repository, not from the person's computer.

## Limits of the evidence

- We tested nothing in a cloud session. Parts of the documentation were read through a tool that summarises pages.
- We found no supported way for a local session to post through the `claude` app, but we did not read every page.
- The documentation we read does not say whether a cloud session can use the memory that Claude Code keeps on a computer.
- That an app of our own would show its own name and logo is our conclusion. We did not try it.

## Sources

Read on 2026-12-25 by research subagents.

- [Claude Code on the web](https://code.claude.com/docs/en/claude-code-on-the-web), [cloud environments](https://code.claude.com/docs/en/cloud-environments) and [settings](https://code.claude.com/docs/en/settings)
- [A GitHub App that acts for a person](https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/authenticating-with-a-github-app-on-behalf-of-a-user) and [its tokens](https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/generating-a-user-access-token-for-a-github-app)
- The 60 pull requests were found with GitHub's search for the two closing lines.

## Used by

- The notes for step 1.7 in [ROADMAP.md](../../ROADMAP.md)
