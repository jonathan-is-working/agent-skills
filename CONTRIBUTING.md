# Contributing

Thank you for contributing to `agent-skills`! Every skill in this repository follows the [Agent Skills open specification](https://agentskills.io) and community progressive-disclosure guidelines.

## Local Verification

Run these checks from a clean checkout before opening a pull request:

```sh
python3 scripts/validate_skills.py
python3 -m unittest discover -s tests -v
python3 -m py_compile scripts/validate_skills.py tests/test_skills.py \
  skills/design-md/scripts/design_md.py \
  skills/project-skill-curator/scripts/*.py \
  skills/public-ready/scripts/check_readme.py \
  skills/rapport-fr/scripts/check_integrity.py
bash -n skills/project-skill-curator/scripts/sync_vault.sh
bash -n scripts/install_global.sh
```

If you modify the Beamer starter under `skills/editorial-animated-beamer/assets/template/`, verify it in a temporary copy (never commit `build/` artifacts):

```sh
tmp="$(mktemp -d)" && cp -r skills/editorial-animated-beamer/assets/template/. "$tmp/" && make -C "$tmp" check && rm -rf "$tmp"
```

## Skill Authoring Invariants

1. **Directory & Name Match**: Each skill lives in `skills/<name>/SKILL.md` with lowercase kebab-case `name` (`<= 64` chars) matching its directory name.
2. **Frontmatter Contract**: Include required `name` and third-person/functional `description` (`<= 1024` chars, stating both *what* the skill does and *when* to trigger it), plus `license`, `compatibility` (`<= 500` chars when external CLIs are needed), and `metadata`.
3. **Progressive Disclosure**: Keep `SKILL.md` strictly under **500 lines**. Move long reference material to `references/` (1-hop links from `SKILL.md`; add a Table of Contents for files over 100 lines), deterministic checks to `scripts/`, and static templates to `assets/`.
4. **Portability & Privacy**: Zero hardcoded personal paths (`/home/...`, `/Users/...`), zero symlinks, zero escaping relative links (`../`), and zero secrets or build intermediates.
5. **Commit Hygiene**: Use lowercase imperative Conventional Commits (`type(scope): description`) without AI attribution trailers.

## Reporting Issues

Open a GitHub issue with the skill name, target agent client (Claude Code, Codex, Antigravity, Cursor), steps to reproduce, and validator output when relevant.

## License

By contributing, you agree that your contributions are licensed under the project's terms (MIT OR Apache-2.0, or MIT for skills derived from MIT-only upstreams such as `anti-ai-slop` and `design-md`).
