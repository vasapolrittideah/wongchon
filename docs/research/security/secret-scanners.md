# Secret scanners

A secret scanner looks for passwords, keys and tokens that were added to the code by mistake. What to do after a leak is in [security/leaked-secrets.md](leaked-secrets.md).

## What the sources say

**Choice of tool**

- The options compared were betterleaks and gitleaks.
- gitleaks says that it is feature complete and now receives security patches only. The person who created it now leads betterleaks.

**State of betterleaks**

- The newest version is 2.0.3, from 2026-12-16. Version 2 has been stable only since 2026-12-15, after 23 release candidates.
- Only the latest release gets security updates.
- There is one published security advisory: code could run through the Git settings of a scanned repository. It affects versions before 1.10.0. Version 2 does not run Git.
- Version 2 removed `--staged`, `--log-opts`, the baseline file and the automatic loading of settings and ignore files. Many guides for version 1 and gitleaks no longer apply.
- The next version is expected to change more: `-v` becomes an error, and exit code 2 will mean an error instead of 1.

**Options that matter to us in version 2.0.3**

| Topic | What it does |
|---|---|
| Staged changes | There is no option. The documentation pipes `git diff --cached` into `betterleaks stdin --git-diff` |
| Commits | `betterleaks git . --revision=A..B` reads a range. Without `--revision` it reads `HEAD` and all branches and tags |
| Merges and commit messages | Left out unless `--include=merges,commit-messages` is given |
| Hiding the value | Off by default. `--redact` hides it in the output and in reports |
| Exit code | 1 for a finding, and also for an error or a scan that did not finish |
| Network | Local scans make no requests while validation is off. We found no usage data, update check or download of rules in the source code |

**Testing a secret on the live service**

- It is off by default. `--validate`, `-v`, `--analyze`, `-a`, or the variables `BETTERLEAKS_VALIDATE` and `BETTERLEAKS_ANALYZE` turn it on. In version 1, `-v` only meant more output.
- A settings file cannot turn it on.
- `--validate=false` alone is not enough, because analysis turns validation on again. `--analyze=false` is needed too.

**False alarms**

- A comment with `betterleaks:allow` or `gitleaks:allow` allows every finding on its line. An older commit without the comment is still reported.
- `--ignore-file` names a file with one SHA-256 hash of a value on each line. It allows that value in every file and commit. A line in a wrong format gives only a warning.
- A plain hash of a weak password can be guessed.

**Installing it with mise**

- mise checks the download against the signed checksums of betterleaks.
- There are versions for macOS, Linux and Windows.

**Scanning in GitHub Actions**

- `actions/checkout` fetches one commit by default. For `pull_request`, that is a trial merge of the branch and `main`. A scan then reads all files as they are after the merge, and misses a secret that one commit added and a later one removed.
- `fetch-depth: 0` fetches the whole history.

## What we observed

On 2026-12-26 we tried betterleaks 2.0.3 on a Mac with Apple silicon, with made-up GitHub tokens in separate clones that were never pushed.

- **Options:** the behaviour in the table and in the part on testing a secret was the same as in the sources. For the second, all network traffic went to a closed port on the same computer.
- **Hook:** our [script](../../../scripts/scan_secrets.py) stopped a commit with a staged token, `git commit -a`, `git commit <file>`, `--amend`, a `wip:` commit, a merge and a token in the message. It also worked in a worktree and with the short `PATH` of Git apps.
- **Commits without a scan:** `git cherry-pick`, `git revert`, `git rebase` and `git am` each saved a commit with a token when there was no conflict, because Git did not run the `commit-msg` hook. After a conflict, `git rebase --continue` and `git am --continue` did the same, while the hook stopped `git cherry-pick --continue` and `git revert --continue`. We used Git 2.54.0.
- **GitHub Actions:** in a local copy of the trial merge, the script found a token that one commit added and the next one removed.
- **Missed:** a UTF-16 file, `package-lock.json`, `go.sum`, a font, `jquery.conf.js`, and files in `node_modules/` and `vendor/github.com/` in both places, and a file with a zero byte in a scan of commits. The staged scan finds the last one because of `--text`.
- **Time:** scanning a commit took about 0.13 seconds, and all 35 commits in the clone about 0.12 seconds.
- **History of this repository:** no secrets found. We scanned all branches, and the commits of every earlier pull request that GitHub still keeps, with merges and commit messages.

## Limits of the evidence

- Version 2 is new, and its options still change. Read its release notes before every update, and run our tests.
- A scan without a finding does not prove that there is no secret. Open reports describe others that it misses, such as [a private key replaced between its unchanged first and last line](https://github.com/betterleaks/betterleaks/issues/721). We did not try that one.
- The two tools were not compared by running them. We do not know how often betterleaks reports a false alarm in a larger project.
- That local scans make no requests comes from reading the source code, not from watching the network.
- We did not try Windows or Linux on a computer.

## Sources

Read on 2026-12-24 and 2026-12-26 by research subagents.

- betterleaks: [releases](https://github.com/betterleaks/betterleaks/releases), [changes from version 1](https://github.com/betterleaks/betterleaks/blob/v2.0.3/docs/v2_migration.md), [scanning](https://github.com/betterleaks/betterleaks/blob/v2.0.3/docs/scanning.md), [settings](https://github.com/betterleaks/betterleaks/blob/v2.0.3/docs/config.md), [options in the code](https://github.com/betterleaks/betterleaks/blob/v2.0.3/cmd/scan_flags.go), [when validation starts](https://github.com/betterleaks/betterleaks/blob/v2.0.3/cmd/root.go), [the ignore file](https://github.com/betterleaks/betterleaks/blob/v2.0.3/fingerprint/fingerprint.go) and [the rules](https://github.com/betterleaks/betterleaks/blob/v2.0.3/config/betterleaks.toml)
- Safety of betterleaks: [policy](https://github.com/betterleaks/betterleaks/blob/v2.0.3/.github/SECURITY.md) and [the advisory](https://github.com/betterleaks/betterleaks/security/advisories/GHSA-93cv-92xc-php5)
- Coming changes: [`-v`](https://github.com/betterleaks/betterleaks/pull/733) and [exit codes](https://github.com/betterleaks/betterleaks/pull/707)
- Open reports of missed secrets: [files that Git treats as binary](https://github.com/betterleaks/betterleaks/issues/744), [a zero byte](https://github.com/betterleaks/betterleaks/issues/751) and [UTF-16](https://github.com/betterleaks/betterleaks/issues/737)
- [gitleaks](https://github.com/gitleaks/gitleaks) and [the first post about betterleaks](https://www.aikido.dev/blog/betterleaks-gitleaks-successor)
- [betterleaks in mise's list of tools](https://github.com/jdx/mise/blob/v2026.12.17/registry/betterleaks.toml) and [in aqua's](https://github.com/aquaproj/aqua-registry/blob/main/pkgs/betterleaks/betterleaks/registry.yaml)
- [actions/checkout](https://github.com/actions/checkout/blob/v7.0.1/README.md)

## Used by

- [scripts/scan_secrets.py](../../../scripts/scan_secrets.py), [lefthook.toml](../../../lefthook.toml) and [pull-request-checks.yml](../../../.github/workflows/pull-request-checks.yml)
- [conventions/secrets.md](../../../conventions/secrets.md)
