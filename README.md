<div align="center">

# 🧩 agent-skills

**33 skills for your coding agent in one script, and 1,013 more when a project needs them.**

[![CI](https://github.com/jonathan-is-working/agent-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/jonathan-is-working/agent-skills/actions/workflows/ci.yml)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776ab)](#quick-start)
[![License: MIT or Apache-2.0](https://img.shields.io/badge/license-MIT%20%2F%20Apache--2.0-blue)](#license)

A personal collection for Claude Code, Codex and Antigravity: 33 global skills (13 authored, 20 pinned third-party),
plus a local vault indexing 1,013 more across 53 repositories.

</div>

## Features

- **A full toolkit at once** - debugging, security, writing, slides and UI skills, ready to use.
- **No surprise updates** - the install stops if a third-party source has moved.
- **Only what a project needs** - a curator picks a few vault skills instead of loading hundreds.
- **Know what you copy** - vault skills keep their license and a record of their origin.

## Quick Start

You need an [agentskills.io](https://agentskills.io)-compatible agent, Python 3.10+ (stdlib only), Git and Node.js (`npx`). This installs into your user-wide skills (`npx skills add -g`), so preview it first.

```sh
git clone https://github.com/jonathan-is-working/agent-skills.git
cd agent-skills
bash scripts/install_global.sh --dry-run
bash scripts/install_global.sh
```

Want only the curator?

```sh
npx skills add jonathan-is-working/agent-skills --skill project-skill-curator
```

[The 33 skills](docs/global-stack.md) | [The vault and curator](docs/vault.md) | [Commands](docs/commands.md)

## Contributing

Issues and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for local verification and authoring rules.

## License

Authored skills and scripts are dual-licensed under [MIT](LICENSE-MIT) or [Apache-2.0](LICENSE-APACHE), at your option (except `anti-ai-slop` and `design-md`, MIT). Third-party skills referenced in `global-skills.tsv` and `starter-repos.tsv` remain under their respective upstream licenses.
