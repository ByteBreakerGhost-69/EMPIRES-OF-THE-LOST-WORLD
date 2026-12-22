# 06 — Great Imperial History Hall PRD

## 1. Mission
A major public museum that takes the player through Chinese history from early civilisation to contemporary China. It must be historically careful, understandable to non-specialists and explicit about uncertainty. It is a museum in a fictional game world, not an official museum, government institution or reproduction of a single real institution.

## 2. Building envelope
**Footprint:** 1,201×901 blocks = **1,082,101 blocks²**. **Roof rise:** 45 blocks above surveyed plaza datum Y=64. **Full vertical bounds:** Y=52..109 (57 block layers including basement). **Programme:** two public gallery floors plus one basement/service level, subject to world build-height and terrain. A central atrium of **301×201** blocks is an open volume, not occupied floor area; gross usable floor area must therefore be calculated room-by-room. Include public entrance, orientation lobby, visitor information area, security/checkpoint, cloak/storage, accessible vertical circulation, rest areas, toilets where represented, archive, research room, staff rooms, loading/service corridor and emergency egress.

## 3. Gallery plan
Provide at least 15 gallery zones, in chronological order, with flexible transition spaces:
1. Early cultures and archaeological evidence (avoid presenting a contested “first dynasty” as settled fact). 2. Xia tradition and evidence debates. 3. Shang. 4. Zhou. 5. Qin unification. 6. Han. 7. Three Kingdoms and division. 8. Jin, Northern/Southern dynasties and reunification context. 9. Sui. 10. Tang. 11. Five Dynasties and Ten Kingdoms. 12. Song and Liao/Jin contemporaries. 13. Yuan. 14. Ming. 15. Qing. 16. End of empire and 1911/1912 transition. 17. Republic era. 18. People's Republic and contemporary period. Some periods can share rooms if needed, but no important transition may be erased. The final room should distinguish historical overview from ongoing contemporary developments.

## 4. Floor and circulation
Main public route target: 7–11 blocks wide. Secondary routes 5–7 blocks. Gallery thresholds use clear period labels and timeline strips. Each gallery requires 2 entrances/egresses when geometry permits; no room may become a trap on a normal route. Provide a route that can be completed in 20–35 minutes at casual reading pace, with optional deep-dive alcoves for longer exploration. Provide a short route that hits every era in 8–12 minutes.

## 5. Exhibit data model
Every exhibit record must contain: stable ID, era, title key, summary key, detailed text key, date range and uncertainty marker, place, source references, fact-checker status, curator status, image provenance, image type (`original_art`, `public_domain_scan`, `licensed_asset`, `map_diagram`), captions, accessibility description and last-reviewed date. Do not publish an unverified factual claim just because generated text sounds plausible.

## 6. Chronology and interpretation
Use absolute dates with BCE/CE or a consistent translated convention; clarify that chronology may vary across sources, especially early periods. Separate archaeological evidence, later traditional accounts, myths/legends, scholarly consensus and unresolved debates. For Xia, explicitly identify the difference between textual tradition and the degree of archaeological corroboration. Avoid implying dynasties were a simple uninterrupted sequence; include contemporaneous regimes, regional states and periods of division where space permits.

## 7. Visual exhibits
Create original in-game reconstructions: palace dioramas, city plans, trade route maps, ceramics, writing systems, technology, clothing and daily-life scenes. Generated images are illustrative reconstructions and must be labelled as such. Do not generate fake “authentic historical photographs,” fake archival documents, fake quotations or invented artefact provenance. Any real photo/scan must have verified rights and attribution record.

## 8. Interaction
Interactive maps should allow the player to select a period and view its broad geography. Avoid heavy per-frame scripts. Use static displays or event-triggered updates. Provide “more detail” plaques so the main route remains readable. Include a museum curator NPC who guides but does not block movement; if Bedrock API cannot provide reliable dialogue, use signs/books/interaction UI supported by the target version.

## 9. Localisation and readability
Author text in source language Indonesian initially; store all text in localization keys. Keep plaques concise: headline 1–2 lines; summary 35–70 words; deep-dive 100–180 words. English translation can be added later without changing IDs. Chinese names must include consistent romanization and explain terms where needed. No invented Chinese characters unless checked.

## 10. Acceptance criteria
- 100% of exhibits have at least one traceable source entry and review status.
- All generated/illustrative images carry a reconstruction label.
- Every dynasty/period above appears in a gallery, shared zone or clearly labelled chronological transition.
- The museum has full floor plans, two cross-sections, elevations, accessible circulation and evacuation paths.
- Text is displayed without clipping at the supported GUI scale and can be translated by key.
- 0 unsourced direct quotes and 0 fabricated artefact claims.

## 11. Open decisions
Exact exhibition count, room-level zoning, source bibliography and contemporary cutoff need curator review immediately before release. Do not claim “up to present” with content that has not been fact-checked against release date.
