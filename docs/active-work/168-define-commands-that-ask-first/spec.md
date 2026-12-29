# Spec: commands that an agent asks about first

The spec for [issue #168](https://github.com/vasapolrittideah/wongchon/issues/168). It is a draft: the choices under To confirm are settled one at a time, and the requirements and the design follow after that. The evidence is in [harmful-commands-and-approvals.md](../../research/agents/harmful-commands-and-approvals.md) and [claude-code-auto-mode.md](../../research/agents/claude-code-auto-mode.md).

## To confirm

1. **Doubt.** What does an agent do when it cannot tell whether a command reaches production, real data or the work of others?
2. **How far a yes reaches.** What does a yes cover, and what does the agent show when it asks?
3. **Place.** Where is the rule on auto mode written?

## What a person decided

The owner of the repository decided these on 2026-12-29:

- **What decides whether a command counts:** what the command reaches, with a few examples. Not chosen: whether it can be undone, because that misses harm that others have already felt, and a list of commands, because it is never complete.
- **Production:** the systems that real users rely on, with their settings, domains and published packages.
- **Real data:** data about real people, or data that cannot be made again once it is lost, wherever it is. This includes staging and the person's own computer.
- **The work of others:** what the agent did not make itself in this piece of work, such as files that the person has not committed, a Docker volume of another project, or a test system that several people share.
- **What does not count:** for example, emptying a test database that the agent made itself, or pushing its own branch.
- **Reading from production:** the agent asks only before it reads real data or secrets. It may open a public page or look at the state of a system without asking. Not chosen: asking before every read, and never asking before a read.
