#!/usr/bin/env python3
"""Check a README for broken basics and generic template text.

Errors are facts to fix: broken local links and leftover placeholders.
Warnings are questions: a section that seems to be missing, or text that is often filler.
Exit status is 1 when there is an error, or a warning with --strict.
"""
from __future__ import annotations

import argparse
from pathlib import Path
import re
import sys
from urllib.parse import unquote

EMOJI = re.compile("[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF]")
FILLER = re.compile(
    r"\b(?:seamless(?:ly)?|effortless(?:ly)?|blazing(?:ly)?[- ]fast|cutting[- ]edge|next[- ]generation|"
    r"state[- ]of[- ]the[- ]art|game[- ]chang(?:er|ing)|revolutioni[sz]\w*|supercharge\w*|unleash\w*|elevate\w*|"
    r"empower\w*|leverag\w+|robust|powerful|comprehensive|production[- ]ready|battle[- ]tested|"
    r"delve|showcas\w+|pivotal|meticulous(?:ly)?|(?:built|crafted|made) with (?:care|love|passion))\b", re.I)
CONTRAST = re.compile(r"\b(?:not just|not only|more than just|isn't just|is not just)\b", re.I)
PLACEHOLDER = re.compile(r"\b(?:lorem ipsum|TBD|FIXME|your-username|yourusername|your-repo)\b|\[(?:insert|add) [^\]]*\](?!\()|coming soon", re.I)
INSTALL = re.compile(r"\b(?:install\w*|get(?:ting)? started|quick ?start|set ?up|download|build)\b", re.I)
USE = re.compile(r"\b(?:us(?:e|age|ing)|examples?|quick ?start|get(?:ting)? started|commands?|how to|tutorial|run(?:ning)?)\b", re.I)
FEATURES = re.compile(r"\b(?:features|fonctionnalités)\b", re.I)
IMAGE = re.compile(r"!\[([^\]]*)\]\(\s*<?([^\s)>]+)")
HTML_IMAGE = re.compile(r"<img\b[^>]*>", re.I)
BADGE = re.compile(r"shields\.io|badge\.svg|badgen\.net|badge\.fury\.io|/badge/", re.I)


def blank(match: re.Match[str]) -> str:
    """Remove text but keep its lines, so that reported line numbers stay right."""
    return "\n" * match.group(0).count("\n")


def split_code(text: str) -> tuple[str, list[tuple[int, str, str]]]:
    """Return the prose with code blanked out, and fenced blocks as (line, language, body)."""
    prose: list[str] = []
    blocks: list[tuple[int, str, str]] = []
    fence = language = ""
    start = 0
    body: list[str] = []
    for number, line in enumerate(text.splitlines(), 1):
        mark = re.match(r"^\s*(`{3,}|~{3,})\s*([^\s`]*)", line)
        if fence:
            prose.append("")
            if mark and mark.group(1).startswith(fence) and not mark.group(2):
                blocks.append((start, language, "\n".join(body)))
                fence = ""
            else:
                body.append(line)
        elif mark:
            fence, language, start, body = mark.group(1), mark.group(2), number, []
            prose.append("")
        else:
            prose.append(line)
    if fence:
        blocks.append((start, language, "\n".join(body)))
    return "\n".join(prose), blocks


def gif_seconds(data: bytes) -> tuple[int, float]:
    """Return (frames, seconds) of a GIF by walking its blocks."""
    position = 13 + (3 * 2 ** ((data[10] & 7) + 1) if data[10] & 0x80 else 0)
    frames, hundredths = 0, 0
    while position < len(data) and data[position] != 0x3B:
        if data[position] == 0x21:
            if data[position + 1] == 0xF9:
                hundredths += int.from_bytes(data[position + 4:position + 6], "little")
            position += 2
        elif data[position] == 0x2C:
            frames += 1
            flags = data[position + 9]
            position += 11 + (3 * 2 ** ((flags & 7) + 1) if flags & 0x80 else 0)
        else:
            break
        while data[position]:
            position += data[position] + 1
        position += 1
    return frames, hundredths / 100


def check_image(name: str, file: Path) -> list[str]:
    found: list[str] = []
    size = file.stat().st_size
    if size > 4_000_000:
        found.append(f"{name}: {size / 1_000_000:.1f} MB is slow to load, aim under 2 MB")
    if size < 100_000_000 and file.suffix.lower() == ".gif":
        try:
            frames, seconds = gif_seconds(file.read_bytes())
        except IndexError:
            return [*found, f"{name}: the GIF looks damaged"]
        if frames > 1 and seconds > 20:
            found.append(f"{name}: {seconds:.0f} s is long for a loop, show one short story or link a video")
    return found


