# ADR-0009: Keep the rules in the project's repository, in files of Wongchon's own

[@vasapolrittideah](https://github.com/vasapolrittideah) decided this on 2026-12-31, one topic at a time, in [issue #248](https://github.com/vasapolrittideah/wongchon/issues/248).

## Context and problem statement

Wongchon's rules exist only in this repository, in 34 files with about 174,000 tokens, estimated from their length. A project that adopts Wongchon needs them where its agents, its people and its cloud sessions find them. A Claude Code plugin will bring skills and hooks, but each person has to install it, and [not every reader sees what is in it](../research/agents/where-claude-code-finds-rules.md#what-the-sources-say). Some of the text is only for this repository. Where is each rule, and which files of a project does Wongchon touch?

## Considered options

The option in bold was chosen.

| Question | Options |
|---|---|
| Where is the text of the rules? | All of it in the plugin · **All of it in files in the project's repository, which the plugin brings there** · A part in each |
| How is text that is only for this repository kept apart? | **In files of its own** · With markers inside a file, and a script that removes the marked parts · In two copies kept by hand |
| How much of the reasons under "Why" do projects get? | All of it · None, only a link · **A short reason, with a link to the rest** |
| Which file holds what every session needs? | **`.claude/rules/wongchon.md`, a file of Wongchon's own** · A block between two markers in the project's `AGENTS.md` or `CLAUDE.md` · A line in `CLAUDE.md` that imports a file of Wongchon |
| Which folder holds the files that are read when needed? | **`.wongchon/`** · `wongchon/` · `.claude/wongchon/` · `docs/wongchon/` |
| How are the files in that folder arranged? | **As in this repository: `README.md`, `GLOSSARY.md` and `REVIEW.md`, and the rest in `conventions/`** · All in one folder · Only `README.md` outside `conventions/` · In one folder for each subject |
| Who owns the documents at the root of a project? | **The project** · Wongchon |
| Where are the review criteria? | **`.wongchon/REVIEW.md`** · `REVIEW-WONGCHON.md` at the root |
| Where is the list of what a project gets? | **[docs/project-contents.md](../project-contents.md)** · `README.md` · This record · A data file that a script reads |
| When are the rule files changed for this? | **In Steps 4.6 and 4.8 of the [roadmap](../../ROADMAP.md)** · At once · In an issue of its own before Step 4.6 |

What the options cost in every session:

| Option | Tokens | Measured? |
|---|---|---|
| In the repository, with one file that every session loads | About 6,250 | Yes, with a draft of that file |
| In the plugin, with the same instructions from a hook | About the same, but split into two texts, because a hook can add at most 10,000 characters at once and the draft has 18,489 | No. We measured only the part that points to the rule files, about 2,100 in both places |
| In the plugin, with one skill for all files | About 50, but nothing says when to open which file | Yes |
| In the plugin, with one skill for each file | About 1,600 | Yes |
| A part in each place | Between these values | No, a guess |

## Decision outcome

[docs/project-contents.md](../project-contents.md) says what goes where. The reasons:

- **In the repository,** because agents, people and cloud sessions then see the same rules, in the version that belongs to the commit, and a changed rule reaches a project through a pull request. In our test, an agent also [needed permission](../research/agents/where-claude-code-finds-rules.md#what-we-observed) to read a rule file inside a plugin. Tokens did not decide this, because the same instructions cost the same in both places.
- **Files of its own for what is only for this repository,** because Wongchon then follows the text that projects get. The [five tools that we looked at](../research/tooling/delivering-rules-to-projects.md#what-the-sources-say) keep their own rules apart in the same way.
- **A short reason,** because it helps an agent in a case that the rule does not name, while results of our own tests cost tokens in every project.
- **A file in `.claude/rules/`,** because Claude Code loads it beside a project's own files, which then never have to be changed. Tools that write a block into such a file have [lost text of their users](../research/tooling/delivering-rules-to-projects.md#what-the-sources-say).
- **`.wongchon/` with a dot,** because the name shows that the folder belongs to a tool and not to the work of the project, and does not tie the rules to Claude Code, as `.claude/wongchon/` would. On macOS, the dot does not hide the rules from an agent, because [Claude Code's usual search found them](../research/agents/where-claude-code-finds-rules.md#what-we-observed). We did not try Windows, where it searches with another tool.
- **The same arrangement as here,** because the links between these files then work in both places without a change. Only links to and from other files, such as `AGENTS.md`, have to change. Any other arrangement changes at least the 108 links between `conventions/` and the two files beside it.
- **The project owns its documents,** because an update can then replace Wongchon's files without touching anything that the project wrote.
- **The review criteria beside the other rules,** because the agent's review opens the file that the rules name. Only [`/code-review` needs a file at the root](../research/agents/where-claude-code-finds-rules.md#what-we-observed), and no step of ours asks for that command.
- **Later steps change the files,** because Steps 4.6 and 4.8 go through every rule anyway, and issues that are still open decide on many of the parts.

### Consequences

- Good, because everyone who works on a project has the same rules, also without the plugin.
- Good, because the rules can move into the plugin later by deleting files from a project. The other way, every project would have to add them.
- Bad, because a project gets about 30 more files, and an update changes many lines at once.
- Bad, because the files can go out of date or be changed by hand. Claude Code does not protect `.wongchon/` as it protects `.claude/`. In a [study of copied skills](../research/tooling/delivering-rules-to-projects.md#what-the-sources-say), 40.2% of the copies that nobody had changed had missed an update. Step 5.4 has to deal with both.
- Bad, because the plugin and the rule files in a project can have different versions.
- Bad, because `/code-review`, Anthropic's Code Review and agents other than Claude Code do not find the rules by themselves.
- Bad, because the rule files stay mixed until Steps 4.6 and 4.8 are done.
