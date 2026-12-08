# French AI-Writing Markers in Academic Reports

## Table of Contents

- [A. Staging Instead of Stating](#a-staging-instead-of-stating)
- [B. Mechanical Rhythm](#b-mechanical-rhythm)
- [C. Inflating or Freezing Verbs](#c-inflating-or-freezing-verbs)
- [D. Lexicon and Calques](#d-lexicon-and-calques)
- [I. Recent-Model Patterns](#i-recent-model-patterns)
- [R. Literary Tone Instead of Technical Prose](#r-literary-tone-instead-of-technical-prose)
- [H. Document-Level Structure](#h-document-level-structure)
- [What to Keep](#what-to-keep)
- [What Never to Add](#what-never-to-add)

Reading aid for `rapport-fr`: frequent AI-writing reflexes in French academic prose, not a mechanical checklist. A clear passage containing a marker can stay; a hollow passage with zero markers may still need rewriting. Severity helps prioritize:

- **strong**: often a real flaw even in isolation;
- **weak**: distracting mainly when clustered.

Buzzwords shift with every model; structural patterns (contrasts, wrap-up morals, semicolon seesaws, colon openers) persist. Prioritize families **A, B, I, and R** over word lists (**D**). Never edit markers inside direct quotes, proper nouns, technical terms, cited titles, or metalinguistic mentions.

All examples are fictional. Every "After" contains zero facts absent from "Before".

---

## A. Staging Instead of Stating

### A1. "Not X, but Y" (strong)

**Patterns**: `"ce n'est pas X, c'est Y"`, `"il ne s'agit pas de X mais de Y"`, `"non seulement X, mais aussi Y"`, `"va au-delà d'une simple X"`, `"plus qu'un X, un Y"`, or truncated contrast tails (`"..., pas sur la disponibilité"`).

**Keep** when X is a real misconception the report refutes, or when both halves add distinct measurements. One or two contrasts are fine; a streak betrays a template.

> Before: `Le projet va au-delà d'une simple démonstration de requêtes.`
>
> After: Delete the sentence and lead directly with what the project adds (replica ID, transaction, stock check).

### A2. Paragraph Wrap-Up Moral (strong in series)

**Patterns**: a closing sentence restating the moral (`"Ces éléments limitent le risque de..."`, `"Dans les deux cas, la méthode reste utile : ..."`, `"C'est tout l'intérêt de..."`), repeated at the end of each subsection.

**Keep** only if the closing sentence introduces a consequence or decision not already stated.

### A3. False Depth (strong)

`"au fond"`, `"en réalité"`, `"la vraie question est"`, `"ce qui compte vraiment"`, `"l'essentiel est ailleurs"`. State the idea directly.

### A4. Announcements and Meta-Discourse (strong, except required outline)

**Patterns**: `"Dans cette section, nous présentons..."`, `"Le tableau ci-dessous compare..."`, `"Comme mentionné précédemment"`, `"Nous verrons que..."`, or an opening sentence repeating the heading.

**Report exception**: announcing the report outline in the main introduction is a standard academic convention—keep it concise (1–2 sentences) without parroting every heading. Keep useful cross-references (`voir section~\ref{...}`).

### A5. Answering an Unraised Objection (strong)

`"entendons-nous bien"`, `"il ne s'agit pas de dire que"`, `"loin de nous l'idée"`, `"on pourrait être tenté de..."`. Keep only objections actually grounded in a source or measurement.

---

## B. Mechanical Rhythm

### B1. Rule of Three (weak alone, strong in series)

Reflexive triplets of adjectives, benefits, or parallel examples. Keep three items when there really are three (three runs, three routes); otherwise merge or develop the main point.

### B2. Em-Dashes in French Prose (weak alone, strong in series)

`—` or `---` as parenthetical asides. Replace with commas, parentheses, colons, or a period (em-dashes are rare in French outside dialogue).

### B3. Uniform Sentence Length (strong across a section)

Flagged by `scripts/check_integrity.py`. Models often cluster sentences between 15 and 30 words. Fix by matching each sentence's length to its idea rather than chasing a target metric.

### B4. Repeated Sentence Starters (weak)

`"Les seuils... Les mesures... Les relevés..."` or `"Cette approche... Ce dispositif..."`. Vary the subject or open with the condition when it carries the main information.

### B5. Stacked Hedges (weak)

`"pourrait potentiellement, dans certains cas"`: keep the single hedge justified by the evidence. Never strip the sole hedge from a qualified claim (P0 invariant).

---

## C. Inflating or Freezing Verbs

### C1. Inflated Scope (strong)

`"marque un tournant"`, `"joue un rôle clé"`, `"s'inscrit dans une dynamique"`, `"ouvre la voie"`, `"essentiel pour l'avenir"`. State what the project measured, not how it transforms the world.

### C2. Anonymous Authority (strong)

`"les experts s'accordent"`, `"de nombreuses études montrent"`, `"il est largement admis"`. Cite the actual bibliography key (`\cite`), or insert `\acompleter{source}` and flag it. Never invent a citation.

### C3. Trailing Present Participle Doing the Analysis (strong)

`"..., permettant de..., garantissant..., illustrant..."` tacked onto a simple fact. Use one sentence per claim and keep causality only when established.

### C4. Avoiding `"être"` and `"avoir"` (weak)

`"constitue"`, `"représente"`, `"s'inscrit dans"`, `"se positionne comme"`, `"dispose de"`, `"fait office de"`. Plain `"est"` and `"a"` are usually sharper.

### C5. `"Permettre de"` Chains (weak alone, strong at 3+ per section)

`"L'outil permet de..., les tags permettent de..., ce choix permet de..."`. Let the subject perform the verb directly (`"les tags isolent..."`).

### C6. Nominalization Chains (strong in series)

`"la mise en place de"`, `"la réalisation de"`, `"la prise en compte de"`, `"l'optimisation de"`. Restore concrete verbs and subjects. Keep established technical nouns (`"mise à l'échelle"`, `"montée en charge"`).

---

## D. Lexicon and Calques

### D1. Over-Represented French Words (weak alone, strong in clusters)

Measured in French corpora (Labbé, Labbé & Savoy, 2024): `"également"` (~13x higher in ChatGPT), `"défi"` (~8x). Common usage clusters: `"crucial"`, `"essentiel"`, `"fondamental"`, `"primordial"`, `"majeur"`, `"notamment"`, `"véritable"`, `"robuste"`, `"optimal"`, `"levier"`, `"enjeu"`, `"écosystème"`, `"dispositif"`, `"acteurs"`, `"solution"`. Keep when they carry precise technical meaning; cut repetition.

### D2. Connector Showers (weak)

`"Par ailleurs"`, `"En outre"`, `"De plus"`, `"De surcroît"`, `"Ainsi"`, `"En effet"`, `"Dès lors"` opening consecutive sentences. Keep connectors carrying a real logical link; keep isolated formal connectors (`"or"`, `"toutefois"`, `"néanmoins"`, `"reste que"`).

### D3. Fake Formal Register (weak)

`"effectuer"` (`faire`, `mesurer`, `lancer`), `"procéder à"`, `"problématique"` (as a noun), `"thématique"`, `"s'avérer"`, `"finalité"`, `"au sein de"`, `"à l'aune de"`. Replace with an exact word of the same formal register, not casual slang.

### D4. English-to-French Model Calques (strong)

| Calque | Natural French |
| :--- | :--- |
| `adresser un problème` | `traiter` |
| `faire du sens` | `avoir du sens` |
| `impacter` | `affecter`, `toucher` |
| `supporter` (= support) | `prendre en charge` |
| `délivrer` (a service) | `fournir` |
| `initier` | `lancer` |
| `opportunité` (= occasion) | `occasion` |
| `basé sur` | `fondé sur`, `à partir de` |
| `en termes de` | `pour`, `quant à` |
| Oxford comma before final `et` | omit comma |

Keep standard domain loanwords already established in the report (`benchmark`, `endpoint`, `script`, `tag`).

### D5. Cascading Synonyms (weak)

Naming the same object three different ways (`"le générateur... l'outil... la solution..."`). In technical reports, repeating the exact term avoids ambiguity.

---

## I. Recent-Model Patterns

Patterns that often remain even after families A–D are cleaned up:

### I1. Colon Openers (strong in series)

`"Le cas simple : ..."`, `"Reste le délai : ..."`, `"X est clair : ..."` paragraph after paragraph. Occasional use is fine; systematic use is a tic. Keep colons for definitions or announced lists.

### I2. Framing Fillers (strong)

`"tout se joue sur"`, `"mérite d'être vérifié"`, `"c'est typiquement le cas"`, `"reste à"`, `"donne un aperçu concret"`, `"le point clé est"`. Keep the fact; delete the frame.

### I3. Semicolon Seesaw `"X ; Y"` (strong in series)

Two balanced clauses joined by a semicolon with no explicit logical relation (`"Les seuils fournissent un verdict ; les tags isolent la pointe."`). Write the real link (`parce que`, `alors que`, `si bien que`) or split into uneven sentences. Keep semicolons for direct metric comparisons or list items.

### I4. Symmetrical Pairs (strong)

Two subsections or paragraphs built on the exact same mold and length. Keep headings fixed, but let each side be as long or short as its real substance warrants.

### I5. Echoing the Heading (strong)

Opening sentence paraphrasing the section heading or research question. Start with the finding or fact.

### I6. Constant Mid-Altitude Prose (strong — missing substance)

An entire section with zero tool versions, parameters, numbers, or test conditions. Not a style bug: reuse verified facts from elsewhere in the report or mark `\acompleter{}` and ask the authors.

---

## R. Literary Tone Instead of Technical Prose

Often the clearest giveaway to a technical grader: narrating a scene instead of conveying concrete technical information.

**Forms**:
- personification (`"des requêtes se disputent un processeur"`, `"l'outil ne décide pas à notre place"`);
- referent-free abstractions (`"confronter cette intuition à des observations"`, `"éprouver cette capacité"`);
- vague verbs (`"explorer"`, `"mettre à l'épreuve"`);
- narrative headings instead of factual ones (`"Résultats"`, `"Limites de l'étude"`).

**Fix**: concrete subject, technical verb, measurable object. Define a notion in one sentence before using it, then illustrate with a number from the report.

**Additional substance checks (I7–I15)**:
- **I7 Abstract subject streaks** (`"Cette approche permet... Ce choix garantit..."`)
- **I8 Self-awarded validation** (`"ce choix s'avère pertinent"` without criteria)
- **I9 Unproven evaluative adjectives** (`"une architecture performante et cohérente"`)
- **I10 Reconstructed causality** without isolating measurements
- **I11 False precision** (`"significatif"` without a test or number)
- **I12 Impersonal decisions** (`"il a été décidé de..."`) when the team can state why
- **I13 Unjustified `"donc"`** introducing a causal claim not in the original
- **I14 Semantic repetition** restating one point across three sentences
- **I15 Generic benefits** (`"facilite la maintenance et favorise l'évolutivité"`) without proof

---

## H. Document-Level Structure

- **H1 Disconnected sections (strong)**: add concise linking openers without altering the required outline.
- **H2 False balance (weak)**: state what the measurements show, then qualify once with exact conditions.
- **H3 Echo conclusion (strong)**: academic conclusions are expected to summarize, but must answer the opening question, state scope, and identify open questions—never merely repeat headings verbatim.
- **H4 Relegated limits (weak)**: state key caveats right beside the numbers they qualify, in addition to the dedicated limitations section.

---

## What to Keep

- Passive voice (not an AI marker; replace only when it hides a needed actor).
- Group `"nous"`, isolated formal connectors, well-built long sentences.
- Limits, assumptions, and scope boundaries—even when repeated across abstract, analysis, and conclusion.
- Exact technical terms, even when repeated.
- Required outline, introduction roadmap, and conclusion.

## What Never to Add

Slang, casual abbreviations, `"je"`, humor, irony, fabricated confessions of uncertainty, anecdotes, deliberate typos, emojis, or invented examples/numbers from memory.
