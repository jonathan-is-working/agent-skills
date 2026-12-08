#!/usr/bin/env python3
"""Read-only integrity check and style diagnostics for French academic/technical reports.

Usage:
  check_integrity.py FILE [FILE ...]          advisory style diagnostics
  check_integrity.py --compare BEFORE AFTER   blocking integrity check + before/after diagnostics
  check_integrity.py --git FILE               blocking integrity check against Git HEAD

Exit code: 1 only when a protected invariant changes (numbers with sign, operator,
and unit, \\cite, \\ref, \\label, \\texttt, headings, or protected LaTeX/Markdown blocks).
Style metrics and markers are strictly advisory and never block.

Rhythm reference: Labbe, Labbe & Savoy (2024) compared French presidential speeches
against ChatGPT (CV 78% vs 50%, D9/D1 3.8 vs 1.9). That corpus is not technical
reports; no metric determines human vs. AI authorship.
"""
from __future__ import annotations

import collections
import pathlib
import re
import statistics
import subprocess
import sys

PROTECTED_ENVS = (
    r"lstlisting|verbatim|minted|tabularx|tabular|longtable|tikzpicture|"
    r"equation|align|gather|multline|math|displaymath"
)
WORD_RE = re.compile(r"[0-9A-Za-zÀ-ÖØ-öø-ÿŒœ]+(?:[-’'][0-9A-Za-zÀ-ÖØ-öø-ÿŒœ]+)*")
ABBREV_RE = re.compile(r"\b(cf|p|ex|M|Mme|Fig|fig|éq|réf|resp|env|etc|vs|art|chap|sect|n°)\.", re.I)
SENTENCE_END_RE = re.compile(r"(?<=[.!?…])[»\"')\]]*\s+(?=[«\"(\[]?[A-ZÀ-ÖØ-Þ0-9\\])")
SHORT_WORDS, LONG_WORDS = 12, 39


def strip_comments(text: str) -> str:
    return re.sub(r"(?m)(?<!\\)%.*$", "", text)


def protected_blocks(text: str) -> list[str]:
    """Exact contents, in order, of technical blocks that rewrites must not alter."""
    blocks = [
        m.group(0)
        for m in re.finditer(r"\\begin\{(" + PROTECTED_ENVS + r")\*?\}.*?\\end\{\1\*?\}", text, flags=re.S)
    ]
    blocks += re.findall(r"\$\$.*?\$\$|\$[^$]+\$|\\\(.*?\\\)|\\\[.*?\\\]", text, flags=re.S)
    blocks += re.findall(r"```.*?```", text, flags=re.S)
    blocks += [c.strip() for c in re.findall(r"(?m)(?<!\\)%(.*)$", text) if c.strip()]
    return blocks


def detex(text: str) -> str:
    if text.startswith("---"):  # Markdown YAML frontmatter
        end = text.find("\n---", 3)
        text = text[end + 4 :] if end != -1 else text
    text = strip_comments(text)
    text = re.sub(
        r"\\begin\{(" + PROTECTED_ENVS + r"|figure|table)\*?\}.*?\\end\{\1\*?\}",
        "\n\n",
        text,
        flags=re.S,
    )
    text = re.sub(r"```.*?```", "\n\n", text, flags=re.S)
    text = re.sub(r"(?m)^\s*(#|\|).*$", "\n", text)
    text = re.sub(r"\\(sub)*(section|paragraph|chapter)\*?\{[^}]*\}", "\n\n", text)
    text = re.sub(r"\\addcontentsline\{[^}]*\}\{[^}]*\}\{[^}]*\}", "", text)
    text = re.sub(r"\$[^$]*\$", "X", text)
    for _ in range(3):
        text = re.sub(r"\\(texttt|textbf|emph|textit|textsc|mbox|enquote|acompleter)\{([^{}]*)\}", r"\2", text)
    text = re.sub(
        r"\\(cite|ref|label|autoref|eqref|url|href|footnote|includegraphics|caption)(\[[^\]]*\])?\{[^}]*\}",
        "",
        text,
    )
    text = re.sub(r"\\item\s*", "\n- ", text)
    text = re.sub(r"\\\\", " ", text)
    text = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?", "", text)
    text = text.replace("\\%", "%").replace("\\,", " ")
    text = re.sub(r"[{}~]", " ", text)
    return re.sub(r"[ \t]+", " ", text)


