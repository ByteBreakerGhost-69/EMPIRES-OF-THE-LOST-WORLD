# 04 — Qing Capital Masterplan PRD

> **Partly archived (ADR-016 and ADR-017, 2026-12-23).** The old Forbidden City and outer wall described here are ARCHIVED_LEGACY and must not be built. Other sections stay in force until the Stage 03 masterplan is approved.

**Status:** Proposed engineering baseline v2.0 · **Scope:** shared world design, Java and Bedrock profiles · **Units:** Minecraft blocks (1 block is a game-space unit, not a claim of historical metres).

## 1. Purpose and experience
Build a legible, navigable Qing-inspired imperial capital that feels like a functioning capital rather than a single giant palace façade. The capital must show hierarchy: outer defence → civic/administrative districts → inner palace city → ceremonial north–south axis → private imperial precinct. The design is an informed artistic reconstruction, not a claim to reproduce one exact historical survey.

## 2. Canonical envelope and datum
The world layout file `../WORLD_LAYOUT_MASTER.json` is the single coordinate source of truth. Qing centre is **(X=24,000, Z=0)**. Java region is **10,000 X × 30,000 Z** (X 19,000–28,999; Z −15,000–14,999). Bedrock region is **5,000 X × 10,000 Z** (X 21,500–26,499; Z −5,000–4,999). The capital's principal compound is **4,001 × 3,201** centred on the Qing datum, i.e. area **12,807,201 blocks²**. The spawn is at (0,0) on safe terrain; keep major structure footprints outside the 1,024-block spawn exclusion zone.

**Orientation:** north is −Z; south is +Z; main ceremonial axis runs south-to-north. All bounding boxes use inclusive minimum and exclusive maximum coordinates. Every generator must use this convention to avoid off-by-one errors.

## 3. District land-use schedule
The capital outer compound is a planning envelope, not a uniformly filled build. Reserve target land allocations (percentage of the compound's 12,807,201-block land area): palace and ceremonial core 24%; civil administration 12%; military and logistics 11%; residential quarters 14%; market and craft 9%; gardens, lakes and parks 16%; temple and ritual precincts 5%; roads, squares, buffers and service corridors 9%. These are land-use targets and must sum to 100%; adjust the JSON registry and record an ADR if terrain constraints require a change. Avoid filling every parcel: create visual breathing room and topographic variation.

## 4. Primary districts
1. **Imperial palace precinct:** 1,201 × 901-block master compound; nested walls, gates, courtyards, axial halls and restricted inner courts.  
2. **Ceremonial approach:** broad processional avenue 41 blocks wide, with 13-block central stone carriage lane, 4-block pedestrian promenades on each side, planted/ornamental margins and gate plazas.  
3. **Civil administration:** 17–31-block-wide office compounds, each with reception court, offices, records room, staff courtyard, rear service entrance and roof access.  
4. **Military district:** barracks, drill yard, armory, stable, infirmary, supply depot and command hall; separate civilian access from restricted stores.  
5. **Market/craft district:** small lots in modular 17×25, 25×33 and 33×41 footprints; mix of workshops, covered stalls, inns and warehouses.  
6. **Residential districts:** lane hierarchy 7/11/15 blocks wide, courtyards, drainage, wells and public squares.  
7. **Garden/lake district:** irregular shorelines, bridges, pavilions, stone paths, islands, tree groups and service paths.  
8. **Temple and memorial precinct:** layered courtyards, bell/drum towers, prayer halls and quiet gardens.

## 5. Road and movement standards
Primary avenues: 41 blocks; secondary boulevards: 25 blocks; district streets: 15 blocks; residential lanes: 7–11 blocks; service alleys: 5 blocks. Keep a 2-block shoulder or drainage strip where the street context requires it. Use raised crossings and gate forecourts to communicate thresholds. Main pedestrian routes must never terminate into solid walls; add gates, stairs, ramps or a clearly signposted alternative route. Provide accessible routes with stair-free alternatives wherever practical in Minecraft movement terms (slabs, ramps, switchback paths, water-free crossings).

## 6. Skyline and height hierarchy
The outer wall is 37 blocks high, gate/tower peaks up to 49. Major palace halls are 39–69 blocks. The history hall is capped at 45 blocks to remain visually subordinate to the most important ceremonial roofline while still being monumental. Secondary administrative buildings 17–29 blocks; market and ordinary homes 9–17 blocks; watch structures 25–37 blocks. Never make every roof equally tall. Keep a clear skyline hierarchy and preserve long views along the main axis.

## 7. Water, terrain and landscape
Before placement, sample terrain over the complete capital envelope. Produce a terrain report with min/median/max surface Y, slope bands, water bodies and unsuitable zones. Capital core may be graded, but the wider region must not become a flat platform. Use terracing with retaining walls and concealed drainage. Lakes need defined inlets/outlets or closed ornamental basins; avoid uncontrolled water updates. Tree palette and planting density must be deterministic by seed. Do not place large canopies where they block gate/hall sightlines.

## 8. Navigation and signage
Use visual landmarks at every 500–800-block travel interval inside the capital: towers, gates, plazas, pagodas or water features. Every major district gets a sign/wayfinding marker in Indonesian and English-ready translation keys. Use route colours and icon motifs consistently. Provide a player map legend without revealing the hidden empire coordinates before discovery.

## 9. Security and civilian circulation
Separate public, staff, military and restricted routes. Guards must not obstruct roads or trap civilians in courtyards. Every building has at least one normal entrance, one service/access route where needed, and fire/escape exits for large interiors. Keep patrol loops as navigable closed circuits. Do not make decorative bars or fences block required navigation.

## 10. Performance and generation constraints
Generate district-by-district, never as one synchronous placement burst. Keep structures modular and resumable. Major capital generation is an offline/pre-release authoring or staged world-generation task, not an always-running tick process. Bedrock uses reduced decorative detail and fewer ambient entities while retaining silhouette and essential landmarks. Store structure placement status by deterministic region key; generation must be idempotent and safe to restart.

## 11. Acceptance criteria
- All district footprints fit inside the canonical platform envelope with ≥32-block buffer from envelope edge unless the layout registry explicitly marks an edge feature.
- Land-use percentages total 100% (±1 percentage point after terrain adjustments).
- Main axis can be walked from south gate to northern ceremonial landmark without unintended dead ends.
- 100% of listed major sites have a top view, front elevation, side elevation, at least two sections, room/space schedule, material schedule and placement coordinates.
- No residential building is a facade-only shell: every designated interior has floor, roof, doorway, circulation and at least two functional rooms.
- 0 unintended water/lava leaks; 0 player block overwrites during in-world upgrades.
- A complete capital smoke test can be performed without command spam or entity drops.

## 12. Open engineering gates
Terrain Y datum and final seed are unselected until the prototype world is profiled. District percentage schedule is a design target, not an immutable historical claim. Any footprint change must update master JSON, registry CSV, drawings and tests in the same change set.
