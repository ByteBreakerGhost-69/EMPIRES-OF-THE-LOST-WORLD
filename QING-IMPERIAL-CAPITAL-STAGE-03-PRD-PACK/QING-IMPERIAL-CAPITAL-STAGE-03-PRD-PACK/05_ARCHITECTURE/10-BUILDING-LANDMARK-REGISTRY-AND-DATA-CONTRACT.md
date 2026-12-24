# 10 — Building & Landmark Registry Data Contract

## 1. Purpose
All buildings, gates, water features, districts and major landscape features must be registered with stable IDs. The registry is the single proposed data interface for site placement, blueprint generation, construction, NPC anchors, QA and as-built records.

## 2. Required fields

- `id`: immutable unique namespaced ID.
- `name_en`, `name_zh`, `pinyin`: names where verified.
- `classification`: `HISTORICAL_CORE`, `HISTORICAL_RELIGIOUS`, `HISTORICAL_CULTURAL`, `EXPANDED_CANON`, `GAMEPLAY_FACILITY`.
- `parent_id`: parent precinct/district, if any.
- `period_context`: date range and target date relevance.
- `function`: concise purpose.
- `cultural_context`: controlled vocabulary array.
- `style_profile`: roof, palette and construction grammar IDs.
- `coordinate_frame`: `CITY_CARDINAL` or `FORBIDDEN_CITY_LOCAL_ROTATED`.
- `local_anchor`, `world_anchor`: integer/floating-point values with rounding policy.
- `bounds`: min-inclusive/max-exclusive X/Z/Y bounds where known.
- `orientation_degrees`: bearing of local north relative to geographic north.
- `geometry_confidence`: `SOURCE_MAPPED`, `APPROXIMATE`, `DESIGN_PROPOSAL`, `UNPLACED`.
- `source_refs`: provenance reference IDs.
- `design_status`: `PLANNED`, `RESEARCH`, `BLUEPRINT`, `PROTOTYPE`, `APPROVED`, `BUILT`, `QA_PASSED`.
- `dependencies`: IDs of road, water, wall, foundation and adjacent structures.
- `npc_anchor_zones`: existing NPC IDs or role categories; no new NPC model inferred.
- `notes`: uncertainty and review comments.

## 3. Example record

```json
{
  "id": "qing:forbidden_city/hall_of_supreme_harmony",
  "name_en": "Hall of Supreme Harmony",
  "name_zh": "太和殿",
  "pinyin": "Taihe Dian",
  "classification": "HISTORICAL_CORE",
  "parent_id": "qing:forbidden_city/outer_court",
  "period_context": "Qianlong-era Beijing, circa 1790; exact use to be period-reviewed",
  "function": "Principal ceremonial hall of the Outer Court",
  "cultural_context": ["BEIJING_QING_OFFICIAL"],
  "coordinate_frame": "FORBIDDEN_CITY_LOCAL_ROTATED",
  "local_anchor": {"u": null, "v": null},
  "world_anchor": {"x": null, "z": null},
  "orientation_degrees": 2.5,
  "geometry_confidence": "UNPLACED",
  "source_refs": ["REF-PALACE-MUSEUM-LAYOUT"],
  "design_status": "RESEARCH",
  "dependencies": ["qing:forbidden_city/taihe_gate", "qing:water/inner_golden_water_river"],
  "npc_anchor_zones": ["IMPERIAL_CEREMONY", "PALACE_GUARD", "COURT_OFFICIALS"],
  "notes": "Do not invent coordinates; place by historic map overlay and approved monumental layout."
}
```

## 4. ID namespaces

- `qing:district/*`
- `qing:forbidden_city/*`
- `qing:imperial_city/*`
- `qing:inner_city/*`
- `qing:outer_city/*`
- `qing:expansion/*`
- `qing:water/*`
- `qing:defence/*`
- `qing:underground/*`
- `qing:gameplay/*`

IDs must not be reused for a different structure after a move. A moved building retains its ID and increments geometry revision.

## 5. Status and change control

Do not mark `BUILT` when only a plan exists. Do not mark `QA_PASSED` based on a static JSON validator. A move requires geometry revision, updated bounds, clash checks, blueprint update, registry update, migration ADR if canonical location changed, and as-built evidence.

## 6. Coordinate precision

Keep the unrounded transformed coordinate and the snapped Minecraft block coordinate. Use one rounding algorithm across all polygons. Bounds are min-inclusive/max-exclusive. Do not calculate bounds by independently rounding each corner if this introduces one-block gaps or self-intersections.

## 7. Acceptance

- IDs unique and schema-valid.
- Every historical name and Chinese character reviewed.
- Every coordinate has a confidence label.
- Every landmark links to a parent precinct and source register.
- No record claims a historical coordinate based solely on a design proposal.
