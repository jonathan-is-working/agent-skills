#!/usr/bin/env python3
"""Search, inspect, and apply vendored DESIGN.md specifications from VoltAgent/awesome-design-md."""
from __future__ import annotations

import argparse
from collections import Counter
import csv
import json
from pathlib import Path
import re
import shutil
import sys

SKILL_ROOT = Path(__file__).resolve().parent.parent
CATALOG_PATH = SKILL_ROOT / "assets" / "catalog.tsv"
DESIGN_ROOT = SKILL_ROOT / "assets" / "design-md"
SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9._-]*$")


def load_catalog(catalog_path: Path = CATALOG_PATH) -> list[dict[str, str]]:
    if not catalog_path.is_file():
        raise FileNotFoundError(f"Catalog not found: {catalog_path}")
    with catalog_path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def resolve_design_file(slug: str) -> Path:
    if not SLUG_RE.fullmatch(slug) or ".." in slug:
        raise ValueError(f"Invalid slug: {slug!r}")
    candidate = (DESIGN_ROOT / slug / "DESIGN.md").resolve()
    root_resolved = DESIGN_ROOT.resolve()
    if root_resolved not in candidate.parents:
        raise ValueError(f"Slug escapes design-md root: {slug!r}")
    if not candidate.is_file():
        raise FileNotFoundError(f"No DESIGN.md found for slug: {slug!r}")
    return candidate


def cmd_list(args: argparse.Namespace) -> int:
    rows = load_catalog()
    if args.categories:
        counts = Counter(r["category"] for r in rows)
        if args.json:
            print(json.dumps(dict(sorted(counts.items())), indent=2, ensure_ascii=False))
        else:
            for cat, count in sorted(counts.items()):
                print(f"{count:3d}  {cat}")
        return 0

    if args.category:
        needle = args.category.lower()
        rows = [r for r in rows if needle in r["category"].lower()]

    if args.json:
        print(json.dumps({"total": len(rows), "entries": rows}, indent=2, ensure_ascii=False))
    else:
        for r in rows:
            print(f"{r['slug']:24} | {r['category']:30} | {r['brand']} - {r['summary'][:90]}")
        print(f"\nTotal: {len(rows)} design system(s)")
    return 0


def cmd_search(args: argparse.Namespace) -> int:
    rows = load_catalog()
    terms = [t.lower() for t in re.split(r"\s+", args.query.strip()) if t]
    if not terms:
        print("ERROR: --query must not be empty", file=sys.stderr)
        return 2

    if args.category:
        cat_needle = args.category.lower()
        rows = [r for r in rows if cat_needle in r["category"].lower()]

    scored: list[tuple[int, dict[str, str]]] = []
    for r in rows:
        slug_l = r["slug"].lower()
        brand_l = r["brand"].lower()
        cat_l = r["category"].lower()
        summary_l = r["summary"].lower()

        score = 0
        for term in terms:
            if term == slug_l or term == brand_l:
                score += 10
            elif term in slug_l or term in brand_l:
                score += 6
            if term in cat_l:
                score += 3
            if term in summary_l:
                score += 4

        if score == 0 or args.full_text:
            design_path = SKILL_ROOT / r["path"]
            if design_path.is_file():
                body = design_path.read_text(encoding="utf-8", errors="replace").lower()
                body_hits = sum(1 for term in terms if term in body)
                if body_hits == len(terms):
                    score += 2 * body_hits
                elif body_hits > 0:
                    score += body_hits

        if score > 0:
            scored.append((score, r))

    scored.sort(key=lambda item: (-item[0], item[1]["slug"]))
    top = [r | {"score": s} for s, r in scored[: args.limit]]

    if args.json:
        print(json.dumps({"query": args.query, "total": len(scored), "results": top}, indent=2, ensure_ascii=False))
    else:
        for item in top:
            print(f"[{item['score']:2d}] {item['slug']:22} ({item['category']}) - {item['summary'][:100]}")
        print(f"\nShowing {len(top)} of {len(scored)} match(es)")
    return 0


def cmd_show(args: argparse.Namespace) -> int:
    try:
        design_path = resolve_design_file(args.slug)
    except (ValueError, FileNotFoundError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    text = design_path.read_text(encoding="utf-8")
    if args.summary:
        lines = text.splitlines()
        print("\n".join(lines[: args.lines]))
        if len(lines) > args.lines:
            print(f"\n... ({len(lines) - args.lines} more lines; omit --summary to print full file)")
    else:
        sys.stdout.write(text)
    return 0


def cmd_apply(args: argparse.Namespace) -> int:
    try:
        design_path = resolve_design_file(args.slug)
    except (ValueError, FileNotFoundError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    dest = Path(args.dest).expanduser().resolve()
    if dest.is_dir():
        dest = dest / "DESIGN.md"

    if dest.exists() and not args.force:
        print(f"ERROR: destination already exists: {dest} (pass --force to overwrite)", file=sys.stderr)
        return 1

    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(design_path, dest)
    print(f"Copied {args.slug} DESIGN.md to {dest}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    p_list = sub.add_parser("list", help="List available DESIGN.md systems or categories")
    p_list.add_argument("--category", help="Filter by category substring")
    p_list.add_argument("--categories", action="store_true", help="Show category counts only")
    p_list.add_argument("--json", action="store_true", help="Output JSON")
    p_list.set_defaults(func=cmd_list)

    p_search = sub.add_parser("search", help="Search DESIGN.md systems by keyword, aesthetic, or tokens")
    p_search.add_argument("--query", "-q", required=True, help="Search terms (e.g. 'dark editorial mono')")
    p_search.add_argument("--category", help="Optional category substring filter")
    p_search.add_argument("--limit", type=int, default=15, help="Maximum results to return (default: 15)")
    p_search.add_argument("--full-text", action="store_true", help="Always scan full DESIGN.md bodies")
    p_search.add_argument("--json", action="store_true", help="Output JSON")
    p_search.set_defaults(func=cmd_search)

    p_show = sub.add_parser("show", help="Print a brand DESIGN.md specification")
    p_show.add_argument("slug", help="Brand slug (e.g. anthropic, cursor, github, stripe)")
    p_show.add_argument("--summary", action="store_true", help="Print only the first N lines")
    p_show.add_argument("--lines", type=int, default=80, help="Lines to show with --summary (default: 80)")
    p_show.set_defaults(func=cmd_show)

    p_apply = sub.add_parser("apply", help="Copy a DESIGN.md specification into a target project")
    p_apply.add_argument("slug", help="Brand slug to copy")
    p_apply.add_argument("--dest", required=True, help="Destination file path or project directory")
    p_apply.add_argument("--force", action="store_true", help="Overwrite existing destination file")
    p_apply.set_defaults(func=cmd_apply)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
