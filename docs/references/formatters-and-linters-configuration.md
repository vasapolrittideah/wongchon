# Formatters and linters for configuration files

This covers TOML, YAML and JSON. A schema is a list of the settings that a file may have, so checking against one finds a misspelled setting.

## What the sources say

No tool we found without a runtime finds mistakes in all three formats.

| Tool | Version compared | Formats | Finds mistakes |
|---|---|---|---|
| `mise fmt` | 2026.12.17 | Only mise's own TOML files | Syntax, duplicate settings |
| tombi | 1.12.6 | TOML | Syntax, schemas |
| taplo | 0.10.0 | TOML | Syntax, schemas |
| ryl | 0.31.0 | YAML, and YAML at the top of Markdown files | 30 rules, schemas |
| yamlfmt | 0.21.0 | YAML | No |
| Biome | 2.6.12 | JSON, YAML | Yes, but few rules for YAML |
| oxfmt | 0.84.0 | All three | No |
| dprint | 0.67.2 | All three, with plugins | No |
| Prettier | 3.10.3 | JSON, YAML, and TOML with a plugin | No |

- yamllint needs Python, and Prettier needs Node. The others need no runtime.
- tombi had eight releases in 30 days, and one person does most of the work. Its one security advisory was fixed in version 1.8.0.
- tombi downloads schemas from SchemaStore by default and keeps them for 24 hours.
- taplo has had no release since May 2025.
- ryl is below version 1.0 and still makes changes that break older settings.
- lefthook accepts settings in TOML as well as YAML, and can check them itself.

## What we observed

Tested on 2026-12-26 with tombi 1.12.6, rumdl 0.4.4 and mise 2026.12.17, on one Mac with Apple silicon.

- **Misspelled settings:** mise only warns about a misspelled `min_version`, then runs without the limit. tombi reports it as an error.
- **Warnings:** tombi gives only a warning for some misspelled settings of rumdl, and passes. It fails with `--error-on-warnings`. rumdl needs `--deny-config-warnings` to fail for the name of a rule that does not exist.
- **Network:** with no network and no saved schemas, `tombi lint` and `tombi format` fail. With `--offline` and no saved schemas, `tombi lint` passes without checking the settings and does not say so.
- **Copies of the repository:** tombi and rumdl both read a Git worktree inside the project folder, and rumdl then reported errors there. Both skip it when `.gitignore` lists the folder. Claude Code [puts its worktrees](https://code.claude.com/docs/en/worktrees) in `.claude/worktrees/`.
- **Personal settings:** without a settings file in the project, tombi uses the person's own, which changed the result of the format check.
- **Lock file:** `mise lock` recorded a checksum for both tools on seven systems, including Linux and Windows.

## Limits of the evidence

- Only mise, rumdl and tombi were run. The rest comes from documentation and source code.
- The schemas on SchemaStore can change at any time, so a file that passes today may fail later without a change.
- Biome and ryl were compared only briefly. Look at both again when choosing a tool for YAML.

## Sources

Read on 2026-12-26 by a research subagent.

- [mise fmt](https://github.com/jdx/mise/blob/v2026.12.17/docs/cli/fmt.md)
- tombi: [documentation](https://github.com/tombi-toml/tombi/tree/v1.12.6/docs/src/routes/docs), [releases](https://github.com/tombi-toml/tombi/releases) and the [security advisory](https://github.com/tombi-toml/tombi/security/advisories/GHSA-6wm9-v9g6-3gfp)
- [taplo](https://github.com/tamasfe/taplo)
- ryl: [README](https://github.com/owenlamont/ryl/blob/v0.31.0/README.md) and [YAML in Markdown](https://github.com/owenlamont/ryl/blob/v0.31.0/docs/markdown.md)
- [yamlfmt](https://github.com/google/yamlfmt/blob/v0.21.0/README.md)
- [Biome: supported languages](https://biomejs.dev/internals/language-support/)
- [oxfmt: supported languages](https://oxc.rs/docs/guide/usage/formatter/language-support.html)
- [dprint plugins](https://dprint.dev/plugins/)
- lefthook: [settings](https://github.com/evilmartians/lefthook/blob/v2.3.3/docs/configuration/README.md) and [validate](https://github.com/evilmartians/lefthook/blob/v2.3.3/docs/usage/commands/validate.md)

## Used by

- [COMMANDS.md](../../COMMANDS.md), [tombi.toml](../../tombi.toml) and [mise.toml](../../mise.toml)
- The notes for step 1.6 in [ROADMAP.md](../../ROADMAP.md)
