# The local vault (1,013 skills, 53 repositories)

Inactive by default, and installed per project on demand through the curator. The repositories are listed in [`starter-repos.tsv`](../skills/project-skill-curator/assets/starter-repos.tsv).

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

## Curate skills for a project

Installing hundreds of skills globally bloats context windows, triggers conflicting routers, and exposes projects to unreviewed third-party prompts. [`project-skill-curator`](../skills/project-skill-curator/SKILL.md) avoids that.

1. **Build a local read-only vault** from [`starter-repos.tsv`](../skills/project-skill-curator/assets/starter-repos.tsv), with shallow clones, `core.hooksPath=/dev/null` and no script execution. From the repository:
   ```sh
   export SKILL_VAULT_DIR="$HOME/.local/share/skill-vault"
   bash skills/project-skill-curator/scripts/sync_vault.sh skills/project-skill-curator/assets/starter-repos.tsv "$SKILL_VAULT_DIR"
   python3 skills/project-skill-curator/scripts/audit_vault.py --vault "$SKILL_VAULT_DIR"
   python3 skills/project-skill-curator/scripts/build_reports.py --vault "$SKILL_VAULT_DIR"
   ```
2. **Inspect the project and query the vault** with `vault.py search --query "<terms>"` to get candidates with their exact `SKILL.md` SHA-256 and static audit reports.
3. **Judge finalists on four gates:** immediate task need, concrete file evidence in the project, distinct value over existing skills, and portable dependencies.
4. **Install atomically with provenance** from a JSON selection plan (`--dry-run`, then `--apply`). It rejects symlinks, path traversal, escaping relative links, duplicates and SHA-256 mismatches, keeps upstream licenses in `.curator-provenance/` and writes `.project-skill-curator.json`.

The curator copies at most 3 justified skills per pass, unless you ask for more. Installs check each `SKILL.md` SHA-256, reject symlinks and path traversal, and keep upstream licenses with a provenance record.
