#!/usr/bin/env python3
"""Local skill vault retrieval and guarded copying. Relevance is judged by the agent."""
import argparse
import csv
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import sys
import tempfile
from datetime import datetime, timezone
from urllib.parse import unquote


def default_vault_path() -> Path:
    env_vault = os.environ.get('SKILL_VAULT_DIR')
    if env_vault:
        return Path(env_vault).expanduser()
    return Path.home() / '.local' / 'share' / 'skill-vault'


def require(condition, message):
    if not condition:
        raise ValueError(message)


def contained(path, root):
    return path == root or root in path.parents


def no_links(path):
    for part in [path, *path.parents]:
        require(not part.is_symlink(), f'Symlink forbidden: {part}')


def safe_relative(value):
    path = PurePosixPath(value)
    require(
        value and not path.is_absolute() and '..' not in path.parts and '\\' not in value,
        f'Unsafe relative path: {value}',
    )
    return Path(*path.parts)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def catalogue(vault):
    with (vault / 'reports/skills.csv').open(newline='', encoding='utf-8') as handle:
        rows = list(csv.DictReader(handle))
    with (vault / 'reports/adoption-decisions.csv').open(newline='', encoding='utf-8') as handle:
        decisions = {row['repository']: row for row in csv.DictReader(handle)}
    return {
        f"{r['repository']}::{r['path']}": dict(
            r,
            **{
                'id': f"{r['repository']}::{r['path']}",
                'adoption': decisions[r['repository']],
            },
        )
        for r in rows
    }


