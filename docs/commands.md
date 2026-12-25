# Commands

Run from the repository root.

| Command | Description |
| :--- | :--- |
| `bash scripts/install_global.sh [--dry-run] [--only own\|third-party] [--allow-unpinned]` | Install the SHA-pinned global stack from `global-skills.tsv` |
| `python3 skills/project-skill-curator/scripts/vault.py search --query "<terms>"` | Search the local audited skill vault |
| `python3 skills/project-skill-curator/scripts/vault.py install --plan plan.json --dry-run` | Validate a selection plan without copying |
| `python3 skills/project-skill-curator/scripts/vault.py install --plan plan.json --apply` | Copy justified skills with provenance |
| `python3 scripts/validate_skills.py` | Validate all authored skills against the `agentskills.io` spec |
| `python3 -m unittest discover -s tests -v` | Run repository unit tests |
