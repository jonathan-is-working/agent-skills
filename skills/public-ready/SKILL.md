---
name: public-ready
description: >-
  Audits, sanitizes, polishes, and prepares any GitHub repository to be
  production and public-ready: security and history scan, clean-checkout CI
  verification, dual licensing (MIT + Apache-2.0), sharp scannable README with
  real previews, practical CONTRIBUTING.md, clean Conventional Commits, and
  curated GitHub metadata. Use before open-sourcing or publishing a repo.
license: MIT OR Apache-2.0
compatibility: Requires git and GitHub CLI (gh); optional gitleaks and git-filter-repo for history scanning and remediation.
metadata:
  author: jonathan-is-working
  version: "1.1.0"
---

# GitHub Public-Ready Skill

Transform any private, rough, or work-in-progress repository into a crisp, high-signal, public-ready open-source project.

---

## 🎯 Core Philosophy & Quality Criteria

A repository is **public-ready** when every criterion below is verified:

1. **Zero Secret or Private Data Leaks**: No tokens, cookies, passwords, keystores, `.env` values, personal home paths (`/home/...`), private notes, or assistant/session files in the working tree **or** Git history.
2. **Clean-Checkout Verification**: Lint, unit tests, and build pass from a **clean checkout** (tests must never depend on gitignored generated build artifacts). CI (`.github/workflows/ci.yml`) is green after push.
3. **Sharp, Scannable README (~100-160 lines)**: A reader understands what the project does, sees how it looks, and finds the commands in 15 seconds. No architectural essays, no folder trees, no stale test counts, no redundant prose, and **never use em dashes (`—`)** - always use standard hyphens (`-`).
4. **Dual Licensing (MIT OR Apache-2.0)**: `LICENSE-MIT` and `LICENSE-APACHE` for independently owned software, plus third-party data/font/asset attributions when applicable. Preserve upstream/academic licenses on forks or constrained projects.
5. **Practical `CONTRIBUTING.md`**: Holds local verification commands, architectural invariants/guidelines (kept *out* of the README), bug-reporting info, and the contribution license clause.
6. **Curated GitHub Metadata & Safe Visibility**: Crisp English product description focused purely on what the product does (**no technologies appended in parentheses**, no trailing period, no em dashes), 8-12 lowercase hyphenated topics, and **keep visibility Private until the user explicitly approves going Public**.

---

## 🛠️ Step-by-Step Procedure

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
   - Never use em dashes (`—`); use `-`.
   - Closing clause:
     `By contributing, you agree that your contributions are licensed under the project's terms (MIT OR Apache-2.0).`
3. **Verify CI (`.github/workflows/ci.yml`)**:
   - Runs lint, unit tests, and build on `push` (`main`) and `pull_request`.
   - Confirm locally that `test` passes **without** pre-existing gitignored generated files (simulate a fresh checkout).

---

### Phase 4: Visual Previews (When the Project Has UI / CLI / Output)

If the project has a visual surface (mobile/web app, TUI, generated PDF/report):

1. Capture real, crisp screenshots (English UI matching an English README; realistic non-personal sample data; clean status bar, e.g. Android SystemUI demo mode `9:41` + 100% battery; both Light and Dark themes when supported).
2. Store lightweight PNGs in `assets/screenshots/` (or `assets/`), keeping total size lean (~< 1 MB).
3. Inspect every captured image visually before committing and fix clipped labels, awkward crops, or empty states.

---

### Phase 5: Sharp README Standard

Keep `README.md` **concise (~100-160 lines)**, scannable, and strictly factual.

**Strict Style Rules:**
- **No em dashes (`—`) anywhere** in README, docs, UI labels where inappropriate, or GitHub metadata. Always use a plain hyphen (`-`), colon (`:`), or clean sentence break.
- **No AI marketing fluff or generic taglines**: Avoid hollow sign-offs like `"Built for fast, safe X"`, `"Crafted with care"`, or `"Seamless..."`. Every sentence must carry concrete, grounded meaning.

