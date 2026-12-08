---
name: latex-report
description: >-
  Creates or revises technical and academic LaTeX reports and reusable report
  templates. Use when writing structured LaTeX reports, building custom report
  classes, configuring layout variants, checking cross-references, or verifying
  compiled PDFs.
license: MIT OR Apache-2.0
compatibility: Requires TeX Live (latexmk, pdflatex/xelatex/lualatex) and optional Poppler (pdfinfo, pdftoppm) for PDF inspection.
metadata:
  author: jonathan-is-working
  version: "1.0.0"
---

# LaTeX Reports

## Structure and reuse

- Find the main document, class, engine, and build command. Preserve the project's conventions and submission requirements. For new reports, select an engine that supports the required languages and fonts. System fonts through `fontspec` require XeLaTeX or LuaLaTeX.
- Keep report content and metadata easy to edit. Put shared layout in the class or preamble. Use class options or small entry points for variants such as a compact report or a print layout. Use relative paths for figures.
- Adapt the cover and table of contents to the document's length and requirements. Use sectioning commands, numbered captions, and automatic cross-references. Keep units, labels, and data sources close to figures and tables. Move lengthy reproduction details to an appendix when they interrupt the main argument.

## Write and lay out the evidence

- Give each section a purpose in the argument. Open with the concrete problem and the question the report addresses. State the evaluation criteria and when they were chosen. Present the result before discussing its implications. Cut generic introductions, repeated summaries, and unsupported adjectives. Preserve the author's terminology, voice, and degree of certainty when editing.
- Tie claims to an identifiable figure, table, source, or method. Separate observations from possible explanations. State the tested conditions, relevant variability, and limits near the claims they qualify. Distinguish a configuration that passed from a minimum that was actually established.
- Write captions that let readers identify the comparison, units, and visual encoding on their own. Use the prose to interpret the result, including relevant anomalies or trade-offs. Use simple tables with aligned numeric columns, and keep figures near their first discussion where pagination permits. Prefer typographic hierarchy and whitespace to repeated decorative panels.

## Finish and verify

- Build the requested variants from clean sources using the project command or `latexmk` with the selected engine. Check the final log for missing fonts, overfull boxes, and unresolved citations or references.
- Inspect the cover, contents, and pages with floats, wide tables, or code. Check for headings stranded at page bottoms, isolated lines, and figures separated from their discussion. Verify appendix numbering and PDF metadata. Generate requested previews from the verified PDFs.
- For a reusable template, document the build command, required dependencies, and output location. Use fictional sample content and metadata, relative paths, and assets that may be redistributed. Check both the source bundle and PDF metadata before sharing.
