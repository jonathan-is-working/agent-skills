---
name: design-md
description: >-
  Browses, selects, and applies curated DESIGN.md design system specifications
  from a local offline library of 134 brand analyses (VoltAgent/awesome-design-md).
  Use when choosing a visual direction, dropping a DESIGN.md into a project,
  translating design tokens into CSS/Tailwind/UI code, or authoring a project
  DESIGN.md.
license: MIT
compatibility: Requires Python 3.10+ (stdlib only) to run scripts/design_md.py.
metadata:
  author: jonathan-is-working
  version: "1.0.0"
  upstream: VoltAgent/awesome-design-md@7bbe41f49bf73c902d5825b4374976c3be3f3f62
---

# Design.md Systems Library

Use this skill to pick a concrete, token-level visual direction from **134 offline `DESIGN.md` specifications** (`assets/design-md/<slug>/DESIGN.md`) and apply it cleanly to a project without bloating context by reading unrelated files.

## Helper CLI

All commands run offline against `assets/catalog.tsv` and `assets/design-md/`:

```sh
# List the 11 categories and counts
python3 scripts/design_md.py list --categories

# Search by aesthetic, mood, palette, typography, or brand
python3 scripts/design_md.py search --query "warm editorial serif"
python3 scripts/design_md.py search --query "dark terminal mono" --full-text

# Preview or read the full specification for a chosen slug
python3 scripts/design_md.py show anthropic --summary
python3 scripts/design_md.py show cursor

# Copy a DESIGN.md verbatim into a project root (refuses overwrite unless --force)
python3 scripts/design_md.py apply anthropic --dest /path/to/project/DESIGN.md
```

## Workflow

1. **Clarify target product and tone**: identify the product domain, light vs. dark preference, density (editorial, developer tool, dashboard, consumer app), and existing CSS/UI stack.
2. **Shortlist 2-3 candidates**: run `scripts/design_md.py search` with concrete aesthetic descriptors (`editorial`, `ivory`, `monochrome`, `terminal`, `brutalist`, `high-density`, `glass`, etc.) or filter by category with `list --category`.
3. **Read only the chosen `DESIGN.md`**: inspect the finalist with `scripts/design_md.py show <slug>` rather than loading multiple full specs into context.
4. **Install or adapt `DESIGN.md` in the project**:
   - If the user wants a ready-made `DESIGN.md` dropped into their repo, run `scripts/design_md.py apply <slug> --dest <project>/DESIGN.md`.
   - Keep upstream `analyzedBy` and `license` lines intact whenever copying or sharing a vendored `DESIGN.md`.
   - When implementing UI code from a `DESIGN.md`, map its palette, surface elevation, typography scale, border hairlines, spacing rhythm, and component radii to the project's theme tokens (CSS custom properties, Tailwind config, or design tokens module).
5. **Respect brand boundaries**: adopt the structural design language (layout geometry, typography pairing, color balance, spacing, motion restraint), **never** copy third-party logos, trademarks, proprietary brand names, or copyrighted artwork into the target product. Substitute web-safe or open-source font equivalents when a spec references a proprietary typeface that is not licensed in the project.

## Authoring a Custom `DESIGN.md`

When creating a project's own `DESIGN.md` from scratch (or adapting a reference), structure it around:

- **Visual thesis**: 3-5 sentences naming canvas tone, ink contrast, primary accent voltage, typographic pairing, and surface rules.
- **Color tokens**: explicit hex values for canvas, cards/surfaces, hairlines/borders, ink hierarchy, primary/secondary actions, and semantic states.
- **Typography scale**: display, headings, body, caption, and monospace roles with font families, sizes, weights, line heights, and letter spacing.
- **Layout & spacing**: container widths, grid columns, section rhythm, card padding, border radii, and shadow/hairline policy.
- **Component & state rules**: buttons, inputs, cards, navigation, tables, empty/loading states, and dark/light parity rules.
- **Do / Don't guardrails**: concrete anti-patterns to avoid so subsequent agents stay consistent.

## Attribution

Vendored `DESIGN.md` analyses and catalog metadata come from [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) (MIT License, preserved in [assets/UPSTREAM-LICENSE](assets/UPSTREAM-LICENSE)). Individual `DESIGN.md` files retain their original upstream attribution and license headers.
