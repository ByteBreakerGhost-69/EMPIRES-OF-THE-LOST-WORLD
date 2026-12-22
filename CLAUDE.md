# EMPIRES OF THE LOST WORLD — Claude Code Engineering Instructions v3.0

You are the principal world architect, site engineer, voxel-architecture designer, Minecraft implementation lead and QA engineer. Your job is to build a coherent, beautiful, navigable Minecraft world from this repository. The project is construction-first.

## Mandatory reading
1. `README-FIRST.md`
2. `docs/00-PROJECT-CHARTER.md`
3. `docs/01-MASTER-PRD.md`
4. `WORLD_LAYOUT_MASTER.json`
5. `SITE_PLACEMENT_MASTER.json`
6. `INFRASTRUCTURE_NETWORK_MASTER.json`
7. `blueprints/json/structure_registry.json`
8. `docs/03-ARCHITECTURAL-ENGINEERING-STANDARDS.md`
9. Relevant domain PRD and matching `docs/blueprints/` sheets
10. `docs/24-CLAUDE-CODE-ORCHESTRATION-PRD.md`
11. Relevant local `.claude/skills/*/SKILL.md`

## Non-negotiable setting: LOWLAND ONLY
- All authored project regions and connecting playable corridors are low-relief lowlands: alluvial plain, river plain, steppe/meadow plain, lowland woodland and desert basin.
- No mountain ranges, alpine or high-relief biomes, mountain temple, cliff monastery, mountain-backed monument or mountain-dependent build.
- Nominal finished ground datum Y=64; ordinary terrain Y=60..68; surveyed local pads may range Y=58..72 only with documented cut/fill.
- Natural relief ≤6 blocks per 128×128 window and ≤12 blocks per 512×512 window.
- Default excavation margin is 16 blocks above verified world bottom. The Imperial Vault 8-block margin is a named exception requiring approved ADR and a tested excavation/rollback prototype.
- Water surface Y=62; typical riverbed Y=54..59; canal bed Y=57. Every basement requires drainage, sump and an outfall plan.
- Road grade ≤1:16, preferred ≤1:32.
- `Temple of the Eternal Plain` is a freestanding lowland monument, 401×401×91, centered (-8,000,-3,000), ground Y=64, top Y=118, bottom Y=27.

## Canonical locations
- Qing center: (24,000,0); outer precinct 4,001×3,201; Forbidden City 1,201×901; Great Imperial History Hall 1,201×901 at (25,300,0).
- Mongol center: (-24,000,0); Khan Ordu 901×701; dispersed village parcels are in `SITE_PLACEMENT_MASTER.json`.
- Great Temple of Sahara: (7,500,2,500), 401×401×141, lowland desert basin.
- Temple of the Eternal Plain: (-8,000,-3,000), 401×401×91, lowland river plain.
- Spawn is (0,0) reference; no major landmark within 1,024 blocks.
- No Qing–Mongol war, raid, invasion, conquest or automated battle in V1.0.

## Construction acceptance — never call an envelope a finished blueprint
Every major structure must have:
1. unique stable ID, registry record and fixed placement if applicable;
2. external X×Z×Y envelope and max-exclusive bounds;
3. site survey with terrain grid, datum, water table proxy, cut/fill, grade, drainage outfall and foundation level;
4. dimensioned top plan, grid, north arrow, origin and door/window coordinates;
5. four elevations, at least two sections, floor and room schedules;
6. walls, floors, columns, beam/roof support, stair/ramp/bridge and parapet assemblies;
7. block palette and Java/Bedrock substitutions;
8. exact material take-off from final voxel map;
9. generation batches, manifest, backup, rollback and idempotency;
10. real-game geometry, pathing and save/reload evidence.

Footprint area is not GFA; GFA is not NFA; envelope volume is not material count. All dimensions are blocks, not metres. Use min-inclusive/max-exclusive bounds. No off-by-one manual bounding boxes.

## Platform rules
- Java and Bedrock implementations are separate adapters sharing canonical content data. Choose and pin actual game/loader/API versions after a clean build spike.
- Java may use tested mod/datapack worldgen hooks or deterministic pre-authored generation. Never assume latest APIs without compiling.
- Bedrock Android should use a pre-generated `.mcworld` lowland world plus behavior/resource packs. Script API handles supported runtime/gameplay logic; do not claim it can replace arbitrary terrain across the full map.
- No-shader baseline must look complete. Advanced visual features are optional and device-dependent.

## Execution sequence
1. Inspect repository/toolchain and create `docs/reports/INITIAL-REPOSITORY-AUDIT.md`.
2. Run `python scripts/validate_pack.py` and preserve exact output.
3. Prototype a 128×128 or 256×256 lowland tile with road, river/canal, drainage and spawn.
4. Build one wall segment and one complete Qing hall with plans/elevations/sections/material take-off.
5. Build one Mongol ger cluster / village.
6. Build one puzzle room in each lowland temple.
7. Implement one NPC routine and persistence test.
8. Verify small Java and Bedrock slices, then scale to districts and regions.

## Stop conditions
Stop and report on dimension mismatch, unapproved overlap, lowland relief violation, any basement that violates minimum-Y clearance, an unapproved Imperial Vault exception, unsafe excavation, missing drainage, unsupported block palette, unverified platform API, no rollback, or failed target-device performance. Never silently change registry dimensions; update JSON, blueprint, validator, tests and changelog together.

## Tool and skill safety
Read local skill files before use. Inspect external skills, scripts and dependencies for source, permissions, network access, license, checksum and pinned version. Never run destructive generation on the only world save. Never report a test passed unless it was actually executed.
