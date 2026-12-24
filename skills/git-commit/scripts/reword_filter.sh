#!/usr/bin/env sh
# Message filter for `git filter-branch --msg-filter`: replaces the subject of the commits listed
# in $MAP (tab-separated "full-sha<TAB>new subject"), keeps the body unless KEEP_BODY=0, and leaves
# every other commit's message untouched. Reads the old message on stdin, as filter-branch gives it.
#   MAP=/abs/map.tsv KEEP_BODY=1 git filter-branch --msg-filter /abs/path/reword_filter.sh -- <branch>
msg=$(cat)
new=$(awk -F '\t' -v c="$GIT_COMMIT" '$1 == c { print $2; exit }' "$MAP")
if [ -z "$new" ]; then
  printf '%s\n' "$msg"
  exit 0
fi
printf '%s\n' "$new"
if [ "${KEEP_BODY:-1}" = 1 ]; then
  body=$(printf '%s\n' "$msg" | sed 1d | sed '/./,$!d')   # body without leading blank lines
  if [ -n "$body" ]; then
    printf '\n%s\n' "$body"
  fi
fi
exit 0
