#!/usr/bin/env python3
"""Render local skill vault audit reports and adoption decisions without executing cloned code."""
import argparse
import csv
import hashlib
import json
import os
import platform
import re
import shutil
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
DEFAULT_MANIFEST = SKILL_DIR / 'assets' / 'starter-repos.tsv'
DEFAULT_VAULT = Path(os.environ.get('SKILL_VAULT_DIR', str(Path.home() / '.local' / 'share' / 'skill-vault'))).expanduser()


def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.rstrip() + '\n', encoding='utf-8')


def rel_link(target, base_dir, label=None):
    rel = os.path.relpath(target, base_dir).replace(os.sep, '/')
    return f'[{label or target.name}]({rel})'


def esc(value):
    return str(value).replace('|', '\\|').replace('\n', ' ')


def slugify_category(raw):
    cleaned = re.sub(r'[^a-z0-9]+', '-', raw.lower()).strip('-')
    return cleaned or 'uncategorized'


def license_label(repo):
    evidence = repo['license_evidence']
    root = [x for x in evidence if '/' not in x['path']]
    if not root:
        return 'Per-skill' if evidence else 'Unestablished: no license file detected'
    text = root[0]['excerpt']
    if 'MIT License' in text or 'The MIT License' in text:
        return 'MIT'
    if 'Apache License' in text:
        return 'Apache-2.0 (check notices)'
    if 'Attribution 4.0' in text:
        return 'CC BY 4.0'
    if 'CC0 1.0' in text:
        return 'CC0 1.0'
    return 'Custom terms: read ' + root[0]['path']


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--manifest', type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument('--vault', type=Path, default=DEFAULT_VAULT)
    args = parser.parse_args()

    vault = args.vault.expanduser()
    reports = vault / 'reports'

    repos = json.loads((reports / 'repository-inventory.json').read_text(encoding='utf-8'))
    with (reports / 'skills.csv').open(encoding='utf-8') as handle:
        skills = list(csv.DictReader(handle))
    with (reports / 'static-findings.csv').open(encoding='utf-8') as handle:
        findings = list(csv.DictReader(handle))
    summary = json.loads((reports / 'static-scan-summary.json').read_text(encoding='utf-8'))

    byrepo = defaultdict(list)
    frepo = defaultdict(list)
    for s in skills:
        byrepo[s['repository']].append(s)
    for f in findings:
        frepo[f['repository']].append(f)

    date = datetime.now(timezone.utc).isoformat()
    preferred = {
        'phuryn/pm-skills', 'agentdynarq/founder-skills', 'addyosmani/agent-skills',
        'vercel-labs/agent-skills', 'vercel-labs/agent-browser', 'addyosmani/web-quality-skills',
        'supabase/agent-skills', 'coreyhaines31/marketingskills', 'remotion-dev/skills',
    }
    integration = {
        'pbakaus/impeccable', 'phuryn/product-engineering', 'cloudflare/security-audit-skill',
        'expo/skills', 'callstackincubator/agent-skills', 'getsentry/sentry-for-ai',
        'Vincentwei1021/video-shotcraft', 'Vincentwei1021/video-talkcraft',
        'jerelvelarde/demo-skills', 'Rieranthony/product-film-skill',
        'ianktoo/hackathon-skill', 'NVIDIA/SkillSpector',
    }
    alternatives = {
        'obra/superpowers', 'garrytan/gstack', 'Jakeschincariol/founder-skill',
        'heydamir/unslop', 'Leonxlnx/taste-skill', 'nextlevelbuilder/ui-ux-pro-max-skill',
    }

    decisions = []
    for repo in repos:
        slug = repo['repository']
        if slug in preferred:
            decision = 'PROJECT_CANDIDATE'
            reason = 'Targeted per-mission selection; verify skill and resources before copying.'
        elif slug in integration:
            decision = 'REVIEW_INTEGRATION'
            reason = 'Tools, scripts, plugins, or broader scope require review before activation.'
        elif slug in alternatives:
            decision = 'ALTERNATIVE'
            reason = 'Overlaps another router or visual director; avoid stacking duplicates.'
        elif not repo['skills']:
            decision = 'REFERENCE'
            reason = 'Guide or resource repo without SKILL.md.'
        elif repo['priority'] == 'C':
            decision = 'EXPLORE'
            reason = 'Keep in library; specialized or exploratory scope.'
        else:
            decision = 'ON_DEMAND'
            reason = 'Stack-specific or supporting skill; consult when concrete need arises.'
        decisions.append(
            {
                'repository': slug,
                'catalogue_priority': repo['priority'],
                'category': repo['category'],
                'decision': decision,
                'reason': reason,
                'commit': repo['commit'],
            }
        )

    with (reports / 'adoption-decisions.csv').open('w', newline='', encoding='utf-8') as handle:
        if decisions:
            writer = csv.DictWriter(handle, fieldnames=list(decisions[0]))
            writer.writeheader()
            writer.writerows(decisions)

    decision_map = {d['repository']: d for d in decisions}
    catalogue = [
        '# Local Skill Vault Catalogue',
        f'\nGenerated on {date}. Host: {platform.system()} {platform.machine()}. **{summary["cloned"]}/{len(repos)} repositories cloned, {len(skills)} SKILL.md files inventoried.** Fixtures, examples, and multi-agent mirrors remain listed; this is not a count of unique installable skills.',
        '\nClones live under `repos/`. `by-category/` and `by-priority/` are relative symlink views. Priorities A/B/C come from the manifest and are not safety verdicts. No skill is activated automatically. [Adoption decisions CSV](adoption-decisions.csv).',
        '\n| Category | Priority | Repository | SKILL.md | License | Decision | Report |\n|---|---|---|---:|---|---|---|',
    ]
    provenance = [
        '# Provenance & Versions',
        f'\nUTC timestamp: {date}. Manifest: `{args.manifest.name}`.',
        '\nRepositories are shallow-cloned (`--depth 1`, `--no-recurse-submodules`, `core.hooksPath=/dev/null`). No cloned code is executed.',
        '\n| Repository | Origin | Commit SHA | License |\n|---|---|---|---|',
    ]

    for repo in repos:
        slug = repo['repository']
        folder = slug.replace('/', '__')
        root = vault / 'repos' / folder
        category = slugify_category(repo['category'])
        for base in [vault / 'by-category' / category, vault / 'by-priority' / repo['priority']]:
            base.mkdir(parents=True, exist_ok=True)
            target = base / folder
            desired = os.path.relpath(root, base)
            if not target.is_symlink() and not target.exists():
                target.symlink_to(desired, target_is_directory=True)
            elif target.is_symlink() and os.readlink(target) != desired:
                raise RuntimeError('Unexpected symlink ' + str(target))

        llabel = license_label(repo)
        counts = Counter(f['rule'] for f in frepo[slug])
        detail_dir = reports / 'repositories'
        detail = detail_dir / (folder + '.md')
        catalogue.append(
            f'| {esc(repo["category"])} | {repo["priority"]} | {rel_link(root, reports, slug)} | {len(repo["skills"])} | {esc(llabel)} | `{decision_map[slug]["decision"]}` | {rel_link(detail, reports, "Audit")} |'
        )
        provenance.append(
            f'| {slug} | `{repo.get("origin", "missing")}` | `{repo["commit"]}` | {esc(llabel)} |'
        )

        lines = [
            f'# {slug}',
            f'\n- Source: https://github.com/{slug}\n- Audited commit: `{repo["commit"]}`\n- Present: {repo["exists"]}\n- Category: {repo["category"]}; manifest priority: {repo["priority"]}\n- Kind: {repo["type"]}\n- Summary: {repo["description"]}\n- Detected license: **{llabel}**',
            '\n## Agent compatibility',
            '\nDetected markers: ' + (', '.join(repo['agent_markers']) or 'none') + '. Verify scripts, hooks, and host-specific tools before copying.',
        ]
        for ev in repo['compatibility_evidence'][:8]:
            lines.append(f'- {rel_link(root / ev["path"], detail_dir, ev["path"])}:{ev["line"]} — {ev["excerpt"]}')
        lines += ['\n## Candidate skills', '\nKeep the entire skill directory with its resources. Fixtures and examples are excluded from this list.']
        for s in byrepo[slug]:
            if s['fixture_or_example'] == 'False':
                lines.append(f'- `{s["name"]}`: {rel_link(root / s["path"], detail_dir, s["path"])}')
        if not repo['skills']:
            lines.append('- No `SKILL.md` found: tool, guide, or reference repository.')
        lines += [
            '\n## Commands & dependencies',
            '\nMentioned commands: ' + (', '.join('`' + c + '`' for c in repo['commands']) or 'none') + '.',
            '\nDependency manifests:',
        ]
        lines += ['- ' + rel_link(root / p, detail_dir, p) for p in repo['dependencies']] or ['- None detected.']
        lines += ['\n## Scripts, hooks, submodules']
        lines += ['- ' + rel_link(root / p, detail_dir, p) for p in repo['scripts']] or ['- No scripts detected.']
        lines += ['\nHooks:'] + (['- ' + rel_link(root / p, detail_dir, p) for p in repo['hooks']] or ['- None detected.'])
        lines += ['\nSubmodules:'] + (['- ' + rel_link(root / p, detail_dir, p) for p in repo['submodules']] or ['- None detected.'])
        lines += [
            '\n## Static scan & decision',
            '\n' + (', '.join(f'{k}: {v}' for k, v in sorted(counts.items())) or 'No rule matches') + '.',
            '\nSee `reports/static-findings.csv` for line-level matches. Static matches require manual context review.',
            f'\nCoverage: {repo["files_scanned"]} UTF-8 text files scanned; {len(repo["scan_skipped"])} files >2 MB skipped; no repository code executed.',
        ]
        write(detail, '\n'.join(lines))

    write(reports / 'SKILL_CATALOG.md', '\n'.join(catalogue))
    manifest_hash = hashlib.sha256(args.manifest.read_bytes()).hexdigest()
    provenance += [f'\n## Manifest checksum\n\n- `{args.manifest.name}` SHA-256: `{manifest_hash}`']
    write(reports / 'PROVENANCE.md', '\n'.join(provenance))
    write(
        reports / 'environment.json',
        json.dumps(
            {
                'timestamp_utc': date,
                'os': platform.system(),
                'architecture': platform.machine(),
                'commands_present': {
                    c: bool(shutil.which(c))
                    for c in ['git', 'node', 'npm', 'npx', 'python3', 'ffmpeg', 'cargo', 'docker']
                },
            },
            ensure_ascii=False,
            indent=2,
        ),
    )
    write(
        vault / 'README.md',
        '# Local Skill Vault\n\nAudited local skill library (inactive by default).\n\n'
        '- [Catalogue](reports/SKILL_CATALOG.md)\n'
        '- [Provenance](reports/PROVENANCE.md)\n'
        '- [By Category](by-category/)\n'
        '- [By Priority](by-priority/)\n'
        '- [Inventory JSON](reports/repository-inventory.json)\n'
        '- [All SKILL.md CSV](reports/skills.csv)\n'
        '- [Static Findings CSV](reports/static-findings.csv)\n',
    )
    print(f'Rendered {len(repos)} repository reports and category/priority views')


if __name__ == '__main__':
    main()
