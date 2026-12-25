<div align="center">

# 🧩 agent-skills

**Personal Agent Skills collection, SHA-pinned global workflow stack, and audited local skill vault.**

[![CI](https://github.com/jonathan-is-working/agent-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/jonathan-is-working/agent-skills/actions/workflows/ci.yml)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776ab)](#install)
[![License: MIT or Apache-2.0](https://img.shields.io/badge/license-MIT%20%2F%20Apache--2.0-blue)](#license)

A set of skills for Claude Code, Codex and Antigravity: 33 global ones (13 authored, 20 pinned third-party),
plus a local vault indexing 1,013 more across 53 repositories, copied into a project only when it needs them.

</div>

## Features

- **Set up your global stack with one script.** `scripts/install_global.sh` installs the 33 skills listed in `global-skills.tsv`, or only the 13 authored ones with `--only own`.
- **Stop on upstream changes.** Each third-party repository is pinned to a 40-character commit SHA, and the script blocks if upstream has moved unless you pass `--allow-unpinned`.
- **Keep your context for your project.** `project-skill-curator` leaves external skills in an offline vault and copies at most 3 justified ones per pass, unless you ask for more.
- **Know what you copy.** Installs check each `SKILL.md` SHA-256, reject symlinks and path traversal, and keep upstream licenses with a provenance record.

## Install

You need an [agentskills.io](https://agentskills.io)-compatible agent, Python 3.10+ (stdlib only), Git and Node.js (`npx`).

To install only the curator:

```sh
npx skills add jonathan-is-working/agent-skills --skill project-skill-curator
```

To install the global stack, preview it first. This installs into your user-wide skills (`npx skills add -g`).

```sh
git clone https://github.com/jonathan-is-working/agent-skills.git
cd agent-skills
bash scripts/install_global.sh --dry-run
bash scripts/install_global.sh
```

## Curate skills for a project

Installing hundreds of skills globally bloats context windows, triggers conflicting routers, and exposes projects to unreviewed third-party prompts. [`project-skill-curator`](skills/project-skill-curator/SKILL.md) avoids that.

1. **Build a local read-only vault** from [`starter-repos.tsv`](skills/project-skill-curator/assets/starter-repos.tsv), with shallow clones, `core.hooksPath=/dev/null` and no script execution. From the repository:
   ```sh
   export SKILL_VAULT_DIR="$HOME/.local/share/skill-vault"
   bash skills/project-skill-curator/scripts/sync_vault.sh skills/project-skill-curator/assets/starter-repos.tsv "$SKILL_VAULT_DIR"
   python3 skills/project-skill-curator/scripts/audit_vault.py --vault "$SKILL_VAULT_DIR"
   python3 skills/project-skill-curator/scripts/build_reports.py --vault "$SKILL_VAULT_DIR"
   ```
2. **Inspect the project and query the vault** with `vault.py search --query "<terms>"` to get candidates with their exact `SKILL.md` SHA-256 and static audit reports.
3. **Judge finalists on four gates:** immediate task need, concrete file evidence in the project, distinct value over existing skills, and portable dependencies.
4. **Install atomically with provenance** from a JSON selection plan (`--dry-run`, then `--apply`). It rejects symlinks, path traversal, escaping relative links, duplicates and SHA-256 mismatches, keeps upstream licenses in `.curator-provenance/` and writes `.project-skill-curator.json`.

## The global stack (33 skills)

Tracked in [`global-skills.tsv`](global-skills.tsv).

| Category | Count | Skills | Sources |
| :--- | :---: | :--- | :--- |
| **Curation & Discovery** | 2 | `project-skill-curator`, `find-skills` | `own`, [`vercel-labs/skills`](https://github.com/vercel-labs/skills) |
| **Debugging & Verification** | 2 | `systematic-debugging`, `verification-before-completion` | [`obra/superpowers`](https://github.com/obra/superpowers) |
| **Security** | 1 | `security-audit` | [`cloudflare/security-audit-skill`](https://github.com/cloudflare/security-audit-skill) |
| **Publishing & Git** | 3 | `public-ready`, `github-publish`, `git-commit` | `own` |
| **Slides & LaTeX** | 4 | `editorial-animated-beamer`, `slide-design`, `beamer-presentation`, `latex-report` | `own` |
| **Writing & Anti-Slop** | 5 | `rapport-fr`, `bon-francais`, `anti-ai-slop`, `deslopify`, `no-ai-slop` | `own`, [`JuliusBrussee/skills`](https://github.com/JuliusBrussee/skills) |
| **UI & Frontend** | 6 | `design-md` _(134 brand DESIGN.md specs)_, `frontend-design`, `vercel-react-best-practices`, `web-design-guidelines`, `agent-browser` _(isolated profiles)_, `last-20-percent` | `own` ([`VoltAgent/awesome-design-md`](https://github.com/VoltAgent/awesome-design-md)), [`anthropics/skills`](https://github.com/anthropics/skills), [`vercel-labs/agent-skills`](https://github.com/vercel-labs/agent-skills), [`vercel-labs/agent-browser`](https://github.com/vercel-labs/agent-browser), [`JuliusBrussee/skills`](https://github.com/JuliusBrussee/skills) |
| **Architecture & Review** | 4 | `grill-me`, `zoom-out`, `improve`, `understand-anything-knowledge-graph` | [`mattpocock/skills`](https://github.com/mattpocock/skills), [`shadcn/improve`](https://github.com/shadcn/improve), [`aradotso/trending-skills`](https://github.com/aradotso/trending-skills) |
| **Token Efficiency** | 5 | `caveman`, `caveman-compress`, `caveman-help`, `caveman-review`, `compress` | [`JuliusBrussee/caveman`](https://github.com/JuliusBrussee/caveman) |
| **Visual Explainers** | 1 | `teardown` | [`gvsrusa/teardown`](https://github.com/gvsrusa/teardown) |

## The local vault (1,013 skills, 53 repositories)

Inactive by default, and installed per project on demand through the curator. The repositories are listed in [`starter-repos.tsv`](skills/project-skill-curator/assets/starter-repos.tsv).

| Category | Repos | Indexed Skills | Highlights |
| :--- | :---: | :---: | :--- |
| **00 · Meta-skills & Orchestration** | 9 | 201 | Planning, TDD, context engineering, `SkillSpector` security scanner |
| **01 · Founder, Strategy & Product** | 6 | 265 | Customer discovery, PRDs, pricing, pitch deck review, red-teaming, fundraising |
| **02 · UX/UI & Anti-Slop** | 6 | 58 | Design direction, layout critique, micro-interactions, de-slopping |
| **03 · Web, Browser & Quality** | 3 | 27 | React/Next.js, Core Web Vitals, Lighthouse, accessibility, browser QA |
| **04 · Backend, Security & Auth** | 5 | 103 | Postgres/Supabase, Stripe, Better Auth, security audits, Sentry |
| **05 · Mobile iOS / Android** | 4 | 165 | Expo, React Native performance, SwiftUI, native Apple audits |
| **06 · Desktop macOS / Cross-Platform** | 3 | 32 | Native macOS, Tauri v2, secure Electron IPC & packaging |
| **07 · Video, Remotion & Motion** | 13 | 88 | Remotion, launch films, kinetic typography, Manim, FFmpeg pipelines |
| **08 · Marketing & Monetization** | 1 | 53 | Copywriting, SEO, CRO, landing pages, pricing, ASO, analytics |
| **09 · Hackathons & Jury Demos** | 3 | 21 | Scoping, jury criteria, demo checklists, submission sprints |

## Commands

| Command | Description |
| :--- | :--- |
| `bash scripts/install_global.sh [--dry-run] [--only own\|third-party] [--allow-unpinned]` | Install the SHA-pinned global stack from `global-skills.tsv` |
| `python3 skills/project-skill-curator/scripts/vault.py search --query "<terms>"` | Search the local audited skill vault |
| `python3 skills/project-skill-curator/scripts/vault.py install --plan plan.json --dry-run` | Validate a selection plan without copying |
| `python3 skills/project-skill-curator/scripts/vault.py install --plan plan.json --apply` | Copy justified skills with provenance |
| `python3 scripts/validate_skills.py` | Validate all authored skills against the `agentskills.io` spec |
| `python3 -m unittest discover -s tests -v` | Run repository unit tests |

## Contributing

Issues and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for local verification and authoring rules.

## License

Authored skills and scripts are dual-licensed under [MIT](LICENSE-MIT) or [Apache-2.0](LICENSE-APACHE), at your option (except `anti-ai-slop` and `design-md`, MIT). Third-party skills referenced in `global-skills.tsv` and `starter-repos.tsv` remain under their respective upstream licenses.