def extract_paragraphs(text: str) -> list[str]:
    out = []
    for block in re.split(r"\n\s*\n", text):
        para = " ".join(
            line.strip()
            for line in block.splitlines()
            if line.strip() and not line.strip().startswith(("- ", "* "))
        )
        if WORD_RE.search(para) and (re.search(r"[.!?…]\s*$", para) or len(WORD_RE.findall(para)) >= 8):
            out.append(para)
    return out


def split_sentences(paragraph: str) -> list[str]:
    safe = ABBREV_RE.sub(lambda m: m.group(0)[:-1] + "\u2024", paragraph)
    return [s for s in SENTENCE_END_RE.split(safe) if WORD_RE.findall(s)]


def compute_stats(lengths: list[int]) -> dict | None:
    if len(lengths) < 3:
        return None
    mean_val, stdev_val = statistics.mean(lengths), statistics.stdev(lengths)
    out: dict[str, object] = {
        "sentences": len(lengths),
        "mean": round(mean_val, 1),
        "cv": round(100 * stdev_val / mean_val, 1),
        "short_pct": round(100 * sum(x < SHORT_WORDS for x in lengths) / len(lengths)),
        "long_pct": round(100 * sum(x > LONG_WORDS for x in lengths) / len(lengths)),
        "d9_d1": None,
    }
    if len(lengths) >= 10:
        deciles = statistics.quantiles(lengths, n=10, method="inclusive")
        out["d9_d1"] = round(deciles[8] / deciles[0], 2) if deciles[0] > 0 else None
    return out


# IDs match references/markers.md. Counts are advisory signals, never verdicts.
FRENCH_MARKERS = {
    "A1 not-X-but-Y": r"\b(ce n'est pas|il ne s'agit pas|non seulement|va au-delà d'une? simple|plus qu'une? simple)\b",
    "A3 false depth": r"\b(au fond|en réalité|la vraie question|ce qui compte vraiment|l'essentiel est)\b",
    "A4 meta-discourse": r"\b(cette section|cette partie|ci-dessous|ci-dessus|nous verrons|comme mentionné)\b",
    "B2 em-dash": r"—|(?<!-)---(?!-)",
    "C3 trailing participle": r", (soulignant|reflétant|illustrant|contribuant|garantissant|favorisant|permettant|témoignant|offrant|assurant)\b",
    "C4 inflated be/have": r"\b(constitue|constituent|représente|représentent|s'inscrit|incarne|se positionne)\b",
    "C5 permettre-de": r"\bperm(et|ettent|ettre|ettant|is|ise)\s+(de|d'|d’)",
    "D1 egalement/notamment": r"\b(également|notamment)\b",
    "D1 inflated adjectives": r"\b(crucial|essentiel|fondamental|primordial|majeur|incontournable|véritable)(e|s|es)?\b",
    "D2 leading connectors": r"(?m)(^|\. )(Par ailleurs|En outre|De plus|De surcroît|Ainsi|En effet|Dès lors)\b",
    "H3 formulaic closer": r"\b(en conclusion|en résumé|en somme|en définitive|au final)\b",
    "I1 colon opener": r"(?m)(^|\. )[A-ZÀ-Ö][^.:;\n]{2,50} : ",
    "I3 semicolon seesaw": r"[^;.\n]{25,} ; [^;.\n]{25,}\.",
}

