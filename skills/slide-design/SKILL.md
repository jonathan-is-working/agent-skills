---
name: slide-design
description: >-
  Writes, designs, and audits presentation slides in any format (Beamer,
  Slidev, Keynote, PowerPoint, HTML) with assertion-evidence structure, clean
  visual hierarchy, and zero AI-slop templates. Use when planning a deck,
  drafting slide copy, or reviewing exported slides.
license: MIT OR Apache-2.0
metadata:
  author: jonathan-is-working
  version: "1.0.0"
---

# Slide Design

## Build the argument

- Identify the audience, speaking time, and intended takeaway or decision. Preserve the requested language, format, and visual identity.
- Outline the argument in slide titles. Where a slide makes a finding, write a title that states it. For example, replace "Key Results" with "Median wait fell from 12 to 8 days" when the source supports that claim. Keep the scope and uncertainty visible where they affect the conclusion.
- Give each slide a clear job. Put spoken detail in speaker notes when the deck will be presented. Retain the definitions and context needed when the deck will circulate on its own. Cut repeated claims, vague slogans, and text that merely announces the next point.

## Compose around the evidence

- Start with a grid, generous margins, and consistent type roles. Give the main evidence the space it needs. Use a full-width figure or asymmetric columns when the content calls for them. Let whitespace separate ideas and preserve recurring alignment points.
- Check for layout by habit. Remove repeated SaaS cards, bento grids, decorative icons in colored squares, fake application chrome, gradients, or all-caps eyebrow labels when they carry no information. Use monospace only for code, logs, or tabular values that benefit from it. Keep a takeaway box only when it adds something the title and evidence do not convey.
- Match the visual to the question. Use charts for comparisons or trends, tables for lookup, diagrams for relationships, and screenshots for real interface behavior. Keep scales comparable where the audience must compare values. Include units, scope, and the supporting source. Identify estimates and illustrative data.
- Use color to direct attention or encode meaning. Reinforce essential distinctions with labels, shapes, or patterns. Use progressive reveals when the order helps explain the material.

## Review the export (Anti-AI-Slop QA)

A clean build never validates a slide on its own. Read the titles in sequence, scan thumbnails for rhythm, then inspect the rendered export at projection size against eight checks:

1. Does any slide look like a generic SaaS dashboard or auto-generated template?
2. Could a completely different topic reuse the exact layout unchanged? If so, let the evidence drive the composition.
3. Does every border, rule, card, or container earn its space?
4. Does the eye know where to land within one second?
5. Is the core claim understood in three seconds without reading a paragraph?
6. Does every visual carry real technical or experimental information?
7. Do margins and whitespace breathe without filler? If crowded, cut, move, or split before shrinking text.
8. Do contrast and font sizes survive a lecture-hall projector, and does the static handout make sense on its own?