def check(path: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    text = path.read_text(encoding="utf-8")
    prose, blocks = split_code(text)
    prose = re.sub(r"<!--.*?-->", blank, prose, flags=re.S)
    lines = prose.splitlines()

    headings: list[tuple[int, int, str]] = []
    for number, line in enumerate(lines, 1):
        found = re.match(r"^\s*(#{1,6})\s+(.*?)\s*#*$", line)
        html = re.search(r"<h([1-6])\b[^>]*>(.*?)(?:</h|$)", line, re.I)
        if found:
            headings.append((number, len(found.group(1)), found.group(2)))
        elif html:
            headings.append((number, int(html.group(1)), html.group(2)))
        elif re.match(r"^(?:=+|-{2,})\s*$", line) and number > 1 and lines[number - 2].strip():
            headings.append((number - 1, 1 if line.startswith("=") else 2, lines[number - 2].strip()))

    if not any(level == 1 for _, level, _ in headings):
        warnings.append("no top-level title found")
    titles = [title for _, level, title in headings if level > 1]
    if not any(INSTALL.search(title) for title in titles):
        warnings.append("no heading about installing or starting: can a reader find it?")
    # A specific heading such as "Make your first theme" is fine when a command follows it.
    shown = any(
        not INSTALL.search(title) and any(number < start < end for start, _, _ in blocks)
        for (number, level, title), end in zip(headings, [n for n, _, _ in headings[1:]] + [len(lines) + 1])
        if level > 1
    )
    if not shown and not any(USE.search(title) for title in titles):
        warnings.append("no heading about using it: can a reader find the first example?")
    if len(text.splitlines()) > 100:
        warnings.append(f"{len(text.splitlines())} lines: could the details move to docs/?")
    if not blocks:
        warnings.append("no code block: is there really nothing to run or copy?")

    decorated = [number for number, _, title in headings if EMOJI.search(title)]
    if len(decorated) > 1:
        warnings.append(f"emoji in {len(decorated)} headings (first at line {decorated[0]})")

    badges = [url for _, url in IMAGE.findall(prose) if BADGE.search(url)]
    badges += [tag for tag in HTML_IMAGE.findall(prose) if BADGE.search(tag)]
    if len(badges) > 3:
        warnings.append(f"{len(badges)} badges: keep those that show live, useful information")

    for (number, level, title), end in zip(headings, [n for n, _, _ in headings[1:]] + [len(lines) + 1]):
        items = [line for line in lines[number:end - 1] if re.match(r"^[-*+]\s+\S", line)]
        if level > 1 and FEATURES.search(title) and len(items) > 4:
            warnings.append(f"{len(items)} features: keep the three or four that make someone try it")
        if level > 1 and FEATURES.search(title):
            for item in items:
                words = len(re.sub(r"[*`#]|\]\([^)]*\)", " ", item).split()) - 1
                if words > 22:
                    warnings.append(f"feature of {words} words: one short line sells better: {item[:50]}")
                if len(re.findall(r"`[^`]+`", item)) > 1:
                    warnings.append(f"feature with several code terms: say what the reader gets: {item[:50]}")

    for number, line in enumerate(lines, 1):
        plain = re.sub(r"`[^`]*`|\]\([^)]*\)|<[^>]*>", " ", line)
        for word in FILLER.findall(plain):
            warnings.append(f"line {number}: '{word}' - state the behavior instead")
        if CONTRAST.search(plain):
            warnings.append(f"line {number}: 'not just X' - say what it is")
        if "\u2014" in plain:
            warnings.append(f"line {number}: em dash (house style)")
        if PLACEHOLDER.search(plain):
            errors.append(f"line {number}: placeholder text left in")

    for number, language, body in blocks:
        if not language:
            warnings.append(f"line {number}: code block without a language")
        if language in {"sh", "bash", "shell", "zsh", "console"} and re.search(r"^\s*\$ ", body, re.M):
            warnings.append(f"line {number}: '$ ' prompt breaks copy and paste")

    for alt, url in IMAGE.findall(prose):
        if not alt.strip():
            warnings.append(f"image without alt text: {url}")
    for tag in HTML_IMAGE.findall(prose):
        if not re.search(r"\balt\s*=\s*[\"'][^\"']+", tag, re.I):
            warnings.append(f"image without alt text: {tag[:80]}")

    linkable = re.sub(r"`[^`\n]*`", "", prose)
    targets = re.findall(r"\]\(\s*<?([^\s)>]+)", linkable)
    targets += re.findall(r"^\s*\[[^\]]+\]:\s*<?([^\s>]+)", linkable, re.M)
    targets += re.findall(r"\b(?:href|src)\s*=\s*[\"']([^\"']+)", linkable, re.I)
    for raw in sorted(set(targets)):
        if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", raw) or raw.startswith(("#", "/")):
            continue
        target = unquote(re.split(r"[#?]", raw, maxsplit=1)[0])
        if target and not (path.parent / target).exists():
            errors.append(f"broken local link: {raw}")
        elif re.search(r"\.(?:png|gif|jpe?g|webp|svg)$", target, re.I) and (path.parent / target).is_file():
            warnings.extend(check_image(raw, path.parent / target))
    return errors, warnings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("readme", nargs="?", default="README.md", type=Path)
    parser.add_argument("--strict", action="store_true", help="also fail on warnings")
    args = parser.parse_args()
    if not args.readme.is_file():
        print(f"error: {args.readme} not found", file=sys.stderr)
        return 2
    errors, warnings = check(args.readme)
    for message in errors:
        print(f"error: {message}")
    for message in warnings:
        print(f"warning: {message}")
    print(f"{args.readme}: {len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors or (args.strict and warnings) else 0


if __name__ == "__main__":
    sys.exit(main())
