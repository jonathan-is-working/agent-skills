---
name: bon-francais
description: >-
  Proofreads and refines French prose into natural, idiomatic French (France)
  for academic reports, theses, documentation, slides, and professional writing.
  Fixes anglicisms, calques, grammar, and awkward phrasing while preserving
  author voice, facts, and LaTeX markup.
license: MIT OR Apache-2.0
metadata:
  author: jonathan-is-working
  version: "1.0.0"
---

# Bon Français

Improve French prose without erasing the author's voice. Correct errors before rewriting, and edit only where the change brings a real gain in accuracy, clarity, or fluency.

## Workflow

1. Identify the audience, register, and purpose of the French text.
2. Fix spelling, agreement, verb tense, syntax, and punctuation.
3. Replace English calques and unidiomatic phrasing.
4. Check consistency of terminology, tense, and register.
5. Re-read to confirm meaning, facts, and voice remain intact.
6. Apply `anti-ai-slop` afterward if generic AI phrasing remains.

## Principles

### Edit with Restraint

- Keep sentences that are already accurate, clear, and appropriate for the context.
- Prefer local fixes over full rewrites.
- Do not artificially flatten sentence length or rhythm.
- Preserve first-person voice when it matches the author's intent.
- Do not add emphasis, jargon, or filler politeness absent from the original.

### Write Idiomatic French

- Prefer the plain, accurate word over a pretentious synonym.
- Replace English calques such as `"adresser un problème"`, `"supporter une fonctionnalité"`, `"faire du sens"`, or `"délivrer un projet"`.
- Use natural French prepositions and syntax even when the English structure looks shorter.
- Replace heavy abstract noun phrases with direct verbs where clearer.
- Apply French punctuation rules and non-breaking spaces where the format supports them.

### Handle Anglicisms Pragmatically

- Use an established French equivalent when natural: `"retour"` over `feedback`, `"déploiement"` over `rollout`.
- Keep standard technical loanwords when translating them sounds artificial or distorts meaning: `frontend`, `backend`, `framework`, `commit`.
- Briefly define specialized terms on first use if readers may not know them.
- Do not mechanically translate product names, internal function names, standards, or technologies.
- Stay consistent: avoid alternating between an English term and its French equivalent arbitrarily.

### Match the Register

For academic or professional French reports:

- Write clearly, factually, and with explicit structure.
- Tie claims to observations, measurements, or concrete examples.
- Distinguish facts, personal analysis, and future perspectives.
- Preserve hedges and methodological limits.
- Avoid promotional tone and unproven superlatives.

## Fidelity Constraints

- Never invent a fact, number, source, citation, or result.
- Never strengthen causality, certainty, or generalization.
- Do not alter proper nouns, dates, units, or values unless explicitly asked.
- Flag major ambiguities instead of silently guessing intent.
- In LaTeX documents, preserve all commands, labels, references, citations, formulas, and environments intact.

## Output

By default, return only the corrected French text. When asked for an audit or explanations, briefly group findings into:

- **Definite errors** (grammar, spelling, syntax)
- **Suggested stylistic improvements**
- **Ambiguous passages** requiring author confirmation
