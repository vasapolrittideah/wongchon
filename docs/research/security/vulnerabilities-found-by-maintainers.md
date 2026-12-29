# Vulnerabilities found by maintainers

What GitHub offers a maintainer who finds a vulnerability in their own project, how established projects treat one that is not released yet or is not serious, and what is said about agents that find one. Reports from outsiders are in [security/private-vulnerability-reporting.md](private-vulnerability-reporting.md).

## What the sources say

**Draft advisories**

- GitHub tells people with admin or security permissions for a public repository to create a draft security advisory directly, instead of sending a report.
- Only an admin or a security manager can create one. Before it is published, only they and the people added to it can read it. The API description names no access for other people with write access to the repository.
- The API call `POST /repos/{owner}/{repo}/security-advisories` needs `summary`, `description` and `vulnerabilities`, where each entry names the `ecosystem` of a package. `other` is one of the allowed values. It also asks for either `severity` or `cvss_vector_string`. A classic token needs the scope `repo` or `repository_advisories:write`.
- An advisory has one of the states `triage`, `draft`, `published`, `closed` or `withdrawn`. The API has no call that deletes one. GitHub Support can delete one that was published.
- GitHub's pages describe advisories for public repositories. The API description also mentions a published advisory in a private repository, and says that a CVE number cannot be requested there. No page that we read says whether drafts work there.

**What others can read**

- A private repository can be read only by its owner and the people it is shared with.
- When a repository becomes public, its code and the history and logs of its Actions become visible to everyone. The page does not mention issues or pull requests.
- In a repository of a personal account, only that account can delete an issue.
- Commits can stay readable by their ID, and through the pull requests that refer to them, after they are removed from a branch.

**Code that is not released, or problems that are not serious**

| Project | What it does |
|---|---|
| Django | Fixes a problem in public if it affects only the main development branch and no stable release |
| Python | Asks for an ordinary bug report if only alphas, betas or release candidates have the problem |
| Go | Follows its private process for a release candidate too. Fixes problems with very limited impact in public |
| curl | Handles low and medium severity in public |

None of them says what to do about a pull request that is not merged.

**Who found it**

- The OpenSSF's guide for maintainers says that the same process should basically be followed when the reporter is a maintainer, including telling the public afterwards.
- The Linux kernel says that a bug found with the help of AI must be treated as public, because several people tend to find the same one on the same day. The way to reproduce it must still stay private.
- Claude Code's documentation warns that the review, job summary or report of its Claude Security job can show a live vulnerability to everyone in a public repository.
- We found no official rule for an agent that finds a vulnerability in its own project while it does other work.

**Merging the fix**

- Python tells its admins not to use the merge button of an advisory, because it skips CI and branch protection. They use a public pull request instead. In [our test](private-vulnerability-reporting.md#what-we-observed), the ruleset did block that button.

## What we observed

On 2026-12-27 the call that lists advisories worked in this repository with the ordinary login of `gh`, and returned none.

On 2026-12-29 we created two made-up draft advisories in [wongchon-ruleset-test](https://github.com/vasapolrittideah/wongchon-ruleset-test) with the call that creates one, and it accepted the fields in [our rules](../../../conventions/vulnerability-reports.md#recording-it-in-a-draft-advisory).

## Limits of the evidence

- We found no way to delete a draft advisory.
- We found no statement on whether GitHub notifies anyone about a new draft, or whether a draft leaves something that the public can see.
- That issues and pull requests become readable when a repository becomes public is our conclusion, not something the page says.
- Django, Python and Go publish releases. In a project that people install straight from `main`, code on `main` is already in use, so their rules for unreleased code do not carry over.

## Sources

Read on 2026-12-27. A research subagent found the pages. The agent that wrote this file checked the claims against the pages themselves, the source of the projects' documents and GitHub's API description.

- GitHub on advisories: [permissions](https://docs.github.com/en/code-security/reference/permissions/repository-security-advisory), [reporting privately](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/report-privately), [about advisories](https://docs.github.com/en/code-security/concepts/vulnerability-reporting-and-management/repository-security-advisories), [deleting](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/fix-reported-vulnerabilities/delete-repository-advisories) and [the API description](https://github.com/github/rest-api-description/blob/main/descriptions/api.github.com/api.github.com.json)
- GitHub on what others can read: [about repositories](https://docs.github.com/en/repositories/creating-and-managing-repositories/about-repositories), [changing visibility](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/setting-repository-visibility), [deleting an issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/administering-issues/deleting-an-issue) and [removing sensitive data](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)
- Projects: [Django](https://github.com/django/django/blob/main/docs/internals/security.txt), Python's [policy](https://devguide.python.org/security/policy/) and [response team](https://devguide.python.org/security/psrt/), [Go](https://go.dev/doc/security/policy), [curl](https://github.com/curl/curl/blob/master/docs/VULN-DISCLOSURE-POLICY.md) and the [Linux kernel](https://github.com/torvalds/linux/blob/master/Documentation/process/security-bugs.rst)
- [OpenSSF: guide for maintainers](https://github.com/ossf/oss-vulnerability-guide/blob/main/maintainer-guide.md)
- [Claude Code: Claude Security](https://code.claude.com/docs/en/claude-security)

## Used by

- [conventions/vulnerability-reports.md](../../../conventions/vulnerability-reports.md#when-we-find-one-ourselves)