def source_path(row, vault):
    repo = row['repository']
    require(re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+', repo), 'Invalid repository name')
    root = vault / 'repos' / repo.replace('/', '__')
    path = root / safe_relative(row['path'])
    no_links(path)
    require(
        path.is_file() and contained(path.resolve(), root.resolve()),
        f'Source missing/outside repository: {path}',
    )
    return path, root


def check_tree(folder):
    """Reject unsupported nodes and relative references that would break on copy."""
    files = []
    for path in sorted(folder.rglob('*')):
        require(not path.is_symlink(), f'Symlink in source: {path}')
        require(path.is_dir() or path.is_file(), f'Unsupported source node: {path}')
        if path.is_file():
            files.append(path)
    require(files, 'Empty source')
    for path in files:
        if path.suffix.lower() not in {'.md', '.mdx'}:
            continue
        text = path.read_text(encoding='utf-8', errors='replace')
        refs = re.findall(r'\]\(<?([^\s)>]+)', text)
        refs += re.findall(r'^\s*\[[^\]]+\]:\s*<?([^\s>]+)', text, re.M)
        refs += re.findall(r'`([^`\n]*\.\./[^`\n]*)`', text)
        for raw in refs:
            if re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:', raw) or raw.startswith(('#', '//')):
                continue
            ref = unquote(raw.split('#', 1)[0].split('?', 1)[0])
            if not ref:
                continue
            require(not ref.startswith(('/', '~', '$')), f'Non-portable reference in {path}: {raw}')
            target = path.parent / ref
            require(
                contained(target.resolve(), folder.resolve()),
                f'Reference escapes skill folder in {path}: {raw}',
            )
            require(target.exists(), f'Missing relative reference in {path}: {raw}')
    return {str(p.relative_to(folder)): sha(p) for p in files}


def search(args):
    rows = catalogue(args.vault)
    terms = re.findall(r'[\w-]+', args.query.lower())
    require(terms, 'Provide search terms grounded in the project')
    results = []
    for row in rows.values():
        if row['fixture_or_example'].lower() == 'true':
            continue
        description = row['description']
        path, _ = source_path(row, args.vault)
        if description.strip() in {'', '>', '|', '>-', '|-'}:
            description = path.read_text(encoding='utf-8', errors='replace')[:3500]
        text = f"{row['name']} {row['repository']} {description}".lower()
        matches = [t for t in terms if t in text]
        if matches:
            results.append(
                {
                    'id': row['id'],
                    'name': row['name'],
                    'description': description[:1600],
                    'source': str(path),
                    'sha256': sha(path),
                    'priority': row['adoption']['catalogue_priority'],
                    'decision': row['adoption']['decision'],
                    'matched_terms': matches,
                }
            )
    results.sort(key=lambda r: (-len(r['matched_terms']), r['id']))
    print(
        json.dumps(
            {
                'notice': 'Retrieval only; keyword matches and priorities do not establish relevance.',
                'total': len(results),
                'candidates': results[: args.limit],
            },
            ensure_ascii=False,
            indent=2,
        )
    )


def install(args):
    plan = json.loads(args.plan.read_text(encoding='utf-8'))
    require(
        isinstance(plan.get('project'), str) and Path(plan['project']).is_absolute(),
        'Plan project must be absolute',
    )
    project = Path(plan['project'])
    no_links(project)
    project = project.resolve()
    require(
        project.is_dir() and project != Path.home().resolve() and project != Path('/'),
        'Choose a concrete project folder',
    )
    dest_rel = plan.get('destination', '.agents/skills')
    require(
        dest_rel in {'.agents/skills', '.claude/skills', '.codex/skills'},
        'Unsupported project skill destination',
    )
    destination = project / dest_rel
    no_links(destination)
    selections = plan.get('selections')
    require(isinstance(selections, list), 'selections must be a list')
    require(len(selections) <= args.max_skills, f'Limit is {args.max_skills} skills per pass')
    if not selections:
        print(json.dumps({'status': 'nothing-to-copy', 'project': str(project)}))
        return
    rows = catalogue(args.vault)
    existing_hashes = set()
    for relative in ('.agents/skills', '.codex/skills', '.claude/skills'):
        existing = project / relative
        no_links(existing)
        if existing.exists():
            for file in existing.rglob('SKILL.md'):
                no_links(file)
                existing_hashes.add(sha(file))
    prepared, names, selected_hashes = [], set(), set()
    for selection in selections:
        for key in ('task', 'fit', 'gain', 'readiness', 'rejected_alternatives'):
            require(
                isinstance(selection.get(key), str) and len(selection[key].strip()) >= 12,
                f'Missing substantive {key} justification',
            )
        evidence = selection.get('evidence')
        require(
            isinstance(evidence, list) and evidence,
            'At least one concrete project evidence file is required',
        )
        for value in evidence:
            file = project / safe_relative(value)
            no_links(file)
            require(
                file.is_file() and contained(file.resolve(), project),
                f'Evidence missing/outside project: {value}',
            )
        require(selection.get('id') in rows, f"Unknown catalogue entry: {selection.get('id')}")
        row = rows[selection['id']]
        require(row['fixture_or_example'].lower() != 'true', 'Fixtures/examples cannot be installed')
        source, repo = source_path(row, args.vault)
        require(
            source.parent != repo,
            'Repository-root skill needs explicit packaging review; copying the repository is not supported',
        )
        digest = sha(source)
        require(selection.get('sha256') == digest, 'Source changed or plan lacks current SKILL.md sha256')
        require(
            digest not in existing_hashes and digest not in selected_hashes,
            'Identical SKILL.md already available or selected',
        )
        selected_hashes.add(digest)
        name = source.parent.name
        require(re.fullmatch(r'[a-zA-Z0-9][a-zA-Z0-9_.-]{0,100}', name), f'Unsafe destination name: {name}')
        require(name not in names and not (destination / name).exists(), f'Destination collision: {name}')
        names.add(name)
        hashes = check_tree(source.parent)
        require(
            not any(Path(value).name == 'SKILL.md' and value != 'SKILL.md' for value in hashes),
            'Nested skills require individual selection; bulk copying is refused',
        )
        # Preserve upstream root licensing without importing unrelated repository resources.
        licenses = []
        for pattern in ('LICENSE*', 'LICENCE*', 'COPYING*', 'NOTICE*'):
            for license_file in sorted(repo.glob(pattern)):
                no_links(license_file)
                if license_file.is_file():
                    licenses.append(license_file)
        require(
            not (source.parent / '.curator-provenance').exists(),
            'Reserved .curator-provenance source folder',
        )
        prepared.append(
            {
                'source': source.parent,
                'name': name,
                'files': hashes,
                'licenses': licenses,
                'selection': selection,
                'commit': row['adoption']['commit'],
            }
        )
    lock = destination / '.project-skill-curator.json'
    no_links(lock)
    old_records = json.loads(lock.read_text(encoding='utf-8')) if lock.exists() else {'installations': []}
    require(isinstance(old_records.get('installations'), list), 'Invalid existing provenance manifest')
    summary = {
        'status': 'dry-run' if not args.apply else 'copied',
        'project': str(project),
        'destination': str(destination),
        'skills': [
            {'id': p['selection']['id'], 'name': p['name'], 'files': len(p['files'])}
            for p in prepared
        ],
    }
    if args.apply:
        destination.mkdir(parents=True, exist_ok=True)
        created = []
        try:
            with tempfile.TemporaryDirectory(prefix='.curator-stage-', dir=destination) as temporary:
                stage = Path(temporary)
                records = []
                for item in prepared:
                    staged = stage / item['name']
                    shutil.copytree(item['source'], staged)
                    require(check_tree(staged) == item['files'], 'Copy verification failed')
                    provenance = staged / '.curator-provenance'
                    provenance.mkdir()
                    for license_file in item['licenses']:
                        shutil.copy2(license_file, provenance / license_file.name)
                    records.append(
                        {
                            'installed_at': datetime.now(timezone.utc).isoformat(),
                            'directory': item['name'],
                            'catalogue_commit': item['commit'],
                            'source': str(item['source']),
                            'files': item['files'],
                            'justification': item['selection'],
                        }
                    )
                for item in prepared:
                    target = destination / item['name']
                    require(not target.exists(), f'Destination changed: {target}')
                    (stage / item['name']).rename(target)
                    created.append(target)
                record_file = stage / 'manifest.json'
                record_file.write_text(
                    json.dumps(
                        {'installations': old_records['installations'] + records},
                        ensure_ascii=False,
                        indent=2,
                    )
                    + '\n',
                    encoding='utf-8',
                )
                os.replace(record_file, lock)
        except Exception:
            for created_path in reversed(created):
                shutil.rmtree(created_path)
            raise
    print(json.dumps(summary, ensure_ascii=False, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--vault', type=Path, default=default_vault_path())
    commands = parser.add_subparsers(dest='command', required=True)
    query = commands.add_parser('search')
    query.add_argument('--query', required=True)
    query.add_argument('--limit', type=int, default=15)
    action = commands.add_parser('install')
    action.add_argument('--plan', type=Path, required=True)
    mode = action.add_mutually_exclusive_group()
    mode.add_argument('--dry-run', action='store_true')
    mode.add_argument('--apply', action='store_true')
    action.add_argument('--max-skills', type=int, default=3)
    args = parser.parse_args()
    args.vault = args.vault.expanduser()
    require(args.vault.is_dir(), f'Vault missing: {args.vault}')
    no_links(args.vault)
    if args.command == 'search':
        require(1 <= args.limit <= 50, 'Limit must be 1..50')
        search(args)
    else:
        require(1 <= args.max_skills <= 20, 'max-skills must be 1..20')
        install(args)


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, KeyError, TypeError, json.JSONDecodeError) as error:
        print(f'ERROR: {error}', file=sys.stderr)
        sys.exit(1)