FRENCH_NUMBER_WORDS = (
    r"\b(deux|trois|quatre|cinq|six|sept|huit|neuf|dix|onze|douze|quinze|vingt|"
    r"trente|quarante|cinquante|cent|mille|moitié|double|triple|quart|tiers)\b"
)
FRENCH_HEDGES = (
    r"\b(souvent|parfois|généralement|en général|presque|environ|jusqu'à|seulement|"
    r"surtout|avant tout|plupart|quelques|peut|peuvent|pourrait|probablement|"
    r"sans doute|ne\b[^.]{0,30}\bpas)\b"
)
OPERATORS = r"(?:<=|>=|≤|≥|<|>|=|≈|~|\\leq?|\\geq?|\\approx|\\sim)"
UNITS = (
    r"\\?%|‰|°C|€|ms|µs|ns|s|min|h|j|jours?|mois|ans?|Hz|kHz|MHz|GHz|mm|cm|km|m|"
    r"[KMGT]i?[oB]|octets?|CPU|cœurs?|cores?|vCPU|threads?|workers?|VUs?|visites?(?:/s)?|"
    r"requêtes?(?:/s)?|req/s|appels?|essais?|répétitions?|instances?|répliques?|API|"
    r"conteneurs?|utilisateurs?|places?|concerts?|mots|lignes?|fois|x|×"
)
NUMBER_RE = re.compile(
    r"(?<![\w.])(?P<op>" + OPERATORS + r")?\s*\$?\s*(?P<num>[-−+]?\d+(?:[.,]\d+)?)(?![\w.]*\d)\s*\$?"
    r"(?:\s*(?P<unit>(?:" + UNITS + r"))(?![\wÀ-ÿ]))?"
)
IDENT_RE = re.compile(r"\b(?:[A-Za-z]+\d(?:[\w-]|\.(?=\w))*|\d+\.\d+\.\d+(?:[\w-]|\.(?=\w))*)")  # HTTP2, p95, v2, 1.8.2
LAYOUT_CMDS_RE = re.compile(
    r"\\(vspace|hspace|rule|fontsize|setcounter|addtocounter|includegraphics|resizebox|scalebox|"
    r"arraystretch|Needspace|needspace|hypersetup|usetikzlibrary|renewcommand|newcommand|setlength)\*?"
    r"(\[[^\]]*\]|\{[^{}]*\}|\{[^{}]*\{[^{}]*\}[^{}]*\})*"
)


def extract_invariants(src: str) -> dict[str, collections.Counter]:
    """Extract factual and structural tokens that must survive a rewrite unchanged."""
    text = strip_comments(src)
    text = re.sub(r"\\begin\{(" + PROTECTED_ENVS + r")\*?\}.*?\\end\{\1\*?\}", " ", text, flags=re.S)
    text = LAYOUT_CMDS_RE.sub(" ", text)
    text = re.sub(r"(\d)\\,(\d)", r"\1\2", text)  # 13\,762 -> 13762
    text = text.replace("\\%", "%")
    numbers: collections.Counter[str] = collections.Counter()
    for match in NUMBER_RE.finditer(text):
        unit = (match.group("unit") or "").replace("\\", "")
        token = " ".join(filter(None, [match.group("op"), match.group("num").replace("−", "-"), unit]))
        numbers[token] += 1
    return {
        "numbers (sign, operator, unit)": numbers,
        "identifiers and versions": collections.Counter(IDENT_RE.findall(text)),
        "spelled-out numbers": collections.Counter(m.lower() for m in re.findall(FRENCH_NUMBER_WORDS, text, flags=re.I)),
        "\\cite": collections.Counter(
            key.strip()
            for cite in re.findall(r"\\cite[a-z]*(?:\[[^\]]*\])?\{([^}]*)\}", text)
            for key in cite.split(",")
        ),
        "\\ref / \\label": collections.Counter(
            f"{cmd}{{{arg}}}" for cmd, arg in re.findall(r"\\(ref|autoref|eqref|label)\{([^}]*)\}", text)
        ),
        "\\texttt": collections.Counter(re.findall(r"\\texttt\{([^}]*)\}", text)),
        "headings": collections.Counter(
            re.findall(r"\\(?:sub)*section\*?\{([^}]*)\}", text) + re.findall(r"(?m)^#+ (.*)$", text)
        ),
    }


def extract_hedges(src: str) -> collections.Counter:
    return collections.Counter(m.group(0).lower() for m in re.finditer(FRENCH_HEDGES, detex(src), flags=re.I))


def analyze(label: str, src: str, detail: bool = True) -> dict | None:
    prose = detex(src)
    paragraphs = extract_paragraphs(prose)
    lengths = [len(WORD_RE.findall(s)) for p in paragraphs for s in split_sentences(p)]
    st = compute_stats(lengths)
    print(f"\n== {label}: {len(WORD_RE.findall(prose))} prose words")
    if not st:
        print("   too few sentences to compute stats")
        return None
    d9 = f" | D9/D1 {st['d9_d1']}" if st["d9_d1"] else ""
    print(
        f"   {st['sentences']} sentences, mean {st['mean']} words | CV {st['cv']}%{d9}"
        f" | <{SHORT_WORDS} words {st['short_pct']}% | >{LONG_WORDS} words {st['long_pct']}%"
    )
    if int(st["sentences"]) < 20:
        print("   (fewer than 20 sentences: figures are rough pointers only)")
    if detail:
        counts = {
            name: len(re.findall(pattern, prose, flags=0 if name.startswith("I1") else re.I))
            for name, pattern in FRENCH_MARKERS.items()
        }
        found = {k: v for k, v in counts.items() if v}
        print("   markers (inspect, do not blindly strip): " + (", ".join(f"{k} x{v}" for k, v in found.items()) or "none"))
        for para in paragraphs:
            ls = [len(WORD_RE.findall(s)) for s in split_sentences(para)]
            if len(ls) >= 4 and all(12 <= x <= 30 for x in ls):
                print(f'   uniform paragraph: "{para[:70]}..."')
    return st


