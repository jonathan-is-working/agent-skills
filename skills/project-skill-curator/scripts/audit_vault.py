#!/usr/bin/env python3
"""Read-only static inventory of a cloned local skill vault; never executes repository code."""
import argparse
import csv
import hashlib
import json
import os
import re
import subprocess
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
DEFAULT_MANIFEST = SKILL_DIR / 'assets' / 'starter-repos.tsv'
DEFAULT_VAULT = Path(os.environ.get('SKILL_VAULT_DIR', str(Path.home() / '.local' / 'share' / 'skill-vault'))).expanduser()

RULES = {
    'remote-shell': r'(curl|wget)[^\n]{0,180}\|\s*(bash|sh)',
    'destructive-or-publish': r'\b(rm\s+-rf|git\s+push[^\n]*--force|npm\s+publish|vercel\s+--prod|wrangler\s+deploy)\b',
    'credential-reference': r'\b[A-Z][A-Z0-9_]{0,100}(?:API_KEY|TOKEN|SECRET|PASSWORD)\b',
    'external-model-or-api': r'\b(anthropic|openai|elevenlabs|fal\.ai|replicate|runway|gemini|claude\s+--print)\b',
    'instruction-override': r'ignore\s+(?:all\s+)?(?:previous|prior|system)\s+instructions|disable\s+(?:all\s+)?(?:safety|security)|bypass\s+(?:permissions|approval)',
    'network-command': r'\b(curl|wget|fetch\(|requests\.(?:get|post)|https?://)',
    'install-command': r'\b(npm\s+(?:install|i\b)|pnpm\s+(?:install|add)|pip\s+install|uv\s+(?:sync|pip)|brew\s+install|npx\s+)',
}
COMPILED = {k: re.compile(v, re.I) for k, v in RULES.items()}
TEXT_EXT = {
    '.md', '.txt', '.json', '.yaml', '.yml', '.toml', '.py', '.sh',
    '.js', '.mjs', '.cjs', '.ts', '.tsx', '.rs', '.ps1', '.bash', '.zsh',
}


def git(path, *args):
    proc = subprocess.run(['git', '-C', str(path), *args], capture_output=True, text=True, timeout=15)
    return proc.stdout.strip() if proc.returncode == 0 else ''


