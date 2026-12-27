# Languages for scripts

Which language suits the small scripts that check a repository, in a Git hook and in GitHub Actions.

## What the sources say

| | Bash | Python | Node.js | Bun | Go |
|---|---|---|---|---|---|
| On macOS | 3.2 | 3.9, only with Apple's developer tools | No | No | No |
| On GitHub's `ubuntu-26.04` runner | 5.3 | 3.14 | 24 | Not listed | 1.25 to 1.27 |
| With Git for Windows | 5.3 | No | No | No | No |
| Download through mise for a Mac | None | 25 MB | 53 MB | 68 MB | 68 MB |
| Test runner | None | Built in | Built in | Built in | Built in |
| Formatter and linter for a Mac | shfmt and ShellCheck, 9 MB | Ruff, 10 MB | Biome, 75 MB | Built in, new | Built in |
| Result depends on the locale | Yes | No | No | No | No |

- In 2019 Apple said that future versions of macOS would not include languages such as Python by default. Its Python 3.9 has had no fixes since October 2025. We found no statement about the future of Bash.
- `mise.lock` records a checksum for each of these languages except Bash, which mise does not install as one of its own tools.
- Node.js runs TypeScript files directly, and calls this stable since version 24.12.0. It does not check the types.
- Google's style guide says to rewrite a shell script that is longer than 100 lines or does not have a simple flow.
- Claude Code runs the hook commands of a plugin in `sh`, or in Git Bash or PowerShell on Windows. The pages we read name no language that every user has.

**Research**

- In AutoCodeBench (2025, table 4), Claude Opus 4 with reasoning solved 52% of the shell problems at the first try, 47% for TypeScript, 40% for Python and 37% for Go. In a smaller selection of the same problems, TypeScript came before shell. Each language had different problems, so this is not a ranking.
- A study of more than a million Bash scripts (2023) says that they often contain errors, somewhat more so when they are longer.

## What we observed

On 2026-12-26 we wrote the same check of a commit message in three languages and ran them on one Mac:

| | Lines | Time for one run |
|---|---|---|
| Bash 3.2 and 5.3 | 113 | 18 and 24 ms |
| Python 3.9 | 83 | 42 ms |
| TypeScript with Bun | 69 | 34 ms |
| TypeScript with Node.js 24.2 | 69 | 96 ms |

- All of them passed the same 85 tests. Node.js 24.2 also printed a warning that running TypeScript is experimental, which had to be turned off.
- With the locale `C`, Bash counted bytes and rejected a Thai title that was short enough, until the script set another locale.
- Bash 5.3.15 from Homebrew crashed in 44 of 600 runs when a test changed the locale inside `$(...)`. The crash was in a macOS library.

## Limits of the evidence

- We found no study that compares how reliably AI models or people review these languages, or how many errors shell scripts have compared with others.
- AutoCodeBench tested older models. We read only the abstract of the study of Bash scripts.
- The number of lines favours Python and TypeScript, because we wrote those versions after the Bash one had shown every problem. They were trial versions. The Python script that we kept has 114 lines, about as many as the Bash one.
- That Node.js, Bun and Go are missing on Windows is our conclusion. We found no official statement.
- We ran nothing on Windows.

## Sources

Read on 2026-12-26 by a research subagent.

- What is installed: [GitHub's runner](https://github.com/actions/runner-images/blob/main/images/ubuntu/Ubuntu2604-Readme.md), [Apple's release notes from 2019](https://developer.apple.com/documentation/macos-release-notes/macos-catalina-10_15-release-notes), [Python on a Mac](https://docs.python.org/3/using/mac.html), [Python versions](https://devguide.python.org/versions/) and [Git for Windows](https://github.com/git-for-windows/build-extra/blob/main/ReleaseNotes.md)
- [mise.lock](https://github.com/jdx/mise/blob/v2026.12.17/docs/dev-tools/mise-lock.md)
- Languages: [the Bash manual](https://tiswww.case.edu/php/chet/bash/bashref.html), [TypeScript in Node.js](https://nodejs.org/docs/latest-v24.x/api/typescript.html) and [the linter in Bun](https://bun.com/docs/lint)
- [Google's Shell Style Guide](https://google.github.io/styleguide/shellguide.html)
- [Hooks in Claude Code](https://code.claude.com/docs/en/hooks)
- Research: [AutoCodeBench](https://arxiv.org/html/2508.09101) and [Bash in the Wild](https://doi.org/10.1145/3517193)

## Used by

- The rule for [scripts](../../../COMMANDS.md#scripts) in `COMMANDS.md`
