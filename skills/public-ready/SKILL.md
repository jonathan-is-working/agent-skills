---
name: public-ready
description: >-
  Audits, sanitizes, and prepares a GitHub repository to go public: secret and
  history scan, clean-checkout verification, licensing, CONTRIBUTING.md, GitHub
  metadata, and a README that a person or a coding agent understands in under a
  minute, without generic AI-template filler. Use before open-sourcing or
  publishing a repo, or to write, rewrite, or audit a project README.
license: MIT OR Apache-2.0
compatibility: Requires git and GitHub CLI (gh); Python 3.9+ for the README check; optional gitleaks and git-filter-repo for history scanning and remediation.
metadata:
  author: jonathan-is-working
  version: "2.2.0"
---

# GitHub Public-Ready Skill

Prepare a repository so a stranger can trust it, understand it, install it, and use it.

For a README-only request, do Phases 4 and 5 and skip the rest: only points 3 and 4 below apply. You may add a file under `docs/`, or `CONTRIBUTING.md`, when it receives useful content removed from the README. Link only to files that exist.

## Done means

1. **No leaks**: no tokens, cookies, passwords, keystores, `.env` values, personal home paths (`/home/...`), private notes, or assistant session files in the working tree **or** Git history.
2. **Clean checkout works**: lint, tests, and build pass from a fresh clone, and CI is green after the push.
3. **README answers the reader**: what it is, what it does, how to install it, how to use it, using only facts checked against the repository.
4. **README commands were run**: every install and first-use command was executed in a clean clone, or is reported as not run.
5. **Rights are clear**: license files, third-party attributions, and upstream licenses are correct.
6. **Contributors have a page**: `CONTRIBUTING.md` holds checks, invariants, and architecture notes.
7. **Metadata matches the product**, and visibility stays Private until the user explicitly approves going Public.

---

### Phase 1: Pre-Audit & Safety Backup

1. **Inspect Git & GitHub state**:
   ```sh
   git status
   git remote -v
   git log --oneline -n 10
   gh repo view --json name,description,isPrivate,isFork,parent,licenseInfo,repositoryTopics
   ```
2. **Preserve local-only files**: Exclude personal notes, internal docs, or local scratch folders via `.git/info/exclude` instead of deleting user data or committing them.
3. **Create a safety backup bundle** before any history rewrite:
   ```sh
   git bundle create /tmp/$(basename "$PWD").backup.bundle --all
   ```

---

### Phase 2: Security & Privacy Deep Scan

1. **Scan working tree & full Git history** for secrets, personal data, and private paths:
   - Patterns: JWTs (`eyJ...`), bot tokens (`bot[0-9]+:`), API keys (`ghp_`, `github_pat_`, `AKIA`, `AIza`), private keys (`-----BEGIN`), cookies (`cf_clearance`, `datadome`), keystores (`storePassword`, `keyPassword`), hardcoded emails or `/home/<user>` paths, and private-repo mentions in docs (e.g. "Since this repo is private, add a token...").
   - **Never print secret values** in the conversation, logs or reports: show only commit, file and line, and redact the rest.
   ```sh
   # secrets in the working tree and full history, values redacted
   gitleaks git --redact --no-banner -v .
   # personal paths and emails: list revision:path only, never the matching line
   git grep -I -l -E "(/home/[a-z]|[a-z0-9._-]+@gmail\.com)" $(git rev-list --all) | sort -u | head -n 40
   ```
2. **If secrets exist in past commits**:
   - **Never** rewrite history or force-push without explicit user authorization.
   - Once authorized, sanitize via `git-filter-repo --replace-text` / `--invert-paths`, re-add `origin`, and require rotation of any exposed credentials.
3. **Harden `.gitignore`**:
   Ensure standard ignores cover dependencies, build outputs, caches, env files, and signing secrets:
   ```gitignore
   node_modules/
   dist/
   target/
   coverage/
   *.tsbuildinfo
   .DS_Store
   *.log
   .env
   .env.*
   !.env.example
   *.keystore
   *.jks
   keystore.properties
   ```
   Only add `.env.example` if the project actually uses runtime environment variables.

---

### Phase 3: Licensing & Community Standards

1. **Dual License (`MIT OR Apache-2.0`)**:
   - Skip relicensing on forks with incompatible copyleft licenses (e.g. GPLv3) or constrained academic repos.
   - Otherwise propose root `LICENSE-MIT` and `LICENSE-APACHE`, and **ask before relicensing**: never replace or delete an existing `LICENSE` silently. If the repository already has another license, keep it unless the owner confirms the change.
   - Keep a compact attribution table in `README.md` if the repo bundles third-party datasets, dictionaries, or fonts.
2. **Create `CONTRIBUTING.md`**:
   - Exact local verification commands (`lint`, `test`, `build`, optional E2E).
   - Core architectural invariants and coding rules (this is where technical constraints belong, *not* in the README).
   - Concise bug-reporting instructions.
   - Closing clause:
     `By contributing, you agree that your contributions are licensed under the project's terms (MIT OR Apache-2.0).`
