#!/usr/bin/env sh
# Check commit subjects against scoped Conventional Commits.
#   check_subject.sh "feat(dash): show urgent tasks first"   one subject
#   git log --format=%s main | check_subject.sh -            subjects on stdin
# Exit 0 when every subject is valid; otherwise print the invalid ones and exit 1.
# Structure only: the type, the scope and the wording still need judgment.
re='^(feat|fix|docs|style|refactor|perf|test|build|ci|chore|revert)\([a-z0-9]+(-[a-z0-9]+)*\)!?: [a-z0-9`"].{0,70}[^.]$'
check() {
  case "$1" in Merge\ *|Revert\ \"*) return 0 ;; esac   # git's own merge/revert subjects
  printf '%s\n' "$1" | grep -Eq "$re" || { printf 'invalid: %s\n' "$1"; return 1; }
}
status=0
if [ "${1:-}" = "-" ]; then
  while IFS= read -r line; do check "$line" || status=1; done
else
  [ $# -ge 1 ] || { echo "usage: check_subject.sh \"type(scope): description\" | -" >&2; exit 2; }
  check "$1" || status=1
fi
exit $status
