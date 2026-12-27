# Enforcing rules in Claude Code

What Claude Code can block by itself, and what a plugin can bring with it.

## What the sources say

**Instructions and hooks**

- Instructions in a prompt, `CLAUDE.md` or a skill are followed at the model's discretion. Hooks, deny rules and managed settings are applied by Claude Code itself. The exceptions are hooks of the types `prompt` and `agent`, where a model decides.
- The best practices advise keeping the enforced set small. The AI-native SDLC playbook advises fast hooks during Build that do not ask a human.
- A `PreToolUse` hook that ends with exit code 2 blocks the call. A deny rule still applies when a hook allows the call.
- A mod, which is code that changes Claude Code and can come with a plugin, is different. It can refuse a call. Without managed settings, a `managed-mcp.json` file or a Team or Enterprise login, it can also approve a call that a hook blocked, and some calls that a deny rule refuses.

**Deny rules**

- A Bash rule matches the text of the command. The documentation says that it is not a security boundary around the program: `Bash(curl *)` does not stop `/usr/bin/curl` or `sh -c 'curl ...'`.
- `Read(./.env)` can also stop `cat .env`, when Claude Code can analyse the command. It does not stop a script that opens the file, or a search of the whole folder such as `grep -r`.
- The documentation says that the Bash sandbox is not a security boundary either, and recommends a container or a virtual machine for real isolation.

**Plugins**

- A plugin can bring skills, agents, hooks and MCP servers, among other parts.
- No page describes a plugin that brings permission deny rules. The changelog says that a plugin can bring a `settings.json` with default settings, but we found no current list of the settings it accepts.
- A plugin's `SessionStart` hook can set environment variables for later shell commands, through `CLAUDE_ENV_FILE`. A mod can set them too.
- Claude Code ignores `permissionMode`, `hooks`, `mcpServers` and `initialPrompt` in a plugin's agent files. It accepts `tools` and `disallowedTools`.

## Limits of the evidence

- This is documentation. We tested none of it.
- Whether a plugin's `settings.json` can hold deny rules is not documented, so it needs a test.

## Sources

Read on 2026-12-25 by research subagents. Another subagent checked these claims against the sources.

- Claude Code: [best practices](https://code.claude.com/docs/en/best-practices), [hooks](https://code.claude.com/docs/en/hooks), [permissions](https://code.claude.com/docs/en/permissions), [sandboxing](https://code.claude.com/docs/en/sandboxing), [settings](https://code.claude.com/docs/en/settings), [plugin components](https://code.claude.com/docs/en/plugins/components), [plugin reference](https://code.claude.com/docs/en/plugins-reference), mods ([events](https://code.claude.com/docs/en/plugins/mods/events) and [administration](https://code.claude.com/docs/en/plugins/mods/admin)) and [changelog](https://code.claude.com/docs/en/changelog)
- Anthropic: [the AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook)

## Used by

- The notes for steps 5.1 and 5.3 in [ROADMAP.md](../../../ROADMAP.md)
