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
- tombi downloads schemas from SchemaStore by default and keeps them for 24 hours. If it cannot download a newer copy after that, it uses the old one.
- tombi first downloads a catalog, which is the list that says which schema belongs to which file. It does this even if every file has a schema of its own in `tombi.toml`. If the catalog cannot be downloaded and no copy is saved, the command fails.
- tombi does not try a failed download again, and has no setting for it. We found no change to this up to version 1.12.8.
- A schema can be a file in the repository, named under `[[schemas]]` in `tombi.toml`. It goes before the catalog.
- tombi has a catalog and the schemas for `tombi.toml`, `Cargo.toml` and `pyproject.toml` built in. `catalog.paths` can point to that catalog, so that nothing is downloaded for them.
- mise, rumdl, ryl, lefthook and Ruff each keep the schema of their settings file in their own repository, under the MIT licence. The copies on SchemaStore were not the same as those of the versions we use.
- taplo has had no release since May 2025.
- ryl is below version 1.0 and still makes changes that break older settings. One person does most of the work. It has no version for a Mac with an Intel chip.
- ryl has no rules until its settings turn some on, and then fails if there are none.
- Biome has nine rules for YAML, and eight of them can still change in any release. It reads YAML at the top of a Markdown file only as part of its own Markdown support, which would overlap with rumdl.
- Biome formats and checks YAML and Markdown by default. `files.includes` in its settings limits it to some files.
- For JSON, the only one of its default rules that matters for ordinary files finds repeated keys. It does not check a file against its schema.
- Biome allows comments in `.jsonc` files and in some well-known files, such as those in `.vscode/`. It does not know `.json5`.
- A warning from Biome fails only with `--error-on-warnings`. If no file matches, it fails.
- Even a patch release of Biome can change how it formats files.
- lefthook accepts settings in TOML as well as YAML, and can check them itself.

## What we observed

Tested on 2026-12-26 and 2026-12-27 with tombi 1.12.6, rumdl 0.4.4 and mise 2026.12.17, on one Mac with Apple silicon. The tests of settings files also used ryl 0.31.0, lefthook 2.3.3 and Ruff 0.17.8. For the tests without a network, we sent every download to an address that does not answer.