def compare(label_before: str, before: str, label_after: str, after: str) -> int:
    print("== Integrity (blocking)")
    mismatches = 0
    inv_a, inv_b = extract_invariants(before), extract_invariants(after)
    for key in inv_a:
        removed, added = inv_a[key] - inv_b[key], inv_b[key] - inv_a[key]
        if removed or added:
            mismatches += 1
            parts = []
            if removed:
                parts.append("removed " + ", ".join(f'"{k}" x{v}' for k, v in removed.items()))
            if added:
                parts.append("added " + ", ".join(f'"{k}" x{v}' for k, v in added.items()))
            print(f"   FAIL {key}: " + "; ".join(parts))
    blocks_a, blocks_b = protected_blocks(before), protected_blocks(after)
    if blocks_a != blocks_b:
        mismatches += 1
        diff_idx = next((i for i, (x, y) in enumerate(zip(blocks_a, blocks_b)) if x != y), min(len(blocks_a), len(blocks_b)))
        excerpt = (blocks_a[diff_idx] if diff_idx < len(blocks_a) else blocks_b[diff_idx])[:90].replace("\n", " ")
        print(f'   FAIL protected blocks: {len(blocks_a)} -> {len(blocks_b)}, first diff at block {diff_idx + 1}: "{excerpt}"')
    if not mismatches:
        print("   OK no mismatches (still manually verify claim-to-number attachment)")
    hedges_a, hedges_b = extract_hedges(before), extract_hedges(after)
    if hedges_a != hedges_b:
        print("\n== Hedges to review (non-blocking: equivalent rephrasing is fine)")
        if hedges_a - hedges_b:
            print("   removed: " + ", ".join(f'"{k}" x{v}' for k, v in (hedges_a - hedges_b).items()))
        if hedges_b - hedges_a:
            print("   added: " + ", ".join(f'"{k}" x{v}' for k, v in (hedges_b - hedges_a).items()))
    print("\n== Style diagnostics (advisory)")
    st_a = analyze(f"before {label_before}", before, detail=False)
    st_b = analyze(f"after {label_after}", after, detail=True)
    if st_a and st_b:
        print(f"\n   CV {st_a['cv']}% -> {st_b['cv']}% (pointer, not a target)")
    return mismatches


def main() -> None:
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    if args[0] == "--compare" and len(args) == 3:
        before, after = (pathlib.Path(p).read_text(encoding="utf-8") for p in args[1:])
        sys.exit(1 if compare(args[1], before, args[2], after) else 0)
    if args[0] == "--git" and len(args) == 2:
        target = pathlib.Path(args[1]).resolve()
        repo_root = subprocess.run(
            ["git", "-C", str(target.parent), "rev-parse", "--show-toplevel"],
            capture_output=True,
            text=True,
            check=True,
            timeout=15,
        ).stdout.strip()
        rel = target.relative_to(repo_root).as_posix()
        before = subprocess.run(
            ["git", "-C", repo_root, "show", f"HEAD:{rel}"],
            capture_output=True,
            text=True,
            check=True,
            timeout=15,
        ).stdout
        sys.exit(1 if compare(f"HEAD:{rel}", before, rel, target.read_text(encoding="utf-8")) else 0)
    all_lengths = []
    for file_arg in args:
        src = pathlib.Path(file_arg).read_text(encoding="utf-8")
        analyze(file_arg, src)
        all_lengths += [len(WORD_RE.findall(s)) for p in extract_paragraphs(detex(src)) for s in split_sentences(p)]
    if len(args) > 1 and (st := compute_stats(all_lengths)):
        print(
            f"\n== TOTAL: {st['sentences']} sentences, CV {st['cv']}%, D9/D1 {st['d9_d1']}, "
            f"<{SHORT_WORDS} words {st['short_pct']}%, >{LONG_WORDS} words {st['long_pct']}%"
        )


if __name__ == "__main__":
    main()
