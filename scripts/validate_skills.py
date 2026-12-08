#!/usr/bin/env python3
"""Validate all skills in skills/ against the Agent Skills (agentskills.io) spec and community best practices."""
from __future__ import annotations

import argparse
from pathlib import Path
import re
import sys
from urllib.parse import unquote

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
PERSONAL_PATH_RE = re.compile(r"(/home/[a-zA-Z0-9._-]+|/Users/[a-zA-Z0-9._-]+|C:\\\\Users\\\\[a-zA-Z0-9._-]+)")
FORBIDDEN_BUILD_EXTS = {".aux", ".fdb_latexmk", ".fls", ".log", ".nav", ".out", ".snm", ".toc", ".vrb", ".xdv", ".pdf"}
ALLOWED_TOP_LEVEL_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
MAX_NAME_LEN = 64
MAX_DESC_LEN = 1024
MAX_COMPAT_LEN = 500
MAX_SKILL_LINES = 500


def parse_frontmatter(text: str) -> tuple[dict[str, object], str]:
    """Parse the YAML frontmatter subset used by SKILL.md without external dependencies."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("Missing opening YAML frontmatter delimiter '---'")
    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        raise ValueError("Missing closing YAML frontmatter delimiter '---'")

    fm_lines = lines[1:end_idx]
    body = "\n".join(lines[end_idx + 1 :])
    data: dict[str, object] = {}
    i = 0
    while i < len(fm_lines):
        raw = fm_lines[i]
        if not raw.strip() or raw.lstrip().startswith("#"):
            i += 1
            continue
        match = re.match(r"^([a-zA-Z0-9_-]+):\s*(.*)$", raw)
        if not match:
            raise ValueError(f"Malformed frontmatter line: {raw}")
        key, rest = match.group(1), match.group(2).strip()
        if rest in {">", ">-", "|", "|-"}:
            block: list[str] = []
            i += 1
            while i < len(fm_lines) and (fm_lines[i].startswith("  ") or not fm_lines[i].strip()):
                block.append(fm_lines[i].strip())
                i += 1
            joiner = " " if rest.startswith(">") else "\n"
            data[key] = joiner.join(part for part in block if part).strip()
            continue
        if rest == "":
            mapping: dict[str, str] = {}
            i += 1
            while i < len(fm_lines) and (fm_lines[i].startswith("  ") or not fm_lines[i].strip()):
                sub = fm_lines[i].strip()
                if sub and not sub.startswith("#"):
                    sub_match = re.match(r"^([a-zA-Z0-9_-]+):\s*(.*)$", sub)
                    if not sub_match:
                        raise ValueError(f"Malformed nested mapping line under '{key}': {sub}")
                    mapping[sub_match.group(1)] = sub_match.group(2).strip().strip("\"'")
                i += 1
            data[key] = mapping
            continue
        data[key] = rest.strip("\"'")
        i += 1
    return data, body


def contained(path: Path, root: Path) -> bool:
    return path == root or root in path.parents


def check_markdown_links(md_path: Path, skill_dir: Path, errors: list[str]) -> None:
    text = md_path.read_text(encoding="utf-8")
    # Strip fenced code blocks before scanning links so code examples do not trigger false positives.
    cleaned = re.sub(r"```.*?```", "", text, flags=re.S)
    refs = re.findall(r"\]\(<?([^\s)>]+)", cleaned)
    refs += re.findall(r"^\s*\[[^\]]+\]:\s*<?([^\s>]+)", cleaned, re.M)
    for raw in refs:
        if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", raw) or raw.startswith(("#", "//")):
            continue
        ref = unquote(raw.split("#", 1)[0].split("?", 1)[0])
        if not ref:
            continue
        if ref.startswith(("/", "~", "$")):
            errors.append(f"{md_path}: non-portable link '{raw}'")
            continue
        target = (md_path.parent / ref).resolve()
        if not contained(target, skill_dir.resolve()):
            errors.append(f"{md_path}: relative link escapes skill folder '{raw}'")
        elif not target.exists():
            errors.append(f"{md_path}: broken relative link '{raw}'")


def validate_skill_dir(skill_dir: Path) -> list[str]:
    errors: list[str] = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return [f"{skill_dir}: missing SKILL.md"]

    # Check tree hygiene (no symlinks, no personal paths, no stray build artifacts)
    for item in sorted(skill_dir.rglob("*")):
        if "__pycache__" in item.parts or item.suffix.lower() in {".pyc", ".pyo"}:
            continue
        if item.is_symlink():
            errors.append(f"{item}: symlinks are forbidden inside skills")
            continue
        if item.is_dir() and item.name == "build":
            errors.append(f"{item}: build directory must not be committed")
            continue
        if item.is_file():
            if item.suffix.lower() in FORBIDDEN_BUILD_EXTS:
                errors.append(f"{item}: build artifact must not be committed")
            if item.suffix.lower() in {".md", ".py", ".sh", ".yaml", ".yml", ".tex", ".sty", ".tsv"}:
                content = item.read_text(encoding="utf-8", errors="replace")
                for m in PERSONAL_PATH_RE.finditer(content):
                    # Allow generic documentation placeholder /home/<user> or /home/...
                    matched = m.group(0)
                    if matched in {"/home/user", "/Users/user", "/home/..."}:
                        continue
                    errors.append(f"{item}: personal home path detected ({matched})")

    raw_text = skill_md.read_text(encoding="utf-8")
    total_lines = len(raw_text.splitlines())
    if total_lines >= MAX_SKILL_LINES:
        errors.append(f"{skill_md}: {total_lines} lines (must be strictly < {MAX_SKILL_LINES} lines)")

    try:
        fm, body = parse_frontmatter(raw_text)
    except ValueError as exc:
        return errors + [f"{skill_md}: {exc}"]

    unknown_keys = set(fm) - ALLOWED_TOP_LEVEL_KEYS
    if unknown_keys:
        errors.append(f"{skill_md}: non-standard frontmatter keys: {sorted(unknown_keys)}")

    name = fm.get("name")
    if not isinstance(name, str) or not name:
        errors.append(f"{skill_md}: missing required 'name'")
    else:
        if len(name) > MAX_NAME_LEN:
            errors.append(f"{skill_md}: 'name' exceeds {MAX_NAME_LEN} chars")
        if not NAME_RE.fullmatch(name):
            errors.append(f"{skill_md}: 'name' must be lowercase kebab-case ({name!r})")
        if name != skill_dir.name:
            errors.append(f"{skill_md}: 'name' ({name!r}) must match directory name ({skill_dir.name!r})")

    desc = fm.get("description")
    if not isinstance(desc, str) or not desc.strip():
        errors.append(f"{skill_md}: missing required 'description'")
    else:
        if len(desc) > MAX_DESC_LEN:
            errors.append(f"{skill_md}: 'description' exceeds {MAX_DESC_LEN} chars ({len(desc)})")
        if len(desc) < 40:
            errors.append(f"{skill_md}: 'description' is too short/vague ({len(desc)} chars)")

    compat = fm.get("compatibility")
    if compat is not None:
        if not isinstance(compat, str) or len(compat) > MAX_COMPAT_LEN:
            errors.append(f"{skill_md}: 'compatibility' must be a string <= {MAX_COMPAT_LEN} chars")

    if not body.strip():
        errors.append(f"{skill_md}: empty Markdown body")

    check_markdown_links(skill_md, skill_dir, errors)

    refs_dir = skill_dir / "references"
    if refs_dir.is_dir():
        for ref_md in sorted(refs_dir.glob("*.md")):
            check_markdown_links(ref_md, skill_dir, errors)
            ref_text = ref_md.read_text(encoding="utf-8")
            ref_lines = ref_text.splitlines()
            if len(ref_lines) > 100:
                has_toc = bool(re.search(r"^##\s+(Table of Contents|Contents)\b", ref_text, re.M | re.I))
                if not has_toc:
                    errors.append(f"{ref_md}: reference file > 100 lines ({len(ref_lines)}) must include a Table of Contents")

    return errors


def validate_root(skills_root: Path) -> tuple[int, list[str]]:
    if not skills_root.is_dir():
        return 0, [f"Skills directory not found: {skills_root}"]
    skill_dirs = sorted(p for p in skills_root.iterdir() if p.is_dir() and not p.name.startswith("."))
    all_errors: list[str] = []
    for d in skill_dirs:
        all_errors.extend(validate_skill_dir(d))
    return len(skill_dirs), all_errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--skills-dir",
        type=Path,
        default=Path(__file__).resolve().parent.parent / "skills",
        help="Path to the skills/ directory (default: repo skills/)",
    )
    args = parser.parse_args()
    count, errors = validate_root(args.skills_dir)
    if errors:
        print(f"FAIL: {len(errors)} issue(s) found across {count} skill(s):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1
    print(f"OK: {count} skill(s) validated against Agent Skills specification and best practices.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
