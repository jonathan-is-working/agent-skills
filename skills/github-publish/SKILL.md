---
name: github-publish
description: >-
  Prepares, audits, creates, configures, or publishes a GitHub repository with
  accurate documentation and metadata, scoped Conventional Commits, and a
  mandatory PASS/BLOCK pre-publication security gate. Use for repository cleanup
  before sharing or any GitHub push or visibility change.
license: MIT OR Apache-2.0
compatibility: Requires git, GitHub CLI (gh), and a local secret scanner such as gitleaks.
metadata:
  author: jonathan-is-working
  version: "1.0.0"
---

# GitHub Publish

Complete authorized repository work with Git and `gh`. Apply this skill before pushes, public creation, visibility changes, releases, or public transfers. A request to audit or prepare alone does not authorize publication. Do not request approval again for a publication the user explicitly requested.

## Style and language

Use English for new commit messages and GitHub metadata. Write documentation in English by default, unless the project's intended audience calls for another language. Preserve established terminology. Keep the README proportionate to the project and document only verified features, commands, paths, links, versions, and configuration. Include previews, badges, contribution guidance, and architecture only when useful. Never invent claims or add unsolicited assistant branding.

Match the owner's established repository conventions (concise lowercase kebab-case names, factual English descriptions and topics, verified quick starts, and clear licensing). Always verify current repository details and URLs directly rather than copying them from memory; clone URLs, badges, and CI claims can become stale. Never infer permission to publish a private repository from the style or visibility of other repositories.

## Discover and prepare

Inspect project structure, technology, `git status`, branches, remotes, tags, recent history, and `gh auth status`. Verify the authenticated account, intended owner, repository name, visibility, default branch, and exact outgoing refs. Do not assume `origin` is correct. Preserve unrelated local and remote changes. Fetch refs when needed; stop on unexpected ownership, visibility, or divergent history. Never force-push or rewrite history without explicit authorization.

Choose a short, descriptive lowercase kebab-case name. Write a factual, concise English GitHub description and a few accurate topics for domain and technology. Set a homepage only when it exists. Recheck URLs after naming or owner changes.

Review `.gitignore`, `.env.example` when needed, generated files, large assets, symlinks, submodules, LFS, and accidental session or assistant files. Preserve intentional project configuration; do not change unrelated application code to make publication look clean.

Preserve existing licenses and third-party notices; never silently relicense. Confirm redistribution rights for source, datasets, documents, fonts, media, vendored code, and collaborator contributions. MIT OR Apache-2.0 with complete license texts is a recurring convention for independently owned software, not a default. Academic or third-party materials may require another choice. If rights or the intended license are unclear, block public publication.

## Git and commit standards

Create only necessary, atomic commits. Stage only intended files and review staged changes before committing.

All new commits must follow scoped Conventional Commits: `type(scope): description`. Allowed types: `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `build`, `ci`, `chore`, and `revert`.

The scope is mandatory, meaningful lowercase kebab-case, and identifies the affected module, component, or functional area. Avoid generic scopes such as `misc`, `stuff`, or `general`. Write English subjects in imperative wording, with lowercase initial letters, no trailing period or emojis; prefer at most 72 characters. Examples: `feat(auth): add password reset`, `fix(route-planner): handle empty routes`, `docs(readme): document installation`, `refactor(config): simplify environment loading`, `perf(search): reduce query latency`, `test(parser): cover malformed input`, `build(deps): update dependencies`, `ci(github-actions): configure automated tests`, `chore(repo): prepare initial publication`.

For breaking changes use `type(scope)!: description` and add a `BREAKING CHANGE:` footer when needed. Use the configured, authorized human Git identity; never invent or impersonate an author.

Never add AI attribution, assistant signatures, generated-by notices, promotional references, or AI-related co-author trailers in commit messages or author/committer metadata. Preserve legitimate human attribution and legally required disclosures. Inspect outgoing commit messages and metadata; block publication if unsolicited assistant attribution remains unresolved. Report historical formatting inconsistencies without rewriting commits merely for formatting. Never amend, squash, rebase, or rewrite existing history without explicit authorization.

## Mandatory publication gate

Before a push, public repository creation, visibility change to public, release, or transfer to a public destination, establish `PASS` or `BLOCK`. Apply relevant privacy and security checks to private pushes too. Perform the checks directly with Git, `gh`, available local scanners, and careful review; do not rely on executable scripts or hooks.

Verify the account, owner, repository URL, visibility, branch/upstream, exact outgoing commits/refs and objects, remote history, and fast-forward status. For a new repo, inspect all history that will be exposed. For visibility changes, inspect every affected branch, tag, release, and repository surface. If scope or destination is uncertain, block.

Inspect outgoing files and history, including deleted files, for credentials, real `.env` files, private keys, personal/confidential data, internal endpoints, private logs/data, local paths, dumps, LFS objects, submodule URLs, and accidental assistant/session material. Run a local secret scanner such as Gitleaks over the full relevant history; never print secret values or send them to an external scanner. If the history cannot be reliably scanned, block public publication. If credentials are exposed, block, identify affected commits/files without revealing values, require rotation where needed, and do not rewrite history without explicit authorization. Removing a secret from the current tree is insufficient if it remains in outgoing history.

Check redistribution rights and third-party notices. Review `.gitignore`, generated/large files, and `git diff --check`; run relevant tests, build, lint, formatting, type checks, and README commands. Verify the public README, intentional license, description, topics, and clone/setup instructions. Report skipped checks; never call them successful. Rights clearance, personal-data review, and semantic judgment require review in addition to automated scanners.

Validate every newly created commit subject against:

`^(feat|fix|docs|style|refactor|perf|test|build|ci|chore|revert)\([a-z0-9]+(?:-[a-z0-9]+)*\)!?: [a-z0-9].*$`

Validate semantics, English wording, scope relevance, author identity, and attribution separately; structural validation alone is insufficient. Report destination, visibility, refs, checks, unavailable checks, issues, remediation, and verdict. `BLOCK` forbids publication through any alternate command, API, interface, or `--no-verify`. Recheck after changes to commits, refs, destination, or visibility.

## Publish and verify

For a new public repository, finish local preparation and preliminary security/quality checks, create the remote privately, configure description/topics/default branch, verify destination and visibility, pass the public gate, push only the intended branch privately, verify remote contents, rerun the gate, then change visibility to public. Do not create an immediately public repo with incomplete metadata.

For a new private repository, complete local preparation and preliminary security/quality checks before creating the remote. Configure the repository, verify destination and visibility, pass the private publication gate, push only intended refs, and verify remote state. Never change its visibility unless explicitly authorized. No preliminary local check authorizes a push; always validate the actual destination and outgoing scope.

For an existing repository, inspect remote branches/history and pass the gate before pushing or changing visibility. Preserve unrelated changes. Push only authorized branches/tags; never use `--all` or `--mirror` by default. Do not create a release unless requested.

After mutation, compare local and remote SHAs using Git and `gh`. Verify URL, owner, visibility, branch, description, topics, license, and README. Report CI as passed, pending, or failed based on actual results. If an operation partially fails, report its real state and resume from verified state; do not make destructive cleanup guesses.

End with `PUBLISHED`, `UPDATED`, `READY`, `BLOCKED`, or `FAILED`, the repository URL when present, commits created/pushed, gate and remote verification, CI status, and remaining issues.
