# Rollbacks on hosts, registries and GitHub

What the rollback of ten hosts puts back and what it leaves, whether the next merge brings the bad change back, who still gets a bad version of a package from npm or PyPI, how an older release becomes the latest one on GitHub, how release-please treats a revert, and what the template for a rollback plan in agent-skills holds. How often others practise a rollback, and what it cannot undo in general, is in [another file](rollback-practice-and-limits.md). How a Claude Code plugin goes back is in [a third](../agents/claude-code-plugin-dependencies-and-updates.md#what-we-observed).

## What the sources say

**The next merge after a rollback**

| Host | What the next merge to `main` does | How far back a rollback can go |
|---|---|---|
| Vercel | Does not go live. A rollback stops new versions from getting the production domains, until someone promotes a deployment | The one before on the plan Hobby. Any that is still kept on the others |
| Render | Does not deploy. A rollback turns automatic deployments off, even if it fails, until a person turns them on again | 5, 15 or 30 builds, depending on the plan |
| Cloud Run | Gets no traffic, until someone sends traffic to the latest revision again | 1,000 revisions |
| Netlify | Goes live over the rollback, unless someone locks publishing | 30 days, or 90 and more on paid plans |
| Heroku | Replaces the rollback, which its documentation calls temporary | 30 days or the 20 newest, whichever holds more |
| Cloudflare Workers and Pages | The pages on rollbacks do not say. A push deploys by default, so it probably goes live | 100 versions for Workers. 30 days and the 100 newest for Pages |
| Railway | The page does not say. Automatic deployments can be turned off by hand | From 24 hours to 360 hours, depending on the plan |
| Fly.io | Deploys again with the workflow that Fly.io describes. There is no command to roll back, but an old image can be deployed | Not promised |
| Kubernetes | The page does not say. Argo CD refuses a rollback while it syncs by itself | 10 by default |

Even where the next merge is held back, the bad commit is still on `main`. If someone turns deployments on again without a revert or a fix, it comes back. This is our conclusion.

**What stays as it is**

- No host that we looked at brings a database back.
- **Environment variables differ.** Vercel, Render, Heroku and Railway go back to old values. Fly.io keeps the present ones. On Render, the next normal deployment uses the present ones again, also a wrong one.
- Render runs the command before a deployment again, which often holds the migrations.
- Cloudflare Workers refuses a rollback if a resource that the old version needs is gone.

**Packages on npm**

- `npm dist-tag add <package>@<version> latest` changes what a plain installation gets. The bad version can still be installed.
- `npm deprecate` adds a warning and can be undone. npm recommends it over `npm unpublish`, which breaks the work of people who depend on the version.
- For a range such as `^1.2.0`, npm takes `latest` if it fits the range and is not deprecated, and otherwise the highest version that fits, with deprecated ones last. pnpm does the same. The present version of Yarn does not look at `latest`.

This is who gets a bad 1.2.1 when 1.2.0 was good, for the range `^1.2.0`. It is our conclusion from the code of the three tools:

| What was done | New installation with npm or pnpm | New installation with Yarn | A lockfile that names 1.2.1 |
|---|---|---|---|
| `latest` moved to 1.2.0 | 1.2.0 | 1.2.1 | 1.2.1 |
| 1.2.1 deprecated | 1.2.0 | 1.2.0 | 1.2.1 |
| 1.2.1 unpublished | 1.2.0 | 1.2.0 | The installation fails |

Only a new and higher version reaches people whose lockfile names the bad one, and only when they update.

**Packages on PyPI**

- A yanked version is ignored, unless someone asks for exactly that version. A yank can be undone.

**Releases on GitHub**

- `gh release edit <tag> --latest` marks an older release as the latest one. Drafts and pre-releases cannot be it.
- The notes, the title, and the marks for latest and pre-release can be changed later, also with immutable releases.

**Taking the change out of `main`**

- The button "Revert" on GitHub, and `gh pr revert`, open a new pull request that undoes the merge.
- Heroku prefers `git revert` and a new deployment for bad code. Vercel advises going back first and fixing afterwards. Google advises undoing a change over fixing forward when a build breaks.
- The site on trunk-based development says that teams which release from `main` probably fix a problem in production forward.

**A revert in release-please**

- A commit of the type `revert` appears in the notes under "Reverts" and raises only the last part of the number.
- It does not cancel the commit that it undoes. A feature that was taken out before the release is still in the notes and still raises the number. An [issue from 2019](https://github.com/googleapis/release-please/issues/296) asks for this and is open.
- The title that GitHub gives, `Revert "…"`, does not fit the format, so the tool skips the commit.

**The template in agent-skills**

The skill `shipping-and-launch` asks for a plan before each deployment. We read it at [commit `abeb209`](https://github.com/addyosmani/agent-skills/blob/abeb209c43eb9fff62ab078d48c16d8d11d6257c/skills/shipping-and-launch/SKILL.md). It has the MIT licence. The plan has four parts:

1. **What sets it off:** twice the usual errors, a limit for slow answers, and reports of a named problem.
2. **The steps:** turn off the switch of the feature, or revert the commit and push. Then check, and tell the team.
3. **The database:** the checked command that undoes the migration, and whether new data is kept.
4. **The time:** under one minute for a switch, five for a new deployment and 15 for a database.

It does not name the rollback command of a host, the next merge, environment variables, published packages, or who decides. It gives no source for its numbers.

## Limits of the evidence

- We tried none of this. It comes from documentation and code.
- For four of the hosts, no page that we read says what the next merge does.
- The table on npm comes from the newest code, which can differ from an installed version. We did not check Yarn 1 or Bun.
- npm's policy does not say clearly how the limit of 72 hours for taking a version back applies to a new version of an old package.

## Sources

Read on 2026-12-30 by a research subagent. We then compared the statements on Vercel, Render, Netlify, Heroku, npm's advice on deprecating and the code of Yarn with the text of their sources.

- Vercel: [rollback](https://vercel.com/docs/instant-rollback), [how long deployments are kept](https://vercel.com/docs/deployment-retention) and [its guide](https://vercel.com/docs/deployments/rollback-production-deployment)
- Other hosts: [Render](https://render.com/docs/rollbacks.md), [Netlify](https://docs.netlify.com/deploy/manage-deploys/manage-deploys-overview/), [Cloud Run](https://docs.cloud.google.com/run/docs/rollouts-rollbacks-traffic-migration), [its limit](https://docs.cloud.google.com/run/docs/managing/revisions), [Heroku](https://devcenter.heroku.com/articles/releases), Cloudflare [Workers](https://developers.cloudflare.com/workers/versions-and-deployments/rollbacks/), [their builds](https://developers.cloudflare.com/workers/ci-cd/builds/), [Pages](https://developers.cloudflare.com/pages/configuration/rollbacks/) and [its branches](https://developers.cloudflare.com/pages/configuration/branch-build-controls/), Railway on [deployments](https://docs.railway.com/deployments/github-autodeploys) and [plans](https://docs.railway.com/pricing/plans), Fly.io on [rollbacks](https://docs.fly.io/blueprints/rollback-guide) and [deployments](https://docs.fly.io/launch/continuous-deployment-with-github-actions), [Kubernetes](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/) and [Argo CD](https://argo-cd.readthedocs.io/en/stable/user-guide/auto_sync/)
- npm: [tags](https://github.com/npm/cli/blob/latest/docs/lib/content/commands/npm-dist-tag.md), [deprecating](https://docs.npmjs.com/deprecating-and-undeprecating-packages-or-package-versions/), [unpublishing](https://docs.npmjs.com/policies/unpublish/) and [how it chooses a version](https://github.com/npm/npm-pick-manifest/blob/main/lib/index.js)
- Other package managers: the code of [pnpm](https://github.com/pnpm/pnpm/blob/main/pnpm/crates/resolving-npm-resolver/src/pick_package_from_meta.rs) and [Yarn](https://github.com/yarnpkg/berry/blob/master/packages/plugin-npm/sources/NpmSemverResolver.ts), and PyPI on [yanking](https://docs.pypi.org/project-management/yanking/) with [its specification](https://packaging.python.org/en/latest/specifications/file-yanking/)
- GitHub: [REST API for releases](https://docs.github.com/en/rest/releases/releases), [`gh release edit`](https://cli.github.com/manual/gh_release_edit), [immutable releases](https://docs.github.com/en/code-security/concepts/supply-chain-security/immutable-releases), [reverting a pull request](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/reverting-a-pull-request) and [`gh pr revert`](https://cli.github.com/manual/gh_pr_revert)
- Reverting first: [Google on source code](https://abseil.io/resources/swe-book/html/ch23.html) and [trunk-based development](https://trunkbaseddevelopment.com/release-from-trunk/)
- release-please: the code for [the types](https://github.com/googleapis/release-please/blob/main/src/util/filter-commits.ts), [the number](https://github.com/googleapis/release-please/blob/main/src/versioning-strategies/default.ts) and [reading a commit](https://github.com/googleapis/release-please/blob/main/src/commit.ts)

## Used by

- The rules for rollbacks in [conventions/rollbacks.md](../../../conventions/rollbacks.md)
