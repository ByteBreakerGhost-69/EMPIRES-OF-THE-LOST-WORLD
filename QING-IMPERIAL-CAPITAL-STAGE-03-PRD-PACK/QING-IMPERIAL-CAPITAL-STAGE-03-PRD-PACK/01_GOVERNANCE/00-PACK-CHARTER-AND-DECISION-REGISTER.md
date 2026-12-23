# 00 — Pack Charter & Owner Decision Register

## 1. Mission
Create a historically grounded, monumental, walkable and inhabited Qing imperial capital inspired by Beijing around 1790, using Minecraft-scale architecture and a clearly labelled expansion beyond the historical core. The Forbidden City is the symbolic and functional centre of the Stage 03 capital build.

## 2. Decisions explicitly made by the owner

| ID | Decision | Status | Implementation meaning |
|---|---|---|---|
| D-001 | Whole capital, not only Forbidden City | OWNER_APPROVED | Plan all major city layers within a 5,000 × 10,000-block envelope. |
| D-002 | Historical Beijing Qing core + expanded Beijing Qing | OWNER_APPROVED | Preserve historic spatial logic; add a clearly labelled planned expansion. |
| D-003 | Planned expansion around the historical city | OWNER_APPROVED | Expansion is planned and connected, not random sprawl. |
| D-004 | Layered defence | OWNER_APPROVED | Preserve historical walls/gates where appropriate and design an additional expansion perimeter. |
| D-005 | Monumental Forbidden City | OWNER_APPROVED | A larger Minecraft compound is allowed, but its exact final geometry remains subject to repository migration and drawing validation. |
| D-006 | Mixed density | OWNER_APPROVED | Dense markets; medium residential/government; monumental palace; open gardens and water landscapes. |
| D-007 | Main palace and ceremonial axis 2.2° west of geographic north (previously ~2.5°; superseded by ADR-005, Accepted 2026-12-23) | OWNER_APPROVED AS DESIGN DECISION | Applies to the axis line only. Building bodies, palace wall shape, city walls and streets are decided separately; do not rotate all city streets. |
| D-008 | Integrated water and landscape | OWNER_APPROVED | Water, moat, rivers, lakes, canals, wells and drainage are planned with buildings. |
| D-009 | Multicultural architecture according to function | OWNER_APPROVED | Beijing/Han official architecture remains dominant; other traditions appear in suitable cultural/religious contexts. |
| D-010 | Underground Treasury, History Hall and Archive | OWNER_APPROVED | Monumental public museum-style complex; distinct public, staff, official and imperial access. |
| D-011 | Museum chronology ends around Qianlong / 1790 | OWNER_APPROVED | Do not portray later history as already happened in the playable 1790 setting. Legends and debated claims are labelled. |
| D-012 | Terrain is lowland, nominal Y=64 | EXISTING PROJECT INVARIANT | Follow the current root `CLAUDE.md` and canonical world data. |
| D-013 | Keep existing 112 NPCs and original assets | EXISTING PROJECT INVARIANT | Reuse IDs and assets; preserve `.blend` sources and Stage 02 outputs. |

## 3. Design values proposed by this pack

These are implementation proposals, not owner-approved facts unless separately confirmed:

- City-local coordinate envelope `[0,5000) × [0,10000)`.
- Proposed local-to-world translation `(21500,-5000)` for the Bedrock envelope.
- Proposed Forbidden City centre local `(2600,3275)`, size 1,200 × 1,550 blocks.
- Main axis 2.2° west of north (ADR-005; the original proposal was 2.5°), with cardinal city grid.
- Proposed perimeter offset of 80–100 blocks inside envelope edges.
- Proposed water level around Y=62, subject to canonical terrain/hydrology rules.
- Proposed four-level museum concourse/archive/treasury concept. Actual floor levels, excavation depth and exact plan are not approved until survey and world-build-limit verification.

## 4. Historical truth policy

Use three explicit labels:

1. `HISTORICAL_CORE`: an actual historical site, institution, building or urban relationship supported by references.
2. `EXPANDED_CANON`: an invented but historically plausible addition for the Minecraft world.
3. `GAMEPLAY_FACILITY`: a gameplay building/system added to support NPC schedules, trade, storage, maintenance or quests.

A real historical name does not automatically verify a specific block coordinate, room layout, 1790 use, or building reconstruction. Exact placement requires a mapped source or a documented design decision.

## 5. Out of scope

- Mongol settlement construction and Mongol systems; preserve existing project artifacts without modifying them.
- Player economy, market trade, NPC life simulation and quest implementation are later stages; Stage 03 provides spatial anchors and building spaces only.
- Shader implementation, full terrain/world generation and mass city construction before prototype acceptance.
- Invented historical claims, invented official buildings, or false archival provenance.

## 6. Approval gates

`G0` Repository audit and legacy conflict report.  
`G1` Owner approval of local/world mapping, capital boundaries and Forbidden City anchor.  
`G2` Owner approval of the top-down plan and landmark positions.  
`G3` Site survey, elevation, water and foundation acceptance.  
`G4` A 128×128 or 256×256 prototype and one representative building pass in the actual game.  
`G5` District construction batches begin only after prior gates pass.
