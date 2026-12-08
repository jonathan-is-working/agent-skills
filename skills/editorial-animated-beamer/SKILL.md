---
name: editorial-animated-beamer
description: >-
  Creates or adapts editorial 16:9 LaTeX Beamer slide decks with click-by-click
  overlay reveals, vector TikZ diagrams, and clean static handout variants
  without AI-slop templates. Use when building technical, academic, or project
  presentations in LaTeX Beamer or Overleaf.
license: MIT OR Apache-2.0
compatibility: Requires TeX Live (pdflatex, latexmk, beamer, tikz, booktabs, lmodern) and Poppler (pdfinfo, pdftoppm) for local verification, or Overleaf with pdfLaTeX.
metadata:
  author: jonathan-is-working
  version: "1.0.0"
---

# Editorial Animated Beamer Slides

A Swiss-editorial, non-AI-slop LaTeX Beamer starter with click-by-click PDF overlays and a single-page-per-slide static handout variant.

## Starting a New Deck

1. Copy all source files from [assets/template/](assets/template/README.md) into your presentation directory (never copy `build/`).
2. Edit `metadata.tex` for title, subtitle, author, institute, and date.
3. Author slides in `content.tex`, keeping `main-animated.tex` (click-by-click projection PDF) and `main.tex` (static handout PDF) intact.
4. Keep visual styling, palette tokens, and shared TikZ styles inside `beamerthemeEditorial.sty` rather than scattering formatting macros across frames.

The starter compiles out of the box with `pdfLaTeX` and Latin Modern (both locally and on Overleaf). If you switch to system fonts via `fontspec` (e.g., IBM Plex Sans/Mono), switch the engine to XeLaTeX or LuaLaTeX and document the font prerequisite.

## Editorial Composition (Anti-AI-Slop)

- **Canvas & restraint**: 16:9 ratio, warm paper background (`#F9F9F7`), deep ink (`#141418`), muted metadata (`#686A78`), and one solid accent (`#6548F5`). Reserve dark charcoal frames (`#121318`) for deliberate section transitions or dark demos.
- **Strict alignment**: Align title, top rule, columns, and footline on a single left edge. Use sans-serif for prose and monospace only for code, CLI logs, or tabular metrics.
- **No decorative clutter**: Avoid rounded SaaS cards, gradients, fake macOS window chrome, decorative icons, or repetitive takeaway boxes unless they carry concrete information.
- **Semantic color**: Assign consistent meaning to state accents (amber = initial/warning, violet = active/focus, green = verified/final) and pair every color cue with an explicit text label.

## Overlays and Handout Discipline

- Split each frame into meaningful stages that shift what the audience looks at or understands. In `main-animated.pdf`, each click advances one overlay page.
- **Freeze geometry across clicks**: Use `\uncover<2->{...}` for cumulative additions so hidden elements reserve space. For mutually exclusive replacements using `\only`, reserve a fixed region with `overlayarea` or set an explicit `\path[use as bounding box]` inside TikZ.
- **Declare the handout state explicitly**: Pair `\only<1|handout:0>{...}` (hidden in handout) with `\only<2-|handout:1>{...}` (kept in handout) so the static PDF displays a self-contained final state on one page per frame.
- Keep diagrams and their explanatory text synchronized on the same overlay numbers.
- Mark any frame containing `verbatim` or `lstlisting` environments as `[fragile]`.

## Build and Visual Verification

Run `make check` inside the deck directory to compile both `build/main-animated.pdf` and `build/main.pdf` and fail on any `Overfull` box warnings:

```sh
make check
```

Verify the exported PDFs visually before presenting:

1. Check page counts with `pdfinfo build/main.pdf` and `pdfinfo build/main-animated.pdf` (a deck with reveals must have more pages in the animated PDF than in the handout).
2. Render modified slides with `pdftoppm -png -r 150 build/main-animated.pdf /tmp/slide` and step through consecutive overlays to confirm fixed elements never jump or clip.
3. Inspect `build/main.pdf` to confirm every handout slide is intelligible without the preceding clicks.
4. Check PDF title/author metadata with `pdfinfo` before sharing, and keep `build/` out of shared archives or Git commits.
