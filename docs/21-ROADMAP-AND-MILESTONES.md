# Roadmap & Milestones — Construction-First

## Phase 0 — Repository and toolchain audit
Record exact Java/Bedrock versions, loader/API versions, JDK/SDK, actual Oppo device and GPU, build scripts, dependencies and existing assets. Create an initial repository audit. **Exit:** reproducible clean build/import smoke test or a precise blocker report.

## Phase 1 — Lowland geometry slice
Create 128×128 or 256×256 terrain tile with surveyed ground, a road, a canal/river, bridge/culvert, drainage and one building pad. **Exit:** relief and road-grade tests pass; water has outfall; tile imports on both selected platforms.

## Phase 2 — Architecture slice
Build one complete Qing hall with exterior, interior, dimensioned plan, four elevations, sections, roof support, palette and exact material take-off. **Exit:** as-built bounds and pathing match specification.

## Phase 3 — Settlement/life slice
Build one ger cluster, one Qing residential lane, a small service structure and one NPC routine. **Exit:** routine advances and state persists after save/reload.

## Phase 4 — Exploration slice
Build one puzzle chamber in each lowland temple, with checkpoints, reset and exactly-once reward. **Exit:** 50 fail/reset loops without softlock.

## Phase 5 — District scale
Expand capital precinct, palace, museum, Mongol Ordu, villages, routes and hydrology. **Exit:** no unapproved overlaps, no lowland violations, generation rollback passes.

## Phase 6 — Region scale
Generate larger authored regions in chunk batches. **Exit:** performance soak, save integrity, walkthrough and as-built QA pass.

## Gate policy
No full-region generation while P0 geometry/data/build/import/recovery failures remain open. Keep tests NOT_RUN until executed.