**What to INCLUDE:**
- **Centered header**: `# <EMOJI> <PROJECT_NAME>`, 1-line bold punchline, 1-line italic subtitle.
- **`for-the-badge` shields**: live GitHub Actions CI status badge (`img.shields.io/github/actions/workflow/status/<OWNER>/<REPO>/ci.yml?branch=main&style=for-the-badge&logo=githubactions&logoColor=white&label=CI`), core stack badges, `License-MIT%20%2F%20Apache--2.0`, and `PRs-welcome`.
- **Compact centered nav bar**: 5-7 links max (`Preview • Features • Quick Start • Commands • Contributing • License`).
- **`## 🖼️ Preview`** (right after the header when visual previews exist): centered grid/table (`width="240"` for mobile portrait screenshots, side-by-side for desktop/documents). Use plain `-` in captions (e.g. `Desktop - Light theme`).
- **`## ✨ Features`**: straight, plain-language, instantly readable - **4-5 bullets max**, each **one short line (~6-14 words)** in `- **2-3 word hook** - plain description of what the user can do` format (or a 3-row mode table + 3 bullets max, never both). Focus strictly on **user capabilities and outcomes**, NOT internal implementation mechanics (keep Shadow DOM, polling intervals, packaging internals, protocol details, and architecture out of Features; put those in `CONTRIBUTING.md` if needed).
- **`## 🚀 Quick Start`**: 1-line prerequisites + single copy-pasteable `git clone` / install / run block (plus 1-2 lines for signed builds/releases if relevant).
- **Optional usage snippet** (only if a core user workflow needs an example, e.g. JSON import format or CLI snippet).
- **`## ⌨️ Commands`**: crisp `| Command | Description |` table of real verified commands.
- **`## 🤝 Contributing`**: 1-line pointer to `CONTRIBUTING.md`.
- **`## 📜 License`**: dual-license line (+ compact third-party data table if applicable) + optional sober, real, sharp `<sub>` closing note (factual and concrete, or omit if nothing meaningful to add - never generic marketing copy).

**What to OMIT (to avoid README bloat):**
- ❌ Em dashes (`—`).
- ❌ Technical implementation jargon inside `Features`.
- ❌ Generic/cheesy footer taglines (`Built for fast, safe...`, `Crafted with...`).
- ❌ `Project Structure` ASCII directory trees.
- ❌ `Validation` / hardcoded test counts (they go stale fast).
- ❌ `Principles` / internal architecture deep-dives (put invariants in `CONTRIBUTING.md`).
- ❌ `Continuous Integration` prose sections (the live CI badge already links to `.github/workflows/ci.yml`).
- ❌ Redundant `Updates` sections that repeat Quick Start / Commands.

```markdown
<div align="center">

# <EMOJI> <PROJECT_NAME>

**<ONE_LINE_BOLD_PUNCHLINE>**
_<ITALIC_SUBTITLE_HIGHLIGHTING_CORE_APPROACH>_

[![CI](https://img.shields.io/github/actions/workflow/status/<USER>/<REPO>/ci.yml?branch=main&style=for-the-badge&logo=githubactions&logoColor=white&label=CI)](https://github.com/<USER>/<REPO>/actions/workflows/ci.yml)
[![Stack](https://img.shields.io/badge/<TECH>-<VERSION>-<COLOR>?style=for-the-badge&logo=<LOGO>&logoColor=white)](<URL>)
[![License](https://img.shields.io/badge/License-MIT%20%2F%20Apache--2.0-blue?style=for-the-badge)](#-license)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen?style=for-the-badge)](CONTRIBUTING.md)

<p align="center">
  <a href="#-preview">Preview</a> •
  <a href="#-features">Features</a> •
  <a href="#-quick-start">Quick Start</a> •
  <a href="#%EF%B8%8F-commands">Commands</a> •
  <a href="#-contributing">Contributing</a> •
  <a href="#-license">License</a>
</p>

</div>

---

## 🖼️ Preview

<div align="center">
  <!-- Desktop/TUI: ![Preview](assets/preview.png) -->
  <!-- Mobile: 3-column table with <img src="assets/screenshots/..." width="240" /> -->
</div>

---

## ✨ Features

- **<2-3 word hook>** - <Straight, plain-language user capability (~6-14 words)>
- **<2-3 word hook>** - <What the user gets, never internal implementation jargon>
- **<2-3 word hook>** - <4-5 bullets max so the whole section scans in 5 seconds>

---

## 🚀 Quick Start

**Prerequisites:** <One-line requirements>.

```sh
git clone https://github.com/<USER>/<REPO>.git
cd <REPO>
# install & run
```

---

## ⌨️ Commands

| Command | Description |
| :--- | :--- |
| `<cmd>` | <What it does> |

---

## 🤝 Contributing

Issues and pull requests are welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) for local checks and guidelines.

---

## 📜 License

Dual-licensed under [MIT](LICENSE-MIT) or [Apache-2.0](LICENSE-APACHE), at your option.

<div align="center">
  <sub><Optional sober, concrete 1-line closing note - never marketing fluff.></sub>
</div>
```

---

### Phase 6: Clean Commits, GitHub Metadata & Verification

1. **Atomic Conventional Commits**:
   - English, imperative lowercase subject, no trailing period, **never** add AI attribution or `Co-Authored-By` trailers.
   - Separate application changes from documentation/hygiene commits.
2. **Configure GitHub Metadata** (`gh repo edit`):
   - **Description (About)**: crisp, plain-English description focused strictly on **what the product does**. **Do NOT append technologies/stack in parentheses**, no trailing period, no em dashes.
   - **Topics**: 8-12 lowercase hyphenated tags covering domain + stack (the stack lives in Topics and README badges, not in the About text).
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
