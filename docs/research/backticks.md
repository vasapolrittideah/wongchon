# Backticks

What backticks are for, which words get them in style guides, and how titles, commit subjects and shells treat them.

## What the sources say

**What they are for**

- GitHub's documentation uses backticks to mark code or a command inside a sentence.
- In GitHub's Markdown specification, text between backticks is shown as it is typed. Emphasis, links and escapes do not work inside it.

**Which words get them**

| Text | Code font | Plain text |
|---|---|---|
| Commands and options | Google, Microsoft, GitHub for short commands | |
| File and folder names | Google, GitHub. GitLab for file names. Microsoft only when used in code | |
| Functions and classes | Google, Microsoft | |
| Settings and values | Google for attributes, Microsoft for properties and values, GitLab for configuration parameters | |
| Branch names | GitHub | |
| Product names | | Google, Microsoft |
| URLs | Google and Microsoft, when part of code | Google and Microsoft, when meant to be visited |
| Names of buttons and menus | | GitHub and Google use bold |

- Google separates a tool from its command: GCC is the tool, and `gcc` is the command.
- For headings, Google advises against code font, or adds a noun after it. GitLab keeps the backticks.

**Where titles show them**

- GitHub announced in April 2021 that it shows text between backticks as code in the titles of issues and pull requests, and wherever those titles are mentioned.

**Length**

- commitlint and gitlint count backticks. The settings for their length rules take a number and have no way to leave characters out.

**In a shell**

- POSIX and the Bash manual say that backticks inside double quotes run the text between them as a command. Inside single quotes they do nothing, but a text in single quotes cannot hold a single quote.
- `gh` 2.108.0 can read the body of an issue or pull request from a file, but not the title. `git commit -F` reads the whole message from a file.

**What projects do**

- Asterinas and WordPress ask for backticks around code in commit messages. Eclipse OpenBSW allows only plain text in the subject.
- We found no rule in the usual contributing files of Vite, TypeScript, Angular or Rust.

## What we observed

On 2026-12-26 we looked at public repositories, signed out:

- GitHub hid the backticks and showed code on the pages and lists of issues, pull requests and commits. One commit subject of 163 characters without its backticks was there in full, on the commit page and in the list.
- The browser tab showed the backticks. On commit pages it also cut long subjects, and counted backticks when it did.
- `git log` and `gh issue view` printed the backticks. An archive of the LLVM mailing list showed them in the subjects of emails about pull requests.
- In Bash, a text in double quotes ran the command between the backticks and lost it from the title. The same text in single quotes stayed as it was.

We also counted the subjects with a backtick in the latest 100 commits of each project:

| Project | Subjects with a backtick |
|---|---|
| vitejs/vite | 29 |
| rust-lang/cargo | 25 |
| astral-sh/uv | 16 |
| rust-lang/rust | 12 |
| microsoft/TypeScript | 9 |
| facebook/react | 7 |
| angular/angular | 3 |
| cli/cli | 3 |
| vuejs/core | 0 |

## Limits of the evidence

- We found no statement from GitHub about backticks in commit subjects. That they are hidden there is only what we saw.
- We read the HTML of the pages, so we did not see whether the browser cuts a long subject on the screen. We did not test the mobile app.
- We found no guide that says whether to put backticks around the name of a status or a version number. Those two parts of our rule are our own choice.
- Leaving backticks out of the 72 characters is our own choice. We found no project or tool that does it.
- The counts are one snapshot of projects picked by hand. They do not show how many subjects named code without backticks.

## Sources

Read on 2026-12-26 by a research subagent.

- GitHub: [basic formatting](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax), [Markdown specification](https://github.github.com/gfm/#code-spans), [backticks in titles](https://github.blog/changelog/2021-04-13-back-tick-code-blocks-are-now-supported-in-titles/) and [style guide](https://github.com/github/docs/blob/main/content/contributing/style-guide-and-content-model/style-guide.md)
- Google: [code in text](https://developers.google.com/style/code-in-text) and [headings](https://developers.google.com/style/headings)
- Microsoft: [formatting text for developers](https://learn.microsoft.com/en-us/style-guide/developer-content/formatting-developer-text-elements)
- GitLab: [text and formatting](https://docs.gitlab.com/development/documentation/styleguide/text_and_formatting/) and [Markdown](https://docs.gitlab.com/development/documentation/styleguide/markdown/)
- Length: [commitlint's rule](https://github.com/conventional-changelog/commitlint/blob/master/@commitlint/rules/src/header-max-length.ts), [the function it uses](https://github.com/conventional-changelog/commitlint/blob/master/@commitlint/ensure/src/max-length.ts) and [gitlint's rules](https://github.com/jorisroovers/gitlint/blob/main/gitlint-core/gitlint/rules.py)
- Shell: [POSIX](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html), and the Bash manual on [double quotes](https://www.gnu.org/software/bash/manual/html_node/Double-Quotes.html) and [single quotes](https://www.gnu.org/software/bash/manual/html_node/Single-Quotes.html)
- Git: [git commit](https://git-scm.com/docs/git-commit)
- Projects with a rule: [Asterinas](https://github.com/asterinas/asterinas/blob/main/book/src/to-contribute/coding-guidelines/for-maintainability/README.md), [WordPress](https://make.wordpress.org/core/handbook/best-practices/commit-messages/) and [Eclipse OpenBSW](https://github.com/eclipse-openbsw/openbsw/blob/main/doc/dev/guidelines/commit_message.rst)
- Emails: [an archive of the LLVM mailing list](https://lists.llvm.org/pipermail/llvm-commits/Week-of-Mon-20261214/2133294.html)

## Used by

- The [rule for backticks](../../conventions/commits.md#backticks) in `conventions/commits.md`
- The note for Step 1.6 on checking commit messages in [ROADMAP.md](../../ROADMAP.md#notes-for-later-steps)
