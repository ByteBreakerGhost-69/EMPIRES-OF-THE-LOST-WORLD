# 09 — Qing Architectural Style Bible

## 1. Visual thesis
The city's dominant visual language is Qing-period Beijing official architecture. The overall skyline and street character should feel coherent, while culturally distinct architecture appears where institutions and communities justify it. The design must not turn the entire capital into a generic fantasy mix of Chinese, Tibetan, Mongolian, Manchu and Islamic motifs.

## 2. Cultural architecture contexts

### A. Beijing / Han-derived official architecture — dominant
Use for the Forbidden City, official courtyards, government compounds, most urban residences, markets, public buildings and many temples. Typical design vocabulary:
- timber post-and-beam construction;
- axial courtyards and nested gates;
- tiled roofs with type and scale appropriate to rank;
- painted timber, bracket sets, carved stone and courtyard screens;
- grey tiled roofs for ordinary residences and selected service buildings;
- monumental stone terraces for major imperial halls.

### B. Manchu cultural and institutional context
Use for specific palace traditions, rituals, household functions and historically evidenced structures. Manchu identity in Beijing should not be represented by forcing every building into a separate generic 'Manchu style'. The Shenyang imperial palace is a comparative reference for earlier Manchu court traditions, not a template to copy wholesale into 1790 Beijing.

### C. Tibetan / Mongolian Buddhist context
Use for monasteries, Buddhist halls, shrines and imperial Buddhist institutions with relevant historical associations. A Beijing example is Yonghe Temple, which became a Tibetan Buddhist monastery in 1744. Use Chinese timber courtyard structures together with documented Tibetan Buddhist spaces, iconography, colour and ritual programme. Do not add stupas, prayer wheels or Tibetan motifs to unrelated halls without source/context.

### D. Chinese-Islamic context
Use for mosques and Muslim community facilities. Niujie Mosque is a Beijing reference for Chinese mosque architecture integrating Chinese building forms with Islamic religious spaces and decoration. Preserve qibla orientation, prayer hall, ablution facilities, Arabic calligraphy and appropriate geometric/floral ornament. Do not decorate non-Islamic buildings with Islamic calligraphy as generic colour.

### E. Confucian, Daoist, ancestral and state-ritual architecture
Treat each institution as distinct. Confucian temple, Daoist temple, imperial ancestral temple and state sacrificial complex have different ritual programmes and site plans. Verify the particular institution before modelling.

## 3. Rank and roof hierarchy

Roof types to support in the reusable kit library:

- `WUDIAN_DING` (庑殿顶): hip roof; highest formal status contexts where evidenced.
- `XIESHAN_DING` (歇山顶): hip-and-gable; major halls and selected institutional buildings.
- `XUANSHAN_DING` (悬山顶): overhanging gable; suitable secondary halls/residences.
- `YINGSHAN_DING` (硬山顶): flush gable; common residences/secondary buildings.
- `ZANJIAN_DING` (攒尖顶): pyramidal roof; pavilions/towers.
- `JUANPENG_DING` (卷棚顶): curved shed/rolled ridge form; appropriate corridors/pavilions.

Exact roof allocation is structure-specific and must be supported by reference images. Do not assign one roof form to all buildings in a category.

## 4. Materials and palette

| Palette group | Candidate Minecraft blocks/custom textures | Use |
|---|---|---|
| Imperial red | Red terracotta, red concrete, custom painted timber | Palace walls/columns where appropriate |
| Glazed yellow | Yellow glazed/custom roof blocks, yellow terracotta variants | Selected imperial roof hierarchy, not every building |
| Grey tile | Gray terracotta, stone, custom tile blocks | Ordinary and secondary roofs |
| Painted timber | Dark oak/spruce with custom painted beam textures | Columns, rafters, doors and window assemblies |
| Stone terrace | Calcite, quartz, smooth stone and custom marble palette | Platforms, stairs, balustrades |
| Blue/green paint | Cyan, dark prismarine, green/blue custom palette | Bracket and beam painting where references support it |
| Gold accents | Gold blocks/custom trim in limited use | Imperial details and selected religious interiors |
| Garden stone/wood | Stone variants, mossy stone, timber | Bridges, rockery, paths and pavilions |

