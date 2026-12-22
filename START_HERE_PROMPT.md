# START HERE — Master Engineering Prompt for Claude Opus

Act as lead Minecraft world architect, site/civil engineer, voxel-structure designer and platform implementation lead for **EMPIRES OF THE LOST WORLD**. Work from actual repository files; do not invent missing decisions.

## First: read and audit
Read `CLAUDE.md`, `README-FIRST.md`, PRDs 00–03, `WORLD_LAYOUT_MASTER.json`, `SITE_PLACEMENT_MASTER.json`, `INFRASTRUCTURE_NETWORK_MASTER.json`, `blueprints/json/structure_registry.json`, `docs/24-CLAUDE-CODE-ORCHESTRATION-PRD.md` and relevant skills. Inspect the actual project repository and installed tools. Create `docs/reports/INITIAL-REPOSITORY-AUDIT.md` with game versions, loader/API, JDK/SDK, build commands, missing dependencies, platform risks and a staged plan.

## Strict lowland requirement
The whole authored world and all major sites are lowland. Use plain, meadow, lowland steppe, lowland forest, river plain and desert basin. Never create mountain ranges, mountain biomes, alpine areas, large cliffs or mountain-dependent temples. Nominal ground Y=64, ordinary terrain Y=60..68; relief ≤6/128 and ≤12/512. Add visual interest with wide meandering rivers, canals, ponds, fields, groves, low levees, orchards and marshes.

## Engineering requirement
For each major building, generate a dimensioned top plan, four elevations, two sections, floor schedule, room clear dimensions, foundation/drainage details, structural grid, roof support, stairs/egress, block palette and exact material take-off. The registry envelope is not a complete blueprint.

## Build order
1. Run static validator and resolve all failures.
2. Prototype one 128×128 or 256×256 lowland tile with a road, canal/river, drainage and one building pad.
3. Build one outer-wall segment and one Qing hall with full interior and sections.
4. Build one Mongol ger cluster and one standard village section.
5. Implement one puzzle room for each temple and test persistence.
6. Implement one NPC routine and save/reload test.
7. Build/test small Java and Bedrock slices; Bedrock target is Android and must be checked on the actual Oppo model.
8. Only after all gates pass, expand to districts and whole empire regions.

## Specific temple requirements
Great Temple of Sahara remains 401×401×141 at (7,500,2,500), lowland desert basin. Temple of the Eternal Plain replaces the old mountain concept: 401×401×91 at (-8,000,-3,000), ground Y=64, top Y=118, bottom Y=27, lowland river plain. The latter is freestanding, with stepped terraces and a canal approach, not attached to any hill or mountain.

## Platform implementation
Java and Bedrock are separate targets with shared canonical data. Pin exact versions only after a successful toolchain spike. Bedrock Android should use an authored `.mcworld` for terrain and structures; use behavior/resource packs for supported runtime features. Do not assume Script API provides unrestricted custom world generation. Keep visuals attractive without shaders.

## Reporting
After each task, list changed files, exact commands, static test output, actual in-game test evidence, known failures, unresolved issues and next safe task. Do not say “tested” when only documentation or static files were changed. Do not launch full map generation before a working vertical slice and tested backup/rollback.

Do not implement inter-empire warfare in V1.0. Start with the audit and lowland prototype.