3. **Verify CI (`.github/workflows/ci.yml`)**:
   - Runs lint, unit tests, and build on `push` (`main`) and `pull_request`.
   - Confirm locally that `test` passes **without** pre-existing gitignored generated files (simulate a fresh checkout).

---

### Phase 4: Real Previews

Skip this phase when the project has nothing to show. For a library, the preview is a short code example with its output.

1. Capture the real product doing its main job, with realistic non-personal data. Never use a mockup or a generated illustration as the product image. An existing image may stay where it is if it shows the current product; if it shows only part of it, say which part.
2. Choose the form that proves the main claim: one screenshot for a visual result, a short looping GIF of the real product when something changes on screen (about 5-10 steps, under 2 MB, readable at 800 px wide), a code block for text output.
3. Store images in `assets/`, about 1 MB in total. If both themes exist, serve them with `<picture>` and `prefers-color-scheme`.
4. If you cannot capture the interface, use a text example and tell the owner which picture is missing.
5. Write alt text that says what the image shows. Never leave a command, requirement, or limit only inside an image.
6. Open every image before committing. Retake clipped, empty, outdated, or unreadable ones.

---

### Phase 5: README

Read [references/readme-guide.md](references/readme-guide.md) before writing. It holds the section order, the shape per project type, the agent-friendly command rules, and before/after examples. [references/evidence.md](references/evidence.md) explains where the rules come from and how strong each source is; read it only to justify or change a rule.

1. **Collect facts first.** From the code, manifest, `--help` output, and tests, note: what it is, who it is for, the problem it solves, what it does today, requirements, install command, first useful command and its result, limits, and status. Mark what you could not verify.
2. **Ask the owner for what the repository cannot tell**: why it exists, and what it does better or worse than the obvious alternative. If they do not answer, leave it out. Never invent a motivation, a benchmark, or a user. A difference that the repository already states may stay, if the code supports it.
3. **Find the pitch.** The README sells the project with true things. Write one tagline about what the reader gains, and pick the three or four abilities that would make someone try it. Each one is a strong short phrase followed by the concrete fact that proves it.
4. **Write in the reader's order**: name, one plain sentence, preview, features, install, use, limits, links. Drop any section with nothing specific to say.
5. **Cut with the swap test.** Replace the project name with another project's. Delete or make specific every sentence that would still be true.
6. **Run the check** and fix every error. Treat warnings as questions, not orders:
   ```sh
   python3 <skill-dir>/scripts/check_readme.py README.md
   ```
7. **Run the commands** from the README, in order, in a clean clone. A clone does not isolate anything: read each command first, and use a temporary `HOME` and install root (or a container) so nothing reaches the owner's real tools or settings.
   - Servers: use a free port, check that your own process answered, then stop only that process.
   - Interactive programs: start them in a pseudo-terminal, or list them as not run.
   - Never run a step that publishes, pays, or deletes just to test it.
8. **Test with a fresh reader.** Using only the README text, answer: What is it? Who is it for? What can it do? How do I install it? What do I type first, and what should I see? What does it not do? Would you try it, and because of which line? Rewrite whatever cannot be answered. Use a subagent without project context when the user allows subagents. If you answer yourself, you already know the project: report this step as a self-check, not as a test.

House style, chosen by the owner: one emoji in the title that fits the project, none in section headings; one line of up to three small badges; a centered header, from the title to the preview; no em dashes; `-`, `:`, or a new sentence instead. To polish a README, keep its voice and edit locally. To rewrite one, keep its facts and any phrase that is clearly the owner's, then apply this guide. House style applies in both cases.

---

### Phase 6: Clean Commits, GitHub Metadata & Verification

1. **Atomic Conventional Commits**:
   - English, imperative lowercase subject, no trailing period, **never** add AI attribution or `Co-Authored-By` trailers.
   - Separate application changes from documentation/hygiene commits.
2. **Configure GitHub Metadata** (`gh repo edit`):
   - **Description (About)**: crisp, plain-English description focused strictly on **what the product does**. **Do NOT append technologies/stack in parentheses**, no trailing period, no em dashes.
   - **Topics**: 5-12 lowercase hyphenated tags a user would search for, covering domain + stack (the stack lives in Topics, not in the About text).
   ```sh
   gh repo edit <OWNER>/<REPO> \
     --description "<Crisp product-focused description without tech stack>" \
     --add-topic "<topic1>" --add-topic "<topic2>"
   ```
3. **Push & Verify CI**:
   - Push only intended branch (`git push origin main`).
   - Check actual GitHub Actions run (`gh run list` / `gh run watch`) and fix any clean-checkout CI failure before declaring ready.
4. **Visibility Control**:
   - **Leave the repository Private by default** and give the user the exact command (`gh repo edit <OWNER>/<REPO> --visibility public --accept-visibility-change-consequences`) unless they explicitly instructed to switch visibility to Public immediately.
5. **Report** what was run and passed, what was not run, and anything the owner must still decide.
