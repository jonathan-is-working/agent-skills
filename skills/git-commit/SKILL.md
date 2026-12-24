---
name: git-commit
description: Write and make commits that follow scoped Conventional Commits, `type(scope): description`, one logical change per commit. Use whenever you commit, stage changes into commits, split a messy working tree into atomic commits, write or review a commit message, push, check a branch's history before a pull request, or reword past commits to the standard (history rewrite, force push) — even when the user only says "commit", "commit & push" or "/commit", or pastes a diff and asks for a message.
---

# Git commit

Every commit is one logical change with a subject in scoped Conventional Commits:

```
type(scope): description
```

## The subject

- **type** — what kind of change:

  | type | use for |
  |---|---|
  | `feat` | a new capability or behaviour a user can notice |
  | `fix` | a bug fix: something was wrong and now is right |
  | `refactor` | code change with no behaviour change |
  | `perf` | faster or lighter, same behaviour |
  | `docs` | documentation only (README, guides, comments-only changes) |
  | `test` | tests only |
  | `build` | build system, dependencies, packaging |
  | `ci` | CI configuration |
  | `style` | formatting only, no code meaning changed |
  | `chore` | maintenance that fits nothing above (repo hygiene, releases) |
  | `revert` | reverts an earlier commit |

  "update", "improve", "change" are not types: decide whether it adds behaviour (`feat`), repairs it (`fix`) or reshapes code (`refactor`).
- **scope** — required: the module, component or area touched, lowercase kebab-case (`dash`, `api`, `route-planner`, `deps`, `readme`). Reuse the scopes already in `git log`; pick from the repository's own structure (crate, package, top-level folder, feature) when there are none. Never `misc`, `stuff`, `general`, `update`.
- **description** — English, imperative ("add", not "added"/"adds"), lowercase first letter, no trailing period, no emoji, at most 72 characters (aim for 50). Say what changes for the reader, not which files moved: `feat(dash): show urgent tasks first`, not `feat(dash): update dash.rs`.
- **breaking change** — `!` before the colon, `feat(api)!: rename /v1/orders to /v1/checkout`, plus a `BREAKING CHANGE:` footer explaining the migration.

## The body

Subject only by default. Add a body only when the user asks for one, or for a breaking change, a security fix, a data migration or a revert: the reason (why), wrapped at 72 columns, never a restatement of the diff. Follow the user's or repository's explicit instruction when it says otherwise (some projects require subject-only commits).

Never add AI attribution: no "Generated with…", no assistant signature, no AI `Co-Authored-By` trailer, in the message or in author/committer data — unless the user or repository explicitly asks for one.

## Workflow

1. `git status --porcelain` and `git diff` (`git diff --staged` if something is staged). Read the change; never write a message from file names alone.
2. Split by logical change, not by file: a feature, its tests and its docs can share a commit; a refactor and a feature cannot; formatting goes alone. Aim for small commits (around 100 changed lines); split anything near 1,000. To split one file across commits, stage with `git apply --cached` on a filtered patch or commit in stages — `git add -p` and `git rebase -i` need a terminal an agent does not have.
3. Stage only the intended paths (`git add <paths>`), never secrets (`.env`, keys, tokens, credentials) or local-only files.
4. Check the subject: `scripts/check_subject.sh "type(scope): description"` (exit 0 = valid). It checks the structure; you still judge the type, the scope and the wording.
5. Commit: `git commit -m "type(scope): description"`; for a body, pass a second `-m` or a heredoc.
6. If a hook fails, fix the cause and make a new commit; do not `--amend` someone else's commit or skip hooks (`--no-verify`) unless the user asks.

## Pushing and history

- Push only when the user asks. Never `--force` a shared branch without an explicit request; when rewriting is requested, use `--force-with-lease`.
- To reword existing commits to this standard, follow `references/rewrite-history.md`: backup first, messages only, same trees, verify, then push.

## Examples

| change | ❌ | ✅ |
|---|---|---|
| new dashboard ordering | `fix: dashboard update` | `feat(dash): show urgent tasks first` |
| stops cutting long notes | `core: room for faithful notes` | `fix(core): stop truncating long notes` |
| new screenshots | `Updated screenshots.` | `docs(readme): refresh dashboard screenshots` |
| bump a crate | `deps` | `build(deps): bump ratatui to 0.30` |
| rename without behaviour change | `feat(sync): rename helpers` | `refactor(sync): rename merge helpers` |
