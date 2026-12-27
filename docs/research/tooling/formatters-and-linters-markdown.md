# Formatters and linters for Markdown

A formatter fixes how a file is laid out. A linter reports mistakes, such as a link to a heading that does not exist.

## What the sources say

| | rumdl | markdownlint-cli2 | Prettier | dprint | mdformat |
|---|---|---|---|---|---|
| Version compared | 0.4.4 | 0.25.0 | 3.10.3 | 0.67.2 | 1.0.0 |
| Finds mistakes | 96 rules | 53 rules | No | No | No |
| Checks the format without changing files | Yes | Not apart from linting | Yes | Yes | Yes |
| Links to files | Yes | With an add-on | No | No | No |
| Links to headings in other files | Yes | With an add-on | No | No | No |
| Tables | Leaves them alone by default | Has a rule, on by default | Always aligns them | Aligns them, can be turned off | Needs a plugin |
| Needs | Nothing | Node | Node | Nothing | Python |
| Recorded in `mise.lock` | Checksum | Version and dependencies | Version and dependencies | Checksum, but not for its plugins | Version and dependencies |

**rumdl**

- It is in beta. What it reports, and how it formats, can change between minor versions.
- One person does most of the work.
- Versions up to 0.4.3 have a serious security problem: the settings of a repository could make them delete or overwrite files outside it. Version 0.4.4 fixes it.
- It checks a link to a heading only if it reads the other file in the same run.
- It skips absolute links and links in HTML comments by default, and never checks addresses on the web.
- Its formatter applies the fix of every rule that is on, not only changes to spacing. `unfixable` stops this for the rules it names.

**Other link checkers**

- lychee checks links to files and headings without a network. It needs no runtime.

## What we observed

Tested on 2026-12-26 with rumdl 0.4.4, on one Mac with Apple silicon.

- With the rules for line length and bold lines turned off, and exceptions for files that do not start with a heading, 41 of our 45 files passed. The other four broke only the rule on blank lines between list items. All passed once that rule allowed blank lines around a code block in an item.
- It found every link we broke on purpose: to a file, to a heading in the same file, and to a heading in another file. When we gave it only the file with the broken link, it missed the last kind.
- By default, the formatter added an empty cell to a table row with a missing one, and changed the level of a heading that skipped one. It also turned a second main heading into a smaller one, after which the linter passed. With `unfixable`, it left all three alone and the linter reported them.
- The formatter also renumbered a list with a missing number, repaired a link with swapped brackets and removed the `$` in front of a command.
- It does not notice a broken YAML block at the top of a file.
- Checking all files took less than a tenth of a second.

## Limits of the evidence

- Only rumdl was run. The other columns come from documentation and source code.
- The pages that compare rumdl with other tools are written by its author.
- We did not check how well lychee matches GitHub's names for headings.
- Nothing was tested on Linux or Windows.

## Sources

Read on 2026-12-26 by a research subagent.

- rumdl: [README](https://github.com/rvben/rumdl/blob/v0.4.4/README.md), [stability](https://github.com/rvben/rumdl/blob/v0.4.4/docs/stability.md), [settings](https://github.com/rvben/rumdl/blob/v0.4.4/docs/global-settings.md), [checking links](https://github.com/rvben/rumdl/blob/v0.4.4/docs/link-validation.md), [links to headings](https://github.com/rvben/rumdl/blob/v0.4.4/docs/md051.md), [blank lines in lists](https://github.com/rvben/rumdl/blob/v0.4.4/docs/md076.md) and the [security advisory](https://github.com/rvben/rumdl/security/advisories/GHSA-295v-wm9h-qg3w)
- [markdownlint-cli2](https://github.com/DavidAnson/markdownlint-cli2/blob/v0.25.0/README.md) and markdownlint's [rule for headings in links](https://github.com/DavidAnson/markdownlint/blob/v0.42.2/doc/md051.md)
- Prettier: [command line](https://github.com/prettier/prettier/blob/3.10.3/docs/cli.md) and [how it prints tables](https://github.com/prettier/prettier/blob/3.10.3/src/language-markdown/print/table.js)
- dprint: [command line](https://github.com/dprint/dprint/blob/main/website/src/cli.md) and the [options of its Markdown plugin](https://github.com/dprint/dprint-plugin-markdown/blob/0.31.1/deployment/schema.json)
- [mdformat](https://github.com/hukkin/mdformat/blob/1.0.0/README.md)
- [lychee](https://github.com/lycheeverse/lychee/blob/lychee-v0.24.2/README.md)
- [mise.lock](https://github.com/jdx/mise/blob/v2026.12.18/docs/dev-tools/mise-lock.md)

## Used by

- [COMMANDS.md](../../../COMMANDS.md) and [.rumdl.toml](../../../.rumdl.toml)
