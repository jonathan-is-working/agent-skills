---
name: anti-ai-slop
description: >-
  Revises already-proofread French text to remove generic AI writing markers,
  artificial emphasis, mechanical transitions, repetition, and filler jargon
  without flattening the author's voice. Use after bon-francais on reports,
  essays, or articles.
license: MIT
metadata:
  author: jonathan-is-working
  version: "1.0.0"
---

# Anti-AI Slop (French Prose)

Apply after linguistic proofreading (`bon-francais`). This skill improves French prose; it does not claim to detect whether text was AI-generated. A single isolated marker never justifies rewriting a clear passage.

## Goal

Make French writing more concrete, direct, and credible while preserving:

- phrasing that already reads naturally;
- the author's voice and register;
- useful nuances, hedges, and methodological limits;
- all facts, numbers, sources, and technical terms.

## Procedure

1. Identify the context: academic, professional, technical, correspondence, or other.
2. Spot genuinely artificial passages rather than applying a mechanical word blacklist.
3. Fix the most visible artifacts and repetitions first.
4. Prefer local edits; rewrite a whole passage only when its structure is artificial.
5. Run a second pass to verify the revision did not produce uniform prose or introduce new clichés.

## Markers to Address

### Hollow Openers and Closers

Remove or replace generic framing phrases:

- `"dans un monde en constante évolution"`
- `"il convient de souligner que"`
- `"il est important de noter que"`
- `"force est de constater que"`
- `"en conclusion, il ressort de cette analyse que"`
- `"l'avenir s'annonce prometteur"`

Lead directly with the concrete fact or conclusion.

### Unproven Emphasis

Question adjectives such as `"crucial"`, `"fondamental"`, `"révolutionnaire"`, `"innovant"`, `"dynamique"`, or `"majeur"` when no evidence backs them. Keep them if they carry precise meaning in context; otherwise state the measured effect or delete the adjective.

### Mechanical Transitions

Trim repetitive chains of `"par ailleurs"`, `"de plus"`, `"en outre"`, `"cependant"`, `"ainsi"`, and `"enfin"`. Keep a transition when it expresses a genuine logical link; do not mechanically swap every instance for a synonym.

### Repetitive Structures

- Avoid paragraphs with identical length and cadence.
- Reduce reflex lists of three parallel items.
- Delete wrap-up sentences that merely repeat the paragraph without adding analysis.
- Merge sections that restate the same point.
- Reduce repeated binary templates such as `"non seulement..., mais aussi..."`.

### Vague Abstraction and Jargon

Replace empty phrases with the concrete action or result:

- `"s'inscrire dans une démarche de"`
- `"mettre en lumière"`
- `"contribuer à la mise en œuvre"`
- `"créer de la valeur"` without specifying what value
- `"levier de performance"`
- `"approche globale"`
- `"enjeux et perspectives"`

Necessary domain terminology remains allowed; the defect is stacking abstract labels without verifiable information.

### Over-Polishing

- Do not turn every sentence into a symmetrical aphorism.
- Preserve natural variation in rhythm.
- Do not swap a simple word for a fancier synonym.
- Do not strip a personal phrasing solely because it is less formal.
- Do not rewrite an already sound sentence just to show an edit happened.

## Academic Reports

- Preserve academic register where it serves precision.
- Allow passive voice and nominalizations when they clarify method or responsibility.
- Separate facts, analysis, and recommendations.
- Require concrete evidence behind performance claims.
- Eliminate repetition across introduction, summary, analysis, and conclusion.

## Output

By default, return only the revised French text.

For an audit, group findings into three buckets:

- **Fix**: clear artifact, repetition, or hollow phrasing
- **Review**: potentially generic phrasing depending on context
- **Keep**: natural, accurate choice reflecting the author's voice

## Attribution

Adapted from `SKILL-FR.md` in [jurigis/avoid-ai-writing-multilingual](https://github.com/jurigis/avoid-ai-writing-multilingual) (MIT License), itself based on Conor Bronsdon's `avoid-ai-writing`. This adaptation favors minimal, restraint-first edits tailored to academic reports.
