<div align="center">

# 🧩 agent-skills

**Audited, evidence-gated skill curation for AI coding agents.**
_Powered by [`project-skill-curator`](skills/project-skill-curator/SKILL.md) — built for Claude Code, Codex, Antigravity, and `agentskills.io`-compatible agents._

[![CI](https://img.shields.io/github/actions/workflow/status/jonathan-is-working/agent-skills/ci.yml?branch=main&style=for-the-badge&logo=githubactions&logoColor=white&label=CI)](https://github.com/jonathan-is-working/agent-skills/actions/workflows/ci.yml)
[![Agent Skills](https://img.shields.io/badge/Agent_Skills-spec_compliant-6548F5?style=for-the-badge)](https://agentskills.io)
[![License](https://img.shields.io/badge/License-MIT%20%2F%20Apache--2.0-blue?style=for-the-badge)](#-license)

<p align="center">
  <a href="#-project-skill-curator">Skill Curator</a> •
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

## 🚀 Quick Start

**Prerequisites:** An `agentskills.io`-compatible agent and Python 3.10+ (stdlib only).

```sh
npx skills add jonathan-is-working/agent-skills --skill project-skill-curator
```

All bundled skills live under [`skills/`](skills/) and can also be installed individually with `npx skills add jonathan-is-working/agent-skills`.

---

## ⌨️ Commands

| Command | Description |
| :--- | :--- |
| `python3 skills/project-skill-curator/scripts/vault.py search --query "<terms>"` | Search the local audited skill vault |
| `python3 skills/project-skill-curator/scripts/vault.py install --plan plan.json --dry-run` | Validate a selection plan without copying |
| `python3 skills/project-skill-curator/scripts/vault.py install --plan plan.json --apply` | Copy justified skills with provenance |
| `python3 scripts/validate_skills.py` | Validate all skills against the `agentskills.io` spec |
| `python3 -m unittest discover -s tests -v` | Run repository unit tests |

---

## 🤝 Contributing

Issues and pull requests are welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) for local verification and authoring rules.

---

## 📜 License

Dual-licensed under [MIT](LICENSE-MIT) or [Apache-2.0](LICENSE-APACHE), at your option.

<div align="center">
  <sub>Zero bloat. Evidence-backed skills only.</sub>
</div>
