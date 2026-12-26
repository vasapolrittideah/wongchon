#!/usr/bin/env bash
# Tests for check-subject.sh. Run them with `mise run test`.

cd "$(dirname "$0")" || exit 2
folder=$(mktemp -d) || exit 2
trap 'rm -r "$folder"' EXIT
count=0
failed=0

# A person's own comment character must not change the result
export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.commentChar GIT_CONFIG_VALUE_0='#'

# expect <commit or title> <text the output must contain, or "ok"> <message>
expect() {
  local output status argument=$3
  if [ "$1" = commit ]; then
    printf '%s\n' "$3" > "$folder/message"
    argument=$folder/message
  fi
  output=$(bash check-subject.sh "$1" "$argument" 2>&1)
  status=$?
  count=$((count + 1))
  if [ "$2" = ok ]; then
    [ $status -eq 0 ] && [ -z "$output" ] && return
  else
    [ $status -eq 1 ] && [[ $output == *"$2"* ]] && return
  fi
  failed=$((failed + 1))
  printf 'FAILED: %s, expected "%s", got exit code %s\n  %s\n%s\n' "$1" "$2" "$status" "$3" "$output"
}

# The same for a commit message and a title
expect_both() {
  expect commit "$1" "$2"
  expect title "$1" "$2"
}

long=$(printf 'a%.0s' {1..66})

expect_both ok 'docs(conventions): add branch name rules'
expect_both ok 'chore: update the tools'
expect_both ok 'feat!: remove the old login page'
expect_both ok 'refactor(agents)!: split the instructions'
expect_both ok 'docs: add README notes: part two'
expect_both ok 'docs: `AGENTS.md` links to every rule'
expect_both ok 'docs: เพิ่มคำอธิบายวงจรการทำงานของเอเจนต์ในไฟล์แนะนำโครงการนี้'

# Length: 72 characters pass and 73 do not. Backticks do not count
expect_both ok "docs: $long"
expect_both ok "docs: \`$long\`"
expect_both 'This has 73' "docs: a$long"
expect_both 'This has 73' "docs: \`a$long\`"

expect_both 'type(scope): description' 'update the readme'
expect_both 'type(scope): description' ''
expect_both 'type(scope): description' 'docs (agents): add a rule'
expect_both 'type(scope): description' 'Revert "docs: add a rule"'
expect_both 'is not a type' 'ci: add a workflow'
expect_both 'is not a type' 'Docs: add a rule'
expect_both 'is not a scope' 'chore(tools): update a tool'
expect_both 'is not a scope' 'docs(agents,roadmap): add a rule'
expect_both 'is not a scope' 'docs(agents roadmap): add a rule'
expect_both 'is not a scope' 'docs(): add a rule'
expect_both 'after the colon' 'docs:add a rule'
expect_both 'after the colon' 'docs:  add a rule'
expect_both 'after the colon' 'docs: '
expect_both 'lowercase' 'docs: Add a rule'
expect_both 'lowercase' 'docs: Édit a rule'
expect_both 'full stop' 'docs: add a rule.'
expect_both 'issue number' 'docs: add a rule (#19)'
expect_both 'issue number' 'docs: add `a` rule for #19 and `b`'
expect_both ok 'fix: use `#1a1a1a` for the text'

# Every problem is reported at once
expect_both 'full stop' 'ci: Add a rule.'
expect_both 'lowercase' 'ci: Add a rule.'
expect_both 'is not a type' 'ci: Add a rule.'

# Allowed only in a commit
for subject in 'wip: add the password reset page' "Merge branch 'main' into chore/19-x" \
  "Merge remote-tracking branch 'origin/main' into chore/19-x" 'fixup! docs: add a rule'; do
  expect commit ok "$subject"
done
expect title 'only for a commit' 'wip: add the password reset page'
expect title 'type(scope): description' "Merge branch 'main' into chore/19-x"
expect title 'type(scope): description' 'fixup! docs: add a rule'
expect commit 'without a scope' 'wip(agents): add a rule'
expect commit 'lowercase' 'wip: Add a rule'
expect commit 'type(scope): description' 'Merge the two lists of rules'

# The rest of a commit message
expect commit ok $'docs: add a rule\n\nThe reason. With a full stop.\n\nCo-Authored-By: Claude <noreply@anthropic.com>'
expect commit ok $'\n# A comment from Git\ndocs: add a rule\n# Another comment'
expect commit 'empty line' $'docs: add a rule\nThe reason.'
diff=$'# ------------------------ >8 ------------------------\n# Do not modify this line\ndiff --git a/x b/x'
expect commit ok $'docs: add a rule\n# A comment from Git\n'"$diff"
expect commit 'empty line' $'docs: add a rule\nThe reason.\n'"$diff"
GIT_CONFIG_VALUE_0=';' expect commit ok $'docs: add a rule\n; A comment from Git\n'"${diff//#/;}"

# Shell code in a title is only text
expect title 'type(scope): description' '$(touch injected) `touch injected`'
if [ -e injected ]; then
  echo 'FAILED: a title was run as a command'
  failed=$((failed + 1))
fi

# The locale of the person or the runner must not change the result. `env` sets
# it, because on macOS Bash can crash when it changes the locale inside `$(...)`
for locale in C en_US.UTF-8; do
  output=$(env LC_ALL="$locale" bash check-subject.sh title 'docs: เพิ่มคำอธิบายวงจรการทำงานของเอเจนต์ในไฟล์แนะนำโครงการนี้' 2>&1) || {
    echo "FAILED: a Thai title with LC_ALL=$locale: $output"
    failed=$((failed + 1))
  }
  count=$((count + 1))
done

echo "$((count - failed)) of $count tests passed"
[ "$failed" -eq 0 ]
