# Licences

What others may do with a public GitHub repository that has no licence, how six licences compare for a project made mostly of text that is copied into other repositories, what happens to material taken from a project with the MIT licence, how GitHub recognises a licence, and how hard it is to change one later.

## What the sources say

**Without a licence**

- GitHub says that nobody has to choose a licence. Without one, ordinary copyright applies: the owner keeps all rights, and nobody else may copy, distribute or build on the work.
- Under GitHub's terms of service, other people on GitHub may still view and fork a public repository.
- GitHub strongly encourages an open source licence for an open source project.
- The Open Source Guide says that a contribution to a project without a licence belongs only to its author, so not even the project may use it.

**What each licence asks of someone who reuses the work**

| | MIT | MIT-0 | Apache-2.0 | CC BY 4.0 | CC0 1.0 | GPL-3.0 |
|---|---|---|---|---|---|---|
| Keep the notice | Yes, in every copy or "substantial" part | No | Yes, with a copy of the licence and of the parts of `NOTICE` that apply | Yes, but a link to a page that has it can be enough | No | Yes, with a copy of the licence |
| Say what was changed | No | No | Yes | Yes | No | Yes, with the date |
| When it applies | To every copy | Never | When the work is passed on | When the work is shared with the public | Never | When the work is passed on. A work based on it must then have the GPL as a whole |
| Patents | Not mentioned | Not mentioned | Granted | Not granted | Not granted | Granted |
| Approved by the Open Source Initiative (OSI) | Yes | Yes | Yes | No | No | Yes |

- MIT-0 is the text of MIT without the condition to keep the notice.
- The Free Software Foundation calls MIT-0 a free licence, but warns against licences of this kind. Once someone has removed the notice from a copy, the people who get that copy cannot safely rely on the licence, and might even face liability. It recommends that developers choose a licence that keeps the notice, and that people leave the notice in place when they use such work.
- Creative Commons recommends against its licences for software, because they have no terms for source code and none that grant patents. It accepts CC0 for software. OSI does not recommend CC0 for software, mainly because one clause says that it gives no patent rights.
- choosealicense.com, which GitHub curates, says that a software licence also works for other material, and is often the best choice when that material is edited and versioned like source code. A project may use several licences if it says which part each one covers.

**Files that are copied into someone else's project**

