#!/usr/bin/env bash
# Checks a commit message or a pull request title against conventions/commits.md.
#
#   scripts/check-subject.sh commit <file with the message>
#   scripts/check-subject.sh title <title>
#
# Keep it working in Bash 3.2, which comes with macOS.

types="feat fix docs refactor test revert chore"
scopes="conventions agents roadmap"
max_length=72

# Without UTF-8, Bash counts bytes, so a Thai subject would look too long
for locale in C.UTF-8 en_US.UTF-8; do
  export LC_ALL=$locale
  letter="ก"
  [ ${#letter} -eq 1 ] && break
done 2>/dev/null
if [ ${#letter} -ne 1 ]; then
  echo "This computer has neither the C.UTF-8 nor the en_US.UTF-8 locale, so the length cannot be counted." >&2
  exit 2
fi

usage() {
  echo "Usage: $0 commit <file> | title <title>" >&2
  exit 2
}

[ $# -eq 2 ] || usage
kind=$1
next_line=""
case $kind in
  commit)
    [ -f "$2" ] || usage
    # Git removes its comments, and the diff that `git commit -v` adds, after this check
    message=$(sed '/^.* -\{5,\} >8 -\{5,\}$/,$d' "$2" | git stripspace --strip-comments)
    subject=${message%%$'\n'*}
    if [ "$subject" != "$message" ]; then
      next_line=${message#*$'\n'}
      next_line=${next_line%%$'\n'*}
    fi
    # Git writes these itself, and only the pull request title reaches `main`
    git_subject="^(Merge (branch|branches|remote-tracking branch|remote-tracking branches|commit|commits|tag|tags) '|(fixup|squash|amend)! )"
    [[ $subject =~ $git_subject ]] && exit 0
    ;;
  title) subject=$2 ;;
  *) usage ;;
esac

problems=""
problem() {
  problems+="- $1"$'\n'
}

# Whether the first argument is one of the words in the second
is_one_of() {
  [[ $1 == *" "* ]] && return 1
  case " $2 " in
    *" $1 "*) return 0 ;;
    *) return 1 ;;
  esac
}

shape='^([[:alpha:]]+)(\(([^()]*)\))?!?:(.*)$'
if [[ $subject =~ $shape ]]; then
  type=${BASH_REMATCH[1]}
  scope_part=${BASH_REMATCH[2]}
  scope=${BASH_REMATCH[3]}
  description=${BASH_REMATCH[4]}

  if [ "$type" = wip ]; then
    if [ "$kind" = title ]; then
      problem "\`wip\` is only for a commit on a work branch. Use one of these types: ${types// /, }."
    elif [[ $subject != wip:* ]]; then
      problem "Write \`wip:\` without a scope or \`!\`."
    fi
  else
    is_one_of "$type" "$types" || problem "\`$type\` is not a type. Use one of these: ${types// /, }."
    if [ -n "$scope_part" ] && ! is_one_of "$scope" "$scopes"; then
      problem "\`$scope\` is not a scope. Use one of these, or leave the scope out: ${scopes// /, }."
    fi
  fi

  if [[ ! $description =~ ^\ [^[:space:]] ]]; then
    problem "Write one space and then a description after the colon."
  elif [[ $description =~ ^\ [[:upper:]] ]]; then
    problem "Start the description with a lowercase letter."
  fi
else
  problem "Write it as \`type(scope): description\`, such as \`docs(conventions): add branch name rules\`. The scope can be left out."
fi

[[ $subject =~ \.[[:space:]]*$ ]] && problem "Remove the full stop at the end."
without_code=$(printf '%s' "$subject" | sed 's/`[^`]*`//g')
[[ $without_code =~ \#[0-9] ]] && problem "Remove the issue number. Put \`Closes #42\` in the pull request description instead."
[[ $next_line =~ [^[:space:]] ]] && problem "Leave an empty line between the subject and the body."

counted=${subject//\`/}
if [ ${#counted} -gt $max_length ]; then
  problem "Use at most $max_length characters, not counting backticks. This has ${#counted}."
fi

[ -z "$problems" ] && exit 0

if [ "$kind" = title ]; then what="pull request title"; else what="commit message"; fi
{
  echo "This $what does not follow conventions/commits.md:"
  echo
  echo "    $subject"
  echo
  printf '%s' "$problems"
} >&2
exit 1
