# Wongchon

Wongchon sets the rules and practices for building software with AI agents. Agents do most of the work, humans review it, and every project that adopts Wongchon works the same professional way. You define what your project needs; Wongchon defines how the work moves from idea to production.

*Wongchon* (วงจร, read *wong-chon*) is a Thai word. Here it means a cycle: something that comes back around, as software work does after each release.

## Why it exists

Good tools for building software with agents already exist, but they can leave the process open. Every new project then has to settle the same questions again: how to merge, how to write commits, issues and pull requests, and whether a second agent reviews the work.

Wongchon settles these questions once. It gives one decided rule instead of a list of options. Its [principles](docs/principles.md) say how strict that is, and what is left to the agent and to other tools.

## Which projects it fits

- **New projects** are the best fit, because they have no process to replace.
- **Existing projects** can use it too. If your process differs from Wongchon's, there are two choices: change to Wongchon's rules, or do not use Wongchon. It does not support a mix of the two. Only a [short list of values](docs/principles.md#what-adopters-may-adjust) can be adjusted.

## Status

Wongchon is at the design stage. There is nothing to install yet. The rules are being agreed one topic at a time, and the [roadmap](ROADMAP.md) shows what is settled and what comes next.

## What it will be

- **For:** solo developers and small teams.
- **Works with:** Claude Code, as a plugin, and GitHub. Other agents and platforms may follow later.
- **Structure:** six stages, adapted from Anthropic's [AI-native SDLC playbook](docs/research/agents/ai-native-sdlc.md): Define, Design, Build, Verify, Deploy and Maintain.
- **Focus:** Git and GitHub standards that are enforced, not just recommended. The other stages stay lean: Wongchon mainly covers [what is handed over between them](conventions/handoffs.md).

Wongchon will be tested on a trial project before any real project depends on it.

## Documents

| Document | What it covers |
|---|---|
| [CONTRIBUTING.md](CONTRIBUTING.md) | Where to find the Git and GitHub rules, and which are still open |
| [conventions/](conventions/) | Git and GitHub rules, one file per topic |
| [COMMANDS.md](COMMANDS.md) | How to set up a clone, and the commands every project has |
| [AGENTS.md](AGENTS.md) | Instructions for AI agents working in this repository |
| [ROADMAP.md](ROADMAP.md) | Phases, steps and current status |
| [GLOSSARY.md](GLOSSARY.md) | Words with a fixed meaning in this project |
| [docs/principles.md](docs/principles.md) | The principles behind the rules, what adopters may adjust, and what Wongchon does not cover |
| [docs/project-contents.md](docs/project-contents.md) | What a project gets when it adopts Wongchon, and where each rule goes |
| [docs/decisions/](docs/decisions/) | What we chose and why, one file per decision |
| [docs/research/](docs/research/) | What outside sources say, with one folder per subject |

## Licence

Wongchon has the [MIT-0 licence](LICENSE). You may use, change and pass it on, also in a private or commercial project, and you do not have to keep our copyright notice. Material from other projects keeps its own licence, such as the files in [schemas/](schemas/). [ADR-0004](docs/decisions/0004-use-mit-0-as-the-licence.md) says why we chose it.