- The Free Software Foundation recommends simple permissive terms for the templates of a website system, because they are combined with the data of the people who use them. It says that copyleft, as in the GPL, is not worth it there.
- Some projects give copied files lighter terms than the rest. Autoconf has an exception to the GPL for its output, Pylons has a second licence for its templates that does not ask to keep the notice, and create-vite has MIT for the tool and CC0 for its templates and the files made from them.
- [awslabs/aidlc-workflows](https://github.com/awslabs/aidlc-workflows), a development process for AI agents whose files are copied into a project, has MIT-0 for everything. We found no reason given. github/gitignore, a collection of templates, has CC0.
- actions/starter-workflows, a collection of workflows to copy, has MIT with a sentence on trademarks added, and its licence file has no exception for the copies.

**Material from a project with the MIT licence**

- MIT allows others to change the work and pass it on under other terms, as long as its copyright notice and the text of the licence go with every copy or substantial part. It does not say where to put them.
- The Apache Software Foundation accepts material with the MIT licence in its own projects, and the Free Software Foundation calls MIT compatible with the GPL.
- Creative Commons says that a work under CC0 can hold material from others. The author then has to follow the licence of that material.
- Where the notice goes is a convention. anthropics/skills has a `THIRD_PARTY_NOTICES.md` at the root. The REUSE specification puts the text of each licence in a `LICENSES/` folder and marks each file.

**How GitHub recognises a licence**

- GitHub compares the licence file with the licences that it knows, using a tool called licensee. The text must be the same, or at least 98% similar. GitHub advises keeping the file simple and explaining anything else in another place, such as the README.
- GitHub recognises all six. Its API returned `MIT-0` for awslabs/aidlc-workflows and `CC0-1.0` for github/gitignore. It returned no known licence for BMAD-METHOD, which adds text of its own to the MIT licence.
- licensee ignores a file named `THIRD_PARTY_NOTICES.md`, but takes `THIRD_PARTY_LICENSES.md` for a licence file.

**What similar projects use**

| Project | Licence |
|---|---|
| agent-skills, spec-kit, superpowers, mattpocock/skills | MIT |
| BMAD-METHOD | MIT, with text of its own added |
| anthropics/claude-plugins-official | Apache-2.0 |
| anthropics/skills | None for the whole repository. Almost every skill has its own |

- The `plugin.json` of a Claude Code plugin has an optional field `license`, which takes the short name of a licence from the SPDX list, such as `MIT`.

**Changing the licence later**

- A person who holds all of the copyright can add or change to any licence.
- Once others have contributed, their agreement may be needed. No number of lines is too small to count for certain. A project with a permissive licence can still move to other terms for new versions, if it keeps the old notices.
- Apache-2.0, CC BY 4.0, CC0 and GPL-3.0 say that they cannot be taken back for copies that people already have. MIT and MIT-0 do not mention it.
- Under GitHub's terms, a contribution to a repository with a licence gets the same licence, unless there is a separate agreement.

## Limits of the evidence

- This is not legal advice.
- No source says how much text is a "substantial" part, or whether a short rule in Markdown is protected by copyright at all.
- No source is about the files of a plugin for AI agents that are copied into a private repository. By its wording, MIT asks for the notice in every copy, also a private one. That is our own reading.
- We found no authority on material with the MIT licence inside a project with MIT-0 or CC BY 4.0. That it works as with CC0 is our own conclusion.
- Adding conditions later looks easier than removing them, because a contributor would have to agree to give up the notice. This is our own conclusion too.
- The search for projects with lighter terms for copied files was short, so there may be more.

## Sources

Read on 2026-12-27 and 2026-12-28 by research subagents. We then checked the texts of MIT and MIT-0, the conditions of Apache-2.0, what Creative Commons, OSI, choosealicense.com, the Open Source Guide and GitHub's terms say, the file names in licensee, and what GitHub's API returns for the projects. The website of GNU did not answer, so its pages were read as copies in the Internet Archive.

- GitHub: [licensing a repository](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository) and [terms of service](https://docs.github.com/en/site-policy/github-terms/github-terms-of-service)
- Texts of the licences: [MIT](https://choosealicense.com/licenses/mit/), [MIT-0](https://choosealicense.com/licenses/mit-0/), [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0.txt), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.en), [CC0](https://creativecommons.org/publicdomain/zero/1.0/legalcode.en) and [GPL-3.0](https://choosealicense.com/licenses/gpl-3.0/)
- SPDX: [list of licences](https://raw.githubusercontent.com/spdx/license-list-data/main/json/licenses.json), which says which ones OSI has approved
- Creative Commons: [questions and answers](https://creativecommons.org/faq/), and [those about CC0](https://wiki.creativecommons.org/wiki/CC0_FAQ)
- OSI: [questions and answers](https://opensource.org/faq)
- choosealicense.com: [material other than software](https://choosealicense.com/non-software/)
- Open Source Guide: [the legal side of open source](https://opensource.guide/legal/)
- Free Software Foundation, as archived on 2026-12-24: [questions about the GPL](https://web.archive.org/web/20261224061503/https://www.gnu.org/licenses/gpl-faq.html) and [list of licences](https://web.archive.org/web/20261224061503/https://www.gnu.org/licenses/license-list.html)
- Apache Software Foundation: [licences of others](https://www.apache.org/legal/resolved.html)
- REUSE: [specification 3.3](https://reuse.software/spec-3.3/)
- licensee: [names of licence files](https://github.com/licensee/licensee/blob/main/lib/licensee/project_files/license_file.rb) and [the limit of 98%](https://github.com/licensee/licensee/blob/main/lib/licensee.rb)
- Claude Code: [plugin manifest](https://code.claude.com/docs/en/plugins/manifest-reference.md)
- Licence files: [agent-skills](https://github.com/addyosmani/agent-skills/blob/main/LICENSE), [spec-kit](https://github.com/github/spec-kit/blob/main/LICENSE), [superpowers](https://github.com/obra/superpowers/blob/main/LICENSE), [mattpocock/skills](https://github.com/mattpocock/skills/blob/main/LICENSE), [BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/LICENSE), [claude-plugins-official](https://github.com/anthropics/claude-plugins-official/blob/main/LICENSE), [aidlc-workflows](https://github.com/awslabs/aidlc-workflows/blob/main/LICENSE), [github/gitignore](https://github.com/github/gitignore/blob/main/LICENSE), [create-vite](https://github.com/vitejs/vite/blob/main/packages/create-vite/LICENSE), [starter-workflows](https://github.com/actions/starter-workflows/blob/main/LICENSE), [Pylons](https://github.com/Pylons/pylons/blob/master/LICENSE) and [the exception of Autoconf](https://github.com/autotools-mirror/autoconf/blob/master/COPYING.EXCEPTION)
- anthropics/skills: [README](https://github.com/anthropics/skills/blob/main/README.md) and [notices of others](https://github.com/anthropics/skills/blob/main/THIRD_PARTY_NOTICES.md)

## Used by

- [ADR-0003](../../decisions/0003-adapt-parts-of-agent-skills.md)
- [ADR-0004](../../decisions/0004-use-mit-0-as-the-licence.md)
