---
name: beamer-presentation
description: >-
  Creates or revises LaTeX Beamer slide decks, themes, click overlays, and
  handout PDF variants. Use when building or debugging Beamer presentations,
  overlay stability, XeLaTeX/LuaLaTeX/pdfLaTeX compilation, or slide templates.
license: MIT OR Apache-2.0
compatibility: Requires TeX Live (latexmk, pdflatex/xelatex/lualatex, beamer) and optional Poppler (pdfinfo, pdftoppm) for PDF inspection.
metadata:
  author: jonathan-is-working
  version: "1.0.0"
---

# Beamer Presentations

## Set up the deck

- Identify the entry points, theme, engine, and build command. Preserve the requested aspect ratio and existing toolchain. System fonts through `fontspec` require XeLaTeX or LuaLaTeX. Document any fonts or packages the user must install.
- Keep frame content and metadata shared across variants. Keep theme settings in the theme or preamble and use small entry points for presentation and handout modes. Use relative asset paths and mark frames containing verbatim material as `fragile`.

## Control overlays and handouts

- Use each click to reveal or change one meaningful stage. Keep persistent elements in place. Use `\uncover<2->{...}` when hidden material must reserve space. Put mutually exclusive `\only` states in an `overlayarea` or use fixed bounds for a TikZ diagram.
- Select the printed state explicitly when overlays replace each other. For instance, pair `\only<1|handout:0>{...}` with `\only<2-|handout:1>{...}` to print the final state. Make that state intelligible without the preceding clicks.
- Give a diagram and its explanatory text the same overlay boundaries. Compare consecutive rendered pages to catch movement in axes, labels, or other fixed elements. Check the last reveal for overlap or clipping, especially when using absolute positions or fixed bounds.

## Finish and verify

- Build the requested variants from clean sources. Check the logs for overflow and unresolved references. Inspect the PDF at projection size, step through changed overlays, and confirm the handout has the intended content and page count. Generate requested previews from the final PDFs.
- For a reusable template, document which entry point to compile and where to find each PDF. Verify that sources, assets, and PDF metadata are suitable for sharing. Keep build intermediates out of the distributed template.