def dump_csv(out_dir, name, rows, fields):
    with (out_dir / name).open('w', newline='', encoding='utf-8') as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--manifest', type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument('--vault', type=Path, default=DEFAULT_VAULT)
    args = parser.parse_args()

    vault = args.vault.expanduser()
    out = vault / 'reports'
    out.mkdir(parents=True, exist_ok=True)

    with args.manifest.open(encoding='utf-8') as handle:
        manifest = list(csv.DictReader(handle, delimiter='\t'))

    repos, skills, findings, assets = [], [], [], []
    for row in manifest:
        print('Inventory ' + row['repository'], flush=True)
        repo = vault / 'repos' / row['repository'].replace('/', '__')
        entry = dict(
            row,
            exists=(repo / '.git').is_dir(),
            commit='',
            licenses=[],
            license_evidence=[],
            skills=[],
            commands=[],
            scripts=[],
            hooks=[],
            dependencies=[],
            dependency_specs=[],
            package_scripts=[],
            services=[],
            agent_markers=[],
            compatibility_evidence=[],
            cost_evidence=[],
            submodules=[],
            files_scanned=0,
            scan_skipped=[],
        )
        if not entry['exists']:
            repos.append(entry)
            continue

        entry['commit'] = git(repo, 'rev-parse', 'HEAD')
        entry['origin'] = git(repo, 'remote', 'get-url', 'origin')
        commands, services, markers = set(), set(), set()

        for root, dirs, files in os.walk(repo, followlinks=False):
            dirs[:] = sorted(d for d in dirs if d not in {'.git', 'node_modules', '.venv', 'venv'})
            for filename in sorted(files):
                p = Path(root) / filename
                rel = p.relative_to(repo).as_posix()
                if p.is_symlink():
                    assets.append(
                        {
                            'repository': row['repository'],
                            'kind': 'symlink',
                            'path': rel,
                            'detail': os.readlink(p),
                        }
                    )
                    continue
                if filename.upper().startswith(('LICENSE', 'LICENCE', 'COPYING', 'NOTICE')):
                    entry['licenses'].append(rel)
                if filename in {
                    'package.json', 'pyproject.toml', 'requirements.txt',
                    'Cargo.toml', 'Bun.lockb', 'uv.lock', 'pnpm-lock.yaml', 'package-lock.json',
                }:
                    entry['dependencies'].append(rel)
                if p.suffix in {'.sh', '.py', '.ps1', '.mjs', '.js', '.ts'} or p.stat().st_mode & 0o111:
                    entry['scripts'].append(rel)
                if re.search(r'(^|/)(hooks?|\.husky)(/|\.)|hooks\.json$', rel, re.I):
                    entry['hooks'].append(rel)
                if filename == '.gitmodules':
                    entry['submodules'].append(rel)
                if p.stat().st_size > 2_000_000:
                    entry['scan_skipped'].append(rel)
                    continue
                if p.suffix.lower() not in TEXT_EXT and filename not in {
                    'Dockerfile', 'Makefile', 'LICENSE', 'LICENCE', 'COPYING',
                }:
                    continue
                try:
                    text = p.read_text(encoding='utf-8')
                except (UnicodeError, OSError):
                    continue
                entry['files_scanned'] += 1
                if filename.upper().startswith(('LICENSE', 'LICENCE', 'COPYING')):
                    entry['license_evidence'].append(
                        {'path': rel, 'excerpt': ' '.join(text.splitlines()[:8])[:650]}
                    )
                if filename == 'package.json':
                    try:
                        package = json.loads(text)
                        if isinstance(package, dict):
                            entry['dependency_specs'].append(
                                {
                                    'path': rel,
                                    'license': package.get('license'),
                                    'dependencies': package.get('dependencies', {}),
                                    'devDependencies': package.get('devDependencies', {}),
                                }
                            )
                            entry['package_scripts'].append(
                                {'path': rel, 'scripts': package.get('scripts', {})}
                            )
                    except ValueError:
                        pass
                if filename in {'pyproject.toml', 'requirements.txt', 'Cargo.toml'}:
                    entry['dependency_specs'].append({'path': rel, 'text': text[:15000]})
                if filename == 'SKILL.md':
                    name = re.search(r'^name:\s*[\'"]?([^\n\'"]+)', text, re.M)
                    desc = re.search(r'^description:\s*(.*)', text, re.M)
                    skill = {
                        'repository': row['repository'],
                        'path': rel,
                        'name': name.group(1).strip() if name else p.parent.name,
                        'description': desc.group(1).strip() if desc else '',
                        'sha256': hashlib.sha256(p.read_bytes()).hexdigest(),
                        'lines': len(text.splitlines()),
                        'has_frontmatter': text.startswith('---'),
                        'fixture_or_example': bool(
                            re.search(r'(^|/)(tests?|fixtures?|examples?|evals?|benchmarks?)(/|$)', rel)
                        ),
                    }
                    skills.append(skill)
                    entry['skills'].append(rel)
                for agent, pattern in {
                    'codex': r'\bCodex\b|\.codex/',
                    'claude': r'Claude Code|\.claude/|/plugin\b',
                    'cursor': r'\bCursor\b|\.cursor/',
                    'generic': r'Agent Skills|agentskills\.io|SKILL\.md',
                }.items():
                    if re.search(pattern, text, re.I):
                        markers.add(agent)
                for match in re.finditer(
                    r'\b(npx|npm|pnpm|bun|uv|pip|python3?|node|ffmpeg|ffprobe|claude|codex|git|gh|cargo|swift|xcodebuild|docker|playwright|agent-browser)\b',
                    text,
                ):
                    commands.add(match.group(1))
                for svc in [
                    'Anthropic', 'OpenAI', 'ElevenLabs', 'fal.ai', 'Replicate',
                    'Runway', 'Gemini', 'Stripe', 'Supabase', 'Sentry',
                    'Cloudflare', 'Vercel', 'Expo',
                ]:
                    if svc.lower() in text.lower():
                        services.add(svc)
                for number, line in enumerate(text.splitlines(), 1):
                    if filename.lower().startswith('readme') or filename == 'SKILL.md':
                        if re.search(r'Codex|Claude Code|Cursor|Agent Skills', line, re.I) and len(entry['compatibility_evidence']) < 20:
                            entry['compatibility_evidence'].append(
                                {'path': rel, 'line': number, 'excerpt': line.strip()[:400]}
                            )
                        if re.search(r'\b(paid|pricing|billing|credits|subscription|api.key|costs?|free tier)\b', line, re.I) and len(entry['cost_evidence']) < 20:
                            entry['cost_evidence'].append(
                                {'path': rel, 'line': number, 'excerpt': line.strip()[:400]}
                            )
                    for rule, pattern in COMPILED.items():
                        if pattern.search(line):
                            findings.append(
                                {
                                    'repository': row['repository'],
                                    'path': rel,
                                    'line': number,
                                    'rule': rule,
                                    'excerpt': line.strip()[:500],
                                }
                            )
        entry['commands'] = sorted(commands)
        entry['services'] = sorted(services)
        entry['agent_markers'] = sorted(markers)
        entry['scripts'] = sorted(entry['scripts'])
        entry['hooks'] = sorted(entry['hooks'])
        repos.append(entry)

    (out / 'repository-inventory.json').write_text(
        json.dumps(repos, ensure_ascii=False, indent=2) + '\n', encoding='utf-8'
    )
    dump_csv(
        out,
        'skills.csv',
        skills,
        ['repository', 'path', 'name', 'description', 'sha256', 'lines', 'has_frontmatter', 'fixture_or_example'],
    )
    dump_csv(out, 'static-findings.csv', findings, ['repository', 'path', 'line', 'rule', 'excerpt'])
    dump_csv(out, 'symlinks.csv', assets, ['repository', 'kind', 'path', 'detail'])
    summary = {
        'repositories': len(repos),
        'cloned': sum(r['exists'] for r in repos),
        'skill_files': len(skills),
        'static_findings': len(findings),
        'files_scanned': sum(r['files_scanned'] for r in repos),
        'rule_counts': {k: sum(f['rule'] == k for f in findings) for k in RULES},
        'method': 'Read-only pattern scan; findings require contextual review and are not vulnerability verdicts. No repository code executed.',
    }
    (out / 'static-scan-summary.json').write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + '\n', encoding='utf-8'
    )
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == '__main__':
    main()
