# Rewording past commits to Conventional Commits

Only when the user explicitly asks to rewrite history. It changes every commit hash after the first
reworded one: open pull requests, other clones, forks, deployed revisions and links to commits keep
pointing at the old hashes.

## 1. Inventory

```sh
git fetch origin
git log --format='%H%x09%s' origin/<branch> | scripts/check_subject.sh -   # what is invalid
git status --porcelain                                                       # must be clean
git log --format='%h %an <%ae>' | sort -u -k2                                # authors stay as they are
```

Check with the user: which repositories and branches, whether bodies are kept or dropped, and that
nobody else has unpushed work on top of the branch.

## 2. Backup

```sh
git bundle create ../<repo>-before-reword-$(date +%F).bundle --all
git branch backup/before-reword
```

## 3. Mapping

Write a tab-separated file `sha<TAB>new subject`, one line per commit to reword, judging each commit's
diff (`git show --stat <sha>`), not its old subject alone. Leave git's own merge subjects as they are.
Validate the new subjects:

```sh
cut -f2 map.tsv | scripts/check_subject.sh -
```

## 4. Rewrite messages only

```sh
MAP="$PWD/map.tsv" KEEP_BODY=1 FILTER_BRANCH_SQUELCH_WARNING=1 \
  git filter-branch -f --msg-filter "$SKILL_DIR/scripts/reword_filter.sh" --tag-name-filter cat -- <branch>
```

`$SKILL_DIR` is this skill's folder; `MAP` must be an absolute path. `KEEP_BODY=0` drops bodies.
A message filter must exit 0 for every commit, including those without a body: that is why the
logic lives in the script rather than in an inline one-liner. `git filter-repo --message-callback`
does the same and is faster when it is installed.

## 5. Verify before pushing

```sh
git diff backup/before-reword HEAD --stat            # empty: same final tree
git rev-list --count backup/before-reword            # same number of commits as
git rev-list --count HEAD
git log --format=%s | scripts/check_subject.sh -     # every subject valid
git log --format='%an <%ae>' | sort -u               # authors unchanged, no AI trailer added
```

## 6. Push and clean up

```sh
git push --force-with-lease origin <branch> [--tags]
rm -rf .git/refs/original && git reflog expire --expire=now --all   # only once the user is satisfied
```

Tell the user which hashes changed, that other clones must `git fetch && git reset --hard origin/<branch>`
(after saving local work), and where the bundle is to restore the old history.
