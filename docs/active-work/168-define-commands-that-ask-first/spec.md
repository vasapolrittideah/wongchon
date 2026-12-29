# Spec: commands that an agent asks about first

The spec for [issue #168](https://github.com/vasapolrittideah/wongchon/issues/168). It is a draft: the choices under To confirm are settled one at a time, and the requirements and the design follow after that. The evidence is in [harmful-commands-and-approvals.md](../../research/agents/harmful-commands-and-approvals.md) and [claude-code-auto-mode.md](../../research/agents/claude-code-auto-mode.md).

## To confirm

1. **How far a yes reaches.** What does a yes cover, and what does the agent show when it asks?
2. **Place.** Where is the rule on auto mode written?

## What a person decided

The owner of the repository decided these on 2026-12-29:

- **What decides whether a command counts:** what the command reaches, with a few examples. Not chosen: whether it can be undone, because that misses harm that others have already felt, and a list of commands, because it is never complete.
- **Production:** the systems that real users rely on, with their settings, domains and published packages.
- **Real data:** data about real people, or data that cannot be made again once it is lost, wherever it is. This includes staging and the person's own computer.
- **The work of others:** what the agent did not make itself in this piece of work, such as files that the person has not committed, a Docker volume of another project, or a test system that several people share.
- **What does not count:** for example, emptying a test database that the agent made itself, or pushing its own branch.
- **Reading from production:** the agent asks only before it reads real data or secrets. It may open a public page or look at the state of a system without asking. Not chosen: asking before every read, and never asking before a read.
- **Doubt:** the agent finds out first what the command reaches, and asks if it still does not know. Not chosen: asking at once, because people who are asked often tend to approve without reading, and going on when nothing points to production, because that is how the cases in the research began.
  - Until a check shows otherwise, the command counts as one that reaches production, real data or the work of others.
  - What counts as proof is the real value that the command will use, such as the name of the host, the cloud account or the full path. A name that sounds safe, memory, or a name without `prod` does not count.
  - The check only reads, and does not show a secret. For example, it shows the host in `DATABASE_URL` but not the password.
  - The check is for commands that change, delete or send something, or that read real data or secrets. Ordinary commands, such as editing files in the agent's own worktree, need none.
