# Adjustable and fixed rules

How tools and process frameworks that make decisions for their users choose what a project may adjust, what happened when they allowed more or less, and what studies say about how many settings people change. It covers formatters, linters, process frameworks, shared configurations and process tools for coding agents. The settings of a Claude Code plugin are in [agents/claude-code-plugin-settings.md](../agents/claude-code-plugin-settings.md).

In short, none of the tools that we looked at fixes everything or leaves everything open. Most of them fix a core and leave a few named gaps.

## What the sources say

**Formatters and linters**

| Tool | What a project can adjust | What it says about more options |
|---|---|---|
| gofmt | Not the indentation. Its flags for tabs were proposed for removal because the result "is no longer gofmt'd code" | Anyone who really cares can write their own formatter |
| Black | A few things, such as the line length, which is 88 by default | Options are deliberately limited and rarely added. Requests for tabs are not considered, although its documentation recognises that tabs matter for accessibility |
| Prettier | A fixed set of options | More options move the debate from style to options. It is sorry for four of them, which are now hard to remove. It has frozen the set and does not accept requests |
| StandardJS | Ignored files and some facts about the environment. A rule can be switched off in the code, in rare cases | It does not change a rule on request, because the point is to end debates about style |
| neostandard | A few rules, such as semicolons | A rule becomes configurable only in exceptional cases: when leaving it out would make the set incomplete, and people are split between a few clear alternatives |
| Ruff | Follows Black, but also lets a project choose quotes, indentation and line endings | It does not support extensive configuration |

- Black added an option for quotes in 2018, after what its author called the most controversial issue in its history. The aim was to let existing projects adopt it with less friction. The documentation advises against it for new projects.
- Prettier's freeze is not complete: version 3.5 added two options in 2025, one of them experimental.

**Process frameworks**

- The Scrum Guide calls the framework immutable. Using only parts is possible, but the result is not Scrum. It is also incomplete on purpose, and leaves room for other techniques.
- Conventional Commits fixes the structure of the message and the meaning of `feat`, `fix` and breaking changes. Teams may add types of their own.
- Rails chooses a full set of parts for its users. Replacing one is possible but never required.

**Configuration that many repositories share**

- In Renovate and ESLint, a project takes over a shared configuration and writes its differences beside it. The project's own settings win.
- Neither asks for the reason for a difference, as far as we saw.

**Process tools for coding agents**

- **BMAD-METHOD** keeps the changes of a project in a folder of its own, so that an update never overwrites them. Its advice to authors calls every setting a promise to stay compatible, because teams write values that later versions must accept. It names three questions: does it differ between users, is it an input and not what the skill is, and would people have to fork the skill without it? It also advises against switches that turn something on or off.
- **BMAD-METHOD had settings that were ignored in silence.** Sixteen skills did not read the file with the changes. A file that could not be read was dropped, while the script still reported success. Both issues are closed.
- **spec-kit** lets a project replace a template. One user reported that this hid what a team's preset had added, without a message. Its plan template has a table for justified violations: what, why, and why the simpler way was rejected.
- **superpowers** has no settings. The instructions of the person, such as `CLAUDE.md`, take precedence over its skills, and its owner declined a settings file for that reason. An open issue collects 14 requests for more. It says that instructions cannot reach a value that a script works out.
- **agent-skills** has no general file for settings. In an open issue from a user, the example is a limit of 400 lines for a pull request, and the reason is that forks drift away from the original. The owner has it on the roadmap, and prefers the rules files that each tool already has over a new format.

**Leaving the standard way**

- At Spotify, an engineer may leave the "Golden Path", but then does not get the same support.

**How many settings people change**

- In a commercial storage system, Apache and MySQL, only 6.1% to 16.7% of the parameters were set by most users. Up to 54.1% were rarely set by anyone.
- Between 17.3% and 48.5% of the reported configuration issues were about finding or setting the right parameter.
- Defaults have a cost too: 17.5% to 53.3% of the configuration errors came from keeping a default that did not fit the environment.
- Of 9,548 JavaScript projects with ESLint, 67.2% used a preset. Of these, 70% also set at least one rule of their own, with 10 rules on average. Projects without a preset set 58.
- In a survey of people who use a linter, 47.0% named agreeing on rules as a team as a challenge, and 38.3% creating and maintaining the configuration (298 answers).

## Limits of the evidence

- The reasons that a maintainer gives are not a measurement. We found no comparison of a strict and an adjustable version of the same tool.
- We found no study of rule sets for coding agents or of solo developers.
- The study of parameters covers server software. Its authors draw no conclusion about other kinds. It is from 2015.
- The survey and the ESLint projects are about rules for code, not for a process.
- The reports about the tools for agents are the reporters' own. We repeated none of them.
- The page on Spotify is from 2020 and describes a large company with a team that gives the support.

## Sources

Found on 2026-12-28 by two research subagents. We then checked the claims above against the text of the pages on the same day.

- Formatters and linters: [gofmt issue 7101](https://github.com/golang/go/issues/7101), Black's [style](https://black.readthedocs.io/en/stable/the_black_code_style/current_style.html), [questions](https://black.readthedocs.io/en/stable/faq.html) and [issue 118](https://github.com/psf/black/issues/118), Prettier's [option philosophy](https://prettier.io/docs/option-philosophy) and [version 3.5](https://prettier.io/blog/2025/02/09/3.5.0.html), [StandardJS](https://standardjs.com/), [neostandard](https://github.com/neostandard/neostandard) and [Ruff](https://docs.astral.sh/ruff/formatter/)
- Process frameworks: [the Scrum Guide](https://scrumguides.org/scrum-guide.html), [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) and [the Rails doctrine](https://rubyonrails.org/doctrine)
- Shared configurations: [Renovate](https://github.com/renovatebot/renovate/blob/main/docs/usage/config-overview.md) and [ESLint](https://github.com/eslint/eslint/blob/main/docs/src/extend/shareable-configs.md)
- BMAD-METHOD: [making a skill customizable](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/toolsmith/make-a-skill-customizable.md), [configuration](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/reference/configuration.md), issues [2821](https://github.com/bmad-code-org/BMAD-METHOD/issues/2821) and [3019](https://github.com/bmad-code-org/BMAD-METHOD/issues/3019)
- spec-kit: [plan template](https://github.com/github/spec-kit/blob/main/templates/plan-template.md) and [issue 5337](https://github.com/github/spec-kit/issues/5337)
- superpowers: [the skill on using it](https://github.com/obra/superpowers/blob/main/skills/using-superpowers/SKILL.md), issues [2280](https://github.com/obra/superpowers/issues/2280) and [2398](https://github.com/obra/superpowers/issues/2398)
- agent-skills: [issue 18](https://github.com/addyosmani/agent-skills/issues/18)
- Spotify: [golden paths](https://engineering.atspotify.com/2020/8/how-we-use-golden-paths-to-solve-fragmentation-in-our-software-ecosystem)
- Studies: [too many configuration parameters](https://cseweb.ucsd.edu/~tixu/papers/fse15.pdf) (2015) and [the use of ESLint](https://pure.tudelft.nl/ws/files/46810031/tse_js.pdf)

## Used by

- [ADR-0002](../../decisions/0002-fix-the-rules-and-free-the-way-of-working.md)
- The note for step 5.4 in [ROADMAP.md](../../../ROADMAP.md)
