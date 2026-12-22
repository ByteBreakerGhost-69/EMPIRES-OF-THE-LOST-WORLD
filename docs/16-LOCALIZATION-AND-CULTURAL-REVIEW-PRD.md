# 16 — Localization and Cultural Review PRD

## 1. Language strategy
Indonesian is the initial authoring language. Every player-facing string uses a stable localization key; no hard-coded dialogue/sign text in runtime logic. English can be added as a second locale. Additional languages require a verified translator/reviewer. Unicode, punctuation, line breaks and text width need testing in each supported UI surface.

## 2. Localization record
`key`, `locale`, `text`, `context`, `max_chars` or layout guidance, speaker/voice identity, translation status, reviewer, version and notes. Avoid concatenating grammatical fragments in code. Store dates, numbers and directional terms in locale-aware format where feasible.

## 3. Cultural review scope
Qing/Chinese history, Mongol history and steppe lifeways, clothing/architecture, military ranks, religion, sacred objects, naming/romanization, gender roles, family structure, trade, museum interpretation and modern history. A reviewer checks stereotypes, conflation of eras, politically loaded wording, sacred imagery, transliteration and visual inaccuracies.

## 4. Terminology
Maintain glossary for dynasty names, personal titles, government institutions, units, weapon names, clothing, architecture, geography and historical transitions. Use consistent romanization. Distinguish historical term from modern translation. Do not fabricate Chinese/Mongolian scripts or translate proper names literally without research.

## 5. Inclusive interpretation
NPC dialogue should represent multiple lived experiences, not only rulers and soldiers. Include craftspeople, traders, farmers/herders, families, scholars and ordinary residents. Avoid presenting any culture as inherently violent, backward, mystical or monolithic. Clearly separate game fiction from historical facts.

## 6. Review workflow
Draft → source check → cultural/subject reviewer → translator → in-game layout review → final approval. Each content item has status: `DRAFT`, `FACT_CHECKED`, `CULTURE_REVIEWED`, `TRANSLATED`, `APPROVED`. Changes after approval reopen only affected content IDs.

## 7. Acceptance criteria
- 100% of player-facing strings use localization keys.
- Critical history plaques and cultural depictions are reviewed before release.
- No missing key or raw key string appears during locale fallback test.
- No dialogue exceeds its UI bounds at default and enlarged text scale.
- Glossary consistency scan has zero unapproved variants.
