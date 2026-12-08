<div align="center">

# 🧩 agent-skills

**Personal Agent Skills collection, global stack manifest, and audited local skill curation.**
_Powered by [`project-skill-curator`](skills/project-skill-curator/SKILL.md) — built for Claude Code, Codex, Antigravity, and `agentskills.io`-compatible agents._

[![CI](https://img.shields.io/github/actions/workflow/status/jonathan-is-working/agent-skills/ci.yml?branch=main&style=for-the-badge&logo=githubactions&logoColor=white&label=CI)](https://github.com/jonathan-is-working/agent-skills/actions/workflows/ci.yml)
[![Agent Skills](https://img.shields.io/badge/Agent_Skills-spec_compliant-6548F5?style=for-the-badge)](https://agentskills.io)
[![License](https://img.shields.io/badge/License-MIT%20%2F%20Apache--2.0-blue?style=for-the-badge)](#-license)

<p align="center">
  <a href="#-project-skill-curator">Skill Curator</a> •
  <a href="#-global-skills-stack">Global Stack</a> •
  <a href="#-quick-start">Quick Start</a> •
  <a href="#%EF%B8%8F-commands">Commands</a> •
  <a href="#-contributing">Contributing</a> •
  <a href="#-license">License</a>
</p>

</div>

---

## 🧭 Project Skill Curator

Installing dozens of skills globally bloats context windows, triggers conflicting routers, and exposes projects to unreviewed third-party prompts. [`project-skill-curator`](skills/project-skill-curator/SKILL.md) keeps external skills in an **offline, read-only vault** and copies only **0–3 justified skills per pass** into a project.

### Workflow

1. **Build a local read-only vault** from the bundled 53-repo manifest (`assets/starter-repos.tsv`) — shallow clones with `core.hooksPath=/dev/null` and zero script execution:
   ```sh
   export SKILL_VAULT_DIR="$HOME/.local/share/skill-vault"
   bash skills/project-skill-curator/scripts/sync_vault.sh skills/project-skill-curator/assets/starter-repos.tsv "$SKILL_VAULT_DIR"
   python3 skills/project-skill-curator/scripts/audit_vault.py --vault "$SKILL_VAULT_DIR"
   python3 skills/project-skill-curator/scripts/build_reports.py --vault "$SKILL_VAULT_DIR"
   ```
2. **Inspect the project & query the vault** (`vault.py search --query "..."`) to retrieve candidates with their exact `SKILL.md` SHA-256 and static audit reports.
3. **Evaluate finalists on four gates**: immediate task need, concrete file evidence in the project, distinct value over existing skills, and portable dependencies.
4. **Install atomically with provenance** via a JSON selection plan (`--dry-run`, then `--apply`):
   - Rejects symlinks, path traversal, escaping relative references, duplicates, and SHA-256 mismatches.
   - Preserves upstream licenses in `.curator-provenance/` and writes `.project-skill-curator.json` with commit, hashes, and justification.

---

## 🌍 Global Skills Stack

The complete global stack — **11 authored skills** in [`skills/`](skills/) plus **17 third-party skills** referenced from upstream GitHub repositories — is tracked in [`global-skills.tsv`](global-skills.tsv) and installed in one command with [`scripts/install_global.sh`](scripts/install_global.sh).

| Source | Skills |
| :--- | :--- |
| [`jonathan-is-working/agent-skills`](skills/) | `project-skill-curator`, `public-ready`, `github-publish`, `editorial-animated-beamer`, `slide-design`, `beamer-presentation`, `latex-report`, `rapport-fr`, `bon-francais`, `anti-ai-slop`, `no-ai-slop` |
| [`JuliusBrussee/caveman`](https://github.com/JuliusBrussee/caveman) | `caveman`, `caveman-commit`, `caveman-compress`, `caveman-help`, `caveman-review`, `compress` |
| [`vercel-labs/agent-skills`](https://github.com/vercel-labs/agent-skills) | `vercel-react-best-practices`, `web-design-guidelines` |
| [`vercel-labs/agent-browser`](https://github.com/vercel-labs/agent-browser) | `agent-browser` |
| [`vercel-labs/skills`](https://github.com/vercel-labs/skills) | `find-skills` |
| [`anthropics/skills`](https://github.com/anthropics/skills) | `frontend-design` |
| [`mattpocock/skills`](https://github.com/mattpocock/skills) | `grill-me`, `zoom-out` |
| [`shadcn/improve`](https://github.com/shadcn/improve) | `improve` |
| [`github/awesome-copilot`](https://github.com/github/awesome-copilot) | `git-commit` |
| [`aradotso/trending-skills`](https://github.com/aradotso/trending-skills) | `understand-anything-knowledge-graph` |
| [`gvsrusa/teardown`](https://github.com/gvsrusa/teardown) | `teardown` |

---

## 🚀 Quick Start

**Prerequisites:** An `agentskills.io`-compatible agent, Python 3.10+ (stdlib only), and Node.js (`npx`) for installing third-party global skills.

```sh
# Install only project-skill-curator
npx skills add jonathan-is-working/agent-skills --skill project-skill-curator

# Or bootstrap the entire global stack (authored + third-party)
git clone https://github.com/jonathan-is-working/agent-skills.git
cd agent-skills
bash scripts/install_global.sh --dry-run
bash scripts/install_global.sh
```

---

## ⌨️ Commands

| Command | Description |
| :--- | :--- |
| `bash scripts/install_global.sh [--dry-run] [--only own\|third-party]` | Install the full global skill stack from `global-skills.tsv` |
| `python3 skills/project-skill-curator/scripts/vault.py search --query "<terms>"` | Search the local audited skill vault |
| `python3 skills/project-skill-curator/scripts/vault.py install --plan plan.json --dry-run` | Validate a selection plan without copying |
| `python3 skills/project-skill-curator/scripts/vault.py install --plan plan.json --apply` | Copy justified skills with provenance |
| `python3 scripts/validate_skills.py` | Validate all authored skills against the `agentskills.io` spec |
| `python3 -m unittest discover -s tests -v` | Run repository unit tests |

---

## 🤝 Contributing

Issues and pull requests are welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) for local verification and authoring rules.

---

## 📜 License

Authored skills and scripts are dual-licensed under [MIT](LICENSE-MIT) or [Apache-2.0](LICENSE-APACHE), at your option (except `anti-ai-slop`, MIT). Third-party skills referenced in `global-skills.tsv` remain under their respective upstream licenses.

<div align="center">
  <sub>Zero bloat. Evidence-backed skills only.</sub>
</div>
