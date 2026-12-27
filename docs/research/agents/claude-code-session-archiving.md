# Archiving Claude Code sessions

What happens when a Claude Code session is archived in the desktop app, on the web and in the terminal, whether Claude can do it, how to find the sessions that belong to one piece of work, and what nesting one session under another changes. When to start a new session is in [agents/workflow.md](workflow.md).

## What the sources say

**In the desktop app**

- A person archives a session from its menu in the sidebar. It moves to the archived sessions, where Unarchive brings it back.
- Archiving can delete the session's worktree. What the app keeps, and for how long, is in [agents/claude-code-worktrees.md](claude-code-worktrees.md).
- A setting archives a session by itself when its pull request merges or closes. It skips cloud sessions and sessions that are still running. The documentation tells people to turn it on, but does not state the default.
- A person can ask Claude to archive sessions, such as those whose pull requests have merged. An approval card appears first, except in Auto mode and Bypass permissions mode.
- Claude sees only the sessions that the desktop app runs itself: local, SSH and WSL. It does not see cloud sessions, or those started in the terminal or in VS Code. It never lists the session that it is asked from. By default it sees the 20 most recently active sessions and leaves out archived ones.
- A session that a person starts from a task that Claude suggests appears under the current session in the sidebar.

**On the web**

- A person archives a session from its menu, which removes it from the sidebar, and can bring it back with Unarchive. Deleting is separate and cannot be undone.
- An archived cloud session accepts no new messages.

**In the terminal**

- `Ctrl+E` in the session picker archives the highlighted session or brings it back, and `Ctrl+S` shows the archived ones. This works only if the picker shows these keys.
- Archiving hides the session from the picker. Claude Code still deletes its transcript under the usual rules for old sessions.
- `claude --from-pr <number>` opens the picker with only the sessions linked to that pull request.

## What we observed

On December 27, 2026, we worked from a session in the desktop app, version 20.3155.1, on a Mac.

**The list of sessions and the tools**

- Each of the 20 entries had a title, a folder and one pull request with its state. None had a field for the issue.
- The pull request did not always identify the issue. Two sessions titled with different issue numbers had the same pull request, and another pull request appeared on three sessions.
- The session had a tool that archives one session at a time and can also archive the current one, which ends the conversation. Its description says that a session that is still working is not archived.
- The same description says that archiving a session also archives its side sessions, if they share its worktree, or have finished and have no open pull request of their own. It does not say what a side session is. The descriptions of two related tools show that it is nested under another session, usually the one that started it, and that a person can also place a session there. The documentation pages that we read do not use the term, and do not say that a nested session is archived with the one above it.
- The session also had tools that start a session and move one to the top level. According to their descriptions, a new session gets either a brief or a copy of the whole conversation. It is nested under the session that started it, which is told when the new one ends a turn. Moving it to the top level stops both that and being archived together. The tool refuses to move a session that a person placed there, or one that shares another session's worktree.

**A test with throwaway sessions**

We started two sessions, and one of them, the parent, started four more. Then we archived the parent with the tool:

| Session under the parent | What happened to it |
|---|---|
| Finished, with a worktree of its own | Archived with the parent |
| Finished, in the parent's worktree | Archived with the parent |
| Waiting for an answer to a question from the `AskUserQuestion` tool | Not archived. It moved under the session above the parent |
| Finished, but moved to the top level before | Not archived |

- Moving a session to the top level worked at once, also while it was still working. The session that started it got no report when it finished. The parent, which had stayed nested, did report.
- The parent had ended its turn, but started working again by itself when its nested sessions finished.
- The tool refused to archive a session directly while its question from the `AskUserQuestion` tool was open, and said that the session was still working. We tested this with a seventh session, and its transcript showed no answer. The tool that stops a session refused too, and said that the session was waiting for the person.
- After the question in the first waiting session was answered and its turn had ended, the tool archived it.
- Unarchive brought a session back with its conversation. It did not come back to its archived parent, but moved under the session above.
- About two minutes after archiving, the worktree folders were still there, including an ignored file, but no longer had a branch checked out. The branches were still there too. We then removed both by hand.

## Limits of the evidence

- Each result comes from one run with small sessions that did no real work. We did not test the web or the terminal, a session with uncommitted changes or an open pull request, archiving the current session, or one that a person nested by hand.
- We do not know when the app deletes the worktree of an archived session, because we removed ours after a few minutes.
- A session that ends its turn with a question in plain text is probably idle to the app, like a finished one. We did not test this.
- We compared the sessions by title only, and did not read them to see which issues they worked on.
- In the pages listed below, we found no way for Claude to archive a session on the web or in the terminal, and no way to find sessions by issue. We did not read the whole documentation.
- We found no source that recommends archiving sessions when an issue is finished. That is our own choice.

## Sources

Read on 2026-12-27. A research subagent found the pages, and the agent that wrote this file checked each claim against their text.

- Claude Code: [desktop](https://code.claude.com/docs/en/desktop#archive-a-session), [work across sessions](https://code.claude.com/docs/en/desktop#work-across-sessions), [the web](https://code.claude.com/docs/en/claude-code-on-the-web#archive-sessions) and [sessions](https://code.claude.com/docs/en/sessions#archive-a-session)

## Used by

- The rule on nested sessions in [conventions/issues.md](../../../conventions/issues.md#one-issue-in-each-session)
- The steps for archiving sessions in [conventions/merging.md](../../../conventions/merging.md#archiving-the-sessions)