- **Misspelled settings:** mise only warns about a misspelled `min_version`, then runs without the limit. tombi reports it as an error.
- **Warnings:** tombi gives only a warning for some misspelled settings of rumdl, and passes. It fails with `--error-on-warnings`. rumdl needs `--deny-config-warnings` to fail for the name of a rule that does not exist.
- **Network:** with no network and no saved schemas, `tombi lint` and `tombi format` fail. With `--offline` and no saved schemas, `tombi lint` passes without checking the settings and does not say so.
- **One missing schema:** when only the schema of rumdl was missing, `tombi lint --error-on-warnings` printed a warning and `6 files linted successfully`, then failed.
- **Old copies:** with no network and saved schemas that were too old, `tombi lint` passed.
- **Without downloads:** with the built-in catalog, copies of the schemas of mise and rumdl, no network and no saved schemas, `mise run check` passed. A misspelled setting in each of our six TOML files made `mise run lint` fail.
- **A file without a schema:** with the built-in catalog, tombi passed a TOML file that it had no schema for, and did not say so.
- **Who finds a misspelling:** we misspelled 39 names of settings and tables, one at a time, in the settings files of rumdl, ryl, lefthook and Ruff. The tool that each file belongs to found 38, and tombi with the schemas from SchemaStore found 36. tombi found none that the tool itself missed. Both missed a misspelled `pre-push` in `lefthook.toml`.
- **Who finds a wrong value:** we put 18 wrong values, one at a time, in the same four files, such as text in place of `true`. tombi with the schemas from SchemaStore found all 18. ryl, lefthook and Ruff found all 12 in their own files. rumdl found one of six in `.rumdl.toml`, even with `--deny-config-warnings`, and ignored the others without a message. tombi found all six with a copy of rumdl's own schema.
- **The schema of rumdl:** `rumdl schema generate` writes `rumdl.schema.json` in the current folder. In version 0.4.4 it was identical to the file in the repository of rumdl. `rumdl schema check` failed when that file was missing or changed.
- **Copies of the repository:** tombi and rumdl both read a Git worktree inside the project folder, and rumdl then reported errors there. Both skip it when `.gitignore` lists the folder. Claude Code [puts its worktrees](https://code.claude.com/docs/en/worktrees) in `.claude/worktrees/`.
- **Personal settings:** without a settings file in the project, tombi uses the person's own, which changed the result of the format check.
- **Lock file:** `mise lock` recorded a checksum for both tools on seven systems, including Linux and Windows.

Tested on the same day and computer with ryl 0.31.0:

- **Mistakes:** it found broken YAML and a repeated key at the top of an issue template, and a value such as `yes` that some programs read as true. The [checkers for workflows](../github/actions-workflow-checkers.md) found none of these in a template.
- **Settings:** it fails for a misspelled rule or section in its own settings file.
- **Existing files:** it changed none of our Markdown files. It ignored `.claude/worktrees/`, as the other tools do.
- **Lock file:** `mise lock` recorded six systems. The one missing is a Mac with an Intel chip.

Tested on 2026-12-27 with Biome 2.6.11 on the same computer, using our [biome.json](../../../biome.json):

- **Files:** it read `biome.json` and `renovate.json`, and left YAML and Markdown alone. It ignored `.claude/worktrees/`, including a `biome.json` there.
- **Mistakes:** it failed for a repeated key, and for an unknown setting in its own settings file.
- **Files it does not know:** it passed over a `.json5` file with a repeated key and did not say so.
- **Comments:** it removes the extra spaces that line up comments after values.
- **Lock file:** `mise lock` recorded seven systems.

## Limits of the evidence

- Only mise, rumdl, tombi, ryl, Biome, lefthook and Ruff were run. The rest comes from documentation and source code.
- The schemas on SchemaStore can change at any time, so a file that is checked against them may pass today and fail later without a change.
- The 39 misspellings cover only the settings that our files use, and the 18 wrong values are only examples.
- Biome's documentation does not say whether it sends usage data. We found no code or setting for it, but did not search everything.

## Sources

Read on 2026-12-26, and again for Biome and for the schemas of tombi on 2026-12-27, by research subagents.

- [mise fmt](https://github.com/jdx/mise/blob/v2026.12.17/docs/cli/fmt.md)
- tombi: [documentation](https://github.com/tombi-toml/tombi/tree/v1.12.6/docs/src/routes/docs), [releases](https://github.com/tombi-toml/tombi/releases), the [security advisory](https://github.com/tombi-toml/tombi/security/advisories/GHSA-6wm9-v9g6-3gfp), [how it finds a schema](https://github.com/tombi-toml/tombi/blob/v1.12.6/docs/src/routes/docs/json-schema.mdx), [saved schemas](https://github.com/tombi-toml/tombi/blob/v1.12.6/crates/tombi-schema-store/src/http_client/cached.rs), [catalogs](https://github.com/tombi-toml/tombi/blob/v1.12.6/crates/tombi-schema-store/src/store.rs), [built-in schemas](https://github.com/tombi-toml/tombi/blob/v1.12.6/crates/tombi-schema-store/src/lib.rs) and [changes up to 1.12.8](https://github.com/tombi-toml/tombi/compare/v1.12.6...v1.12.8)
- Schemas: [mise](https://github.com/jdx/mise/blob/v2026.12.17/schema/mise.json), [rumdl](https://github.com/rvben/rumdl/blob/v0.4.4/rumdl.schema.json), [ryl](https://github.com/owenlamont/ryl/blob/v0.31.0/ryl.toml.schema.json), [lefthook](https://github.com/evilmartians/lefthook/blob/v2.3.3/schema.json), [Ruff](https://github.com/astral-sh/ruff/blob/0.17.8/ruff.schema.json) and the [SchemaStore catalog](https://www.schemastore.org/api/json/catalog.json)
- [taplo](https://github.com/tamasfe/taplo)
- ryl: [README](https://github.com/owenlamont/ryl/blob/v0.31.0/README.md), [YAML in Markdown](https://github.com/owenlamont/ryl/blob/v0.31.0/docs/markdown.md), [formatter](https://github.com/owenlamont/ryl/blob/v0.31.0/docs/formatter.md) and [releases](https://github.com/owenlamont/ryl/releases)
- [yamlfmt](https://github.com/google/yamlfmt/blob/v0.21.0/README.md)
- Biome: [supported languages](https://biomejs.dev/internals/language-support/), [settings](https://biomejs.dev/reference/configuration/), [commands](https://biomejs.dev/reference/cli/), [rules for JSON](https://biomejs.dev/linter/json/rules/), [versions](https://biomejs.dev/internals/versioning/), [when it fails](https://github.com/biomejs/biome/blob/%40biomejs/biome%402.6.12/crates/biome_cli/src/runner/impls/finalizers/default.rs) and [its rules for YAML](https://github.com/biomejs/biome/tree/%40biomejs/biome%402.6.12/crates/biome_yaml_analyze/src/lint)
- [oxfmt: supported languages](https://oxc.rs/docs/guide/usage/formatter/language-support.html)
- [dprint plugins](https://dprint.dev/plugins/)
- lefthook: [settings](https://github.com/evilmartians/lefthook/blob/v2.3.3/docs/configuration/README.md) and [validate](https://github.com/evilmartians/lefthook/blob/v2.3.3/docs/usage/commands/validate.md)

## Used by

- [COMMANDS.md](../../../COMMANDS.md), [tombi.toml](../../../tombi.toml), [.ryl.toml](../../../.ryl.toml), [biome.json](../../../biome.json) and [mise.toml](../../../mise.toml)