The final palette must be tested in the actual lighting conditions and with the selected resource pack. Avoid large noisy palettes and thousands of block-state variants. The same palette needs a Java and Bedrock substitution mapping if both platforms remain in scope.

## 5. Building construction grammar

Every major building is broken into:
1. `FOUNDATION_TAIJI` — pad, plinth and steps.
2. `COLUMN_GRID` — structural post positions.
3. `BEAM_FRAME` — horizontal members and lintels.
4. `DOUGONG_SET` — bracket modules, only at appropriate building tiers.
5. `ROOF_FRAME` — purlins, rafters, ridge, hips and support.
6. `ROOF_SKIN` — tile surfaces, ridge ornaments, eaves.
7. `WALL_AND_SCREEN` — infill, screens and courtyard walls.
8. `DOOR_WINDOW` — panelled doors, lattice windows and shutters.
9. `PAINT_AND_CARVING` — motifs, colours and relief.
10. `INTERIOR_AND_FURNITURE` — functional rooms, fixtures, lighting and circulation.

Long spans require explicit support. Never build a large roof as an unsupported flat slab. Roof underside and eave profile must be drawn in section.

## 6. Proposed Minecraft dimension classes

These are design ranges, not measured historical dimensions:

| Class | Building family | Typical footprint range |
|---|---|---:|
| A | Main imperial hall | 90–150 × 60–110 |
| B | Major palace/pavilion | 45–90 × 35–70 |
| C | Government/temple hall | 30–70 × 25–55 |
| D | Noble residence compound | 35–90 × 30–80 |
| E | Official residence | 25–60 × 20–50 |
| F | Ordinary courtyard house | 12–32 × 10–28 |
| G | Shop/workshop/inn | 10–30 × 10–26 |
| H | Storehouse/service block | 12–40 × 10–32 |

Final sizes are driven by site plan, room schedule, circulation and roof span. They must not be assigned by category alone.

## 7. Courtyard and residential grammar

A siheyuan-inspired compound typically has a gate/screen, primary courtyard, principal building, side wings and rear/service spaces. Scale and number of courts vary by status and parcel. Not every ordinary household receives a grand multi-court mansion. Use small, medium, wealthy and institutional variants. Include kitchens, water points, storage, latrines/service facilities as appropriate to gameplay while distinguishing invented gameplay utility from documented historic room names.

## 8. Cultural application rules

- Beijing official/Han-derived vocabulary remains the common visual language.
- Manchu elements appear in specific court traditions and spaces, not as a blanket building style.
- Tibetan/Mongolian Buddhist elements appear in designated Buddhist complexes.
- Chinese-Islamic architecture appears in mosque/community contexts.
- Confucian and Daoist elements must match their institutional rituals.
- Cross-cultural features must be listed in a building's provenance record and reviewed by a cultural/historical pass.

## 9. Variation policy

Create modular families, not copy-paste duplicates. Each building type may vary by footprint, roof, gate, courtyard geometry, facade bay count, window pattern, materials, landscaping and signage. Landmark structures receive bespoke models. Ordinary structures use controlled variants with deterministic seed selection to avoid repeated identical streets.

## 10. Detail and performance tiers

- L1 Hero: palace halls, major gates, iconic temples and garden landmarks.
- L2 Major: government buildings, noble mansions and major public temples.
- L3 District: homes, shops, workshops, barracks and inns.
- L4 Background: distant building massing, roofs and low-detail silhouettes.

No-shader baseline must look complete. Decorative blocks and entities must be budgeted for Java and mobile Bedrock separately. Do not use thousands of item-frame-like display entities as a substitute for architecture.

## 11. Visual reference and provenance record

Every asset has `structure_id`, cultural context, style tag, source URL/title, source date, image license/usage note, reconstruction status, reviewer, confidence, and whether it is a historical reconstruction or Expanded Canon. AI-generated concept art is labelled illustrative only and never used as proof of historical detail.

## 12. Acceptance

- Every major building has a roof type, palette, structural grid and cultural-context tag.
- No inappropriate motif mixing.
- All major roofs are supported and sectioned.
- Each street has controlled building variation.
- Landmark skyline is recognisable from long distance.
- All custom palette assets have platform substitution and in-game screenshot QA.
