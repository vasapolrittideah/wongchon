# Secrets

A secret is a value that gives access to something, such as a password, a key or a token. Never commit one, not even for a moment: this repository is public, and a pushed commit stays readable on GitHub after a later commit removes the value.

[betterleaks](https://github.com/betterleaks/betterleaks) scans what you commit [before it is saved](../COMMANDS.md#git-hooks), and every commit of a pull request [on GitHub](../COMMANDS.md#in-github-actions). It hides the value it found and never tries it on a real service.

Do not rely on the hook after `git cherry-pick`, `git revert`, `git rebase` or `git am`. Git does not run it for most commits that they make, and `git rebase` and `git am` leave it out even after you resolve a conflict. Always scan after these four commands, before you push:

```bash
mise exec -- python scripts/scan_secrets.py history
```

This scan does not read [every file](#what-the-scan-can-miss). If it leaves out a file only because of a zero byte, such as a database, run the `betterleaks fs` command [below](#with-a-fingerprint) on that file. It reads the file as it is in the folder now. It misses UTF-16 files and the files that betterleaks skips by default as well, so look for secrets in those yourself.

## When the scan finds something

These steps are also for a secret that a [security scan](security-scans.md) finds. If it is in an old commit, follow the steps for a pushed one. The check on GitHub reads only the commits of a pull request, so for an old commit only the `history` scan above fails until you add the fingerprint.

1. **Do not repeat the value** in chat, an issue, a pull request or a commit message. Give only the file, the line and the commit, which the scan prints.
2. **Do not try the value** to see whether it still works. For the same reason, never run betterleaks with `--validate` or `--analyze`, or its commands `validate`, `analyze` and `revoke`.
3. **Decide whether it is real.** An agent asks the human, unless it made up the value itself. When unsure, treat it as real.
4. If it is not real, record a [false alarm](#false-alarms). If it is real, follow the row that fits:

| Where the secret is | What to do |
|---|---|
| Not committed, because the hook stopped it | Take it out of the file or the message, stage the file again and commit |
| Committed, but not pushed | Remove it from every commit that has it, with `git commit --amend` or `git rebase`. Do not push before `python scripts/scan_secrets.py history` passes |
| Pushed | Follow the steps [below](#after-a-push) |

Run the script [through mise](../COMMANDS.md#scripts). If the scan could not finish, it prints an error instead of a finding. Fix the error, and do not skip the scan.

### After a push

A pushed secret is no longer secret, even if the branch or the pull request is deleted.

1. **The agent tells the human at once,** and stops other work on the branch.
2. **The human revokes the secret first,** on the service it belongs to, and creates a new one if it is still needed. An agent never does this.
3. The human looks in the logs of that service for use by someone else.
4. The agent removes the value from the files in a new commit. Do not rewrite the pushed commits. That does not remove them from GitHub, and [our rules do not allow it](commits.md#pushed-commits) here.
5. The check on GitHub still fails, because it reads every commit. Once the human confirms that the value no longer works anywhere, add its [fingerprint](#with-a-fingerprint) to `.betterleaksignore`.

If the value cannot be revoked, such as personal data, the human asks GitHub Support to remove it.

## When GitHub finds something

Public repositories also [turn on](repository-settings.md#security-features) GitHub's own secret scanning and push protection.

- **Push protection stops a push:** the secret is not on GitHub yet. Follow [the steps above](#when-the-scan-finds-something), as for a secret that is committed but not pushed. An agent never bypasses the block by itself. It asks first, and the human must confirm that the value is not a real secret. If the agent made up the value itself, it still asks.
- **Secret scanning opens an alert:** treat the secret as leaked and follow the steps [after a push](#after-a-push), unless the human confirms that the value is not a real secret. Then the human closes the alert as a false positive or as used in tests. The human revokes a real one first, and only then closes the alert with the reason. If the secret is in an issue, a pull request or a comment, there is no commit to correct. Remove the value from the text, then [delete the old text from the edit history](https://docs.github.com/en/communities/moderating-comments-and-conversations/tracking-changes-in-a-comment) on GitHub's website, because everyone who can see the repository can read it there.

GitHub does not show an alert for every secret. It reports some only to the service they belong to, which decides whether to revoke them.

## False alarms

Record a false alarm only for a value that gives access to nothing. Say why in the same place, so that a reviewer can check it.

| Situation | Use |
|---|---|
| The line can hold a comment, and the value has not been pushed | A comment on the line |
| The line cannot hold a comment, or a pushed commit already has the value | A fingerprint |

### With a comment

Put `betterleaks:allow` and the reason on the same line as the value:

```python
EXAMPLE_KEY = "..."  # betterleaks:allow, made up for the documentation
```

This allows everything on that line, so do not put a real secret beside it later.

### With a fingerprint

A fingerprint is a SHA-256 hash of the value. It allows that value everywhere, also in earlier commits. Print it without showing the value, from a commit or from a file:

```bash
mise exec -- betterleaks git . --revision=<commit>~1..<commit> --include=merges,commit-messages --redact --validate=false --analyze=false --silent --output=-
mise exec -- betterleaks fs <file> --redact --validate=false --analyze=false --silent --output=-
```

Copy `fingerprint` into `.betterleaksignore` at the root of the repository, below a comment with the reason. Create the file if it does not exist:

```text
# Made-up key in an example of the documentation
<fingerprint>
```

Never add the fingerprint of a password that is still used somewhere. This file is public, and a simple password can be guessed from its fingerprint.

## What the scan can miss

A scan without a finding does not prove that there is no secret. Look for them in a [review](../REVIEW.md#what-to-judge) as well. The scan does not read:

- the title, description and comments of an issue or a pull request. In a public repository, [GitHub scans them](#when-github-finds-something), but only after they are posted
- a picture [attached to a pull request](evidence.md#what-to-show). We found nothing that says that GitHub scans pictures either. See [pull-requests/evidence-and-pictures.md](../docs/research/pull-requests/evidence-and-pictures.md). If one shows a secret, removing the link may not delete the file, so the person also asks GitHub Support to delete it
- text files saved as UTF-16
- files that betterleaks skips by default: images, fonts, `node_modules/`, some folders in `vendor/`, some lock files such as `package-lock.json` and `go.sum`, and copies of some JavaScript libraries such as `jquery.js`. The `prefilter` in [its settings](https://github.com/betterleaks/betterleaks/blob/v2.0.3/config/betterleaks.toml) has the full list
- files with a zero byte near the start, which are mostly binary files. The scan on GitHub and the `history` scan on your computer both skip them. Only the hook reads them

**Why:** the hook can stop a secret before anyone else sees it, but it can be skipped or missing, and Git does not run it for every commit. The check on GitHub stops the merge, but it runs only for a pull request and after the push, when the secret is already public. Each covers what the other cannot. GitHub's own protection adds commits made on its website or in a clone without the hook, but it knows fewer kinds of secrets, so it does not replace betterleaks. Revoking comes first because it is the only step that makes a public value useless. See [security/secret-scanners.md](../docs/research/security/secret-scanners.md) and [security/leaked-secrets.md](../docs/research/security/leaked-secrets.md).
