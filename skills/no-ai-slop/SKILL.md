---
name: no-ai-slop
description: >-
  Removes filler, vague marketing copy, decorative labels, and unnecessary
  status text from product user interfaces. Use when designing, reviewing, or
  editing UI microcopy where concise, functional language is required.
license: MIT OR Apache-2.0
metadata:
  author: jonathan-is-working
  version: "1.0.0"
---

# No AI Slop

Keep interface copy short, concrete, and necessary.

## Rules

- Remove copy that does not help a user decide, act, or understand state.
- Prefer the shortest accurate label: `Profiles`, `Filters`, `Live`, `Delete`.
- Do not invent positioning language, slogans, feature names, badges, status prose, or pseudo-editorial headings.
- Avoid vague words such as "simple", "smart", "private", "seamless", "next-generation", "effortless", and "everything you need" unless they describe a verifiable behavior.
- Avoid redundant eyebrow text, helper paragraphs, motivational CTAs, decorative captions, and repeated brand names.
- Keep error messages actionable: state the problem and the next action.
- Keep loading and empty states to one useful sentence or one action.
- Preserve labels required for accessibility and task completion.
- Do not remove copy that identifies a destructive action, a required field, a filter state, or an actual backend status.

## Workflow

1. List visible strings in the changed surface.
2. Delete non-functional strings before rewriting anything.
3. Replace remaining copy with a concrete noun or verb.
4. Check mobile layouts for wrapping and duplicated labels.
5. Search the diff for vague marketing language and remove it.
