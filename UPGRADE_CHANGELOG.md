# Upgrade Changelog — v3.0

## Project direction
Rebuilt the specification as a construction-first world engineering pack. The project is about architecture, lowland terrain, infrastructure, settlements, NPC life, exploration, world generation and platform implementation.

## Lowland setting
- Established `Temple of the Eternal Plain` as a freestanding lowland monument.
- Set all authored project regions and corridors to low-relief terrain: plains, steppe, meadow, lowland forest, river plain and desert basin.
- Added Y=64 nominal datum, ordinary ground range Y=60..68, relief caps, water levels, road-grade targets, site survey and drainage requirements.

## Engineering
- Added fixed site placements and max-exclusive bounds.
- Maintained 38 structure archetypes and updated temple dimensions/Y coordinates.
- Set the Imperial Vault to four underground levels, 120 block-layers deep, ending at Y=-56 with an 8-block nominal safety margin above Y=-64; target-version build height must be verified before excavation.
- Added lowland route, hydrology, construction sequencing, material take-off, as-built and QA evidence requirements.
- Replaced obsolete scope documents with infrastructure and construction-delivery PRDs.

## Claude Code workflow
- Rewrote `CLAUDE.md`, README and start prompt.
- Added three lowland/voxel construction skills; 16 local skill files are included.
- Strengthened static validation and acceptance tests.

## Legacy archive, 2026-12-23
- ADR-016 and ADR-017: the old Forbidden City compound with its six structures and the old outer wall are marked `ARCHIVED_LEGACY` and not buildable. No coordinate, dimension or blueprint text was changed or removed.
- The validator now checks that archived records keep their original values.

## Jingren Gong, 2026-12-25
- ADR-018: the owner fixed the place of Jingren Gong at (24009, -2359), the centre block of its main hall, with an area of 79 × 95 blocks. The numbers live in `08_DATA/FORBIDDEN_CITY_PLACEMENT_MANIFEST.json` of the Stage 03 pack. The master JSON files are unchanged.
- Mod 0.8.0 builds in the production world only with a permit for one building. With the owner's permission for one attempt, Jingren Gong revision 3 was built there: 40,197 blocks, all equal to the blueprint, nothing changed outside its footprint.

## Construction pipeline for further buildings, 2026-12-25
- Mod 0.9.0 and its tools build beside buildings that already stand. Every site is checked against what stands and what is planned; an older building is never covered or moved.
- A production permit holds for one run of the game and leaves the world when the work begins, so a crash always leaves the world locked. The result of a rollback is decided by comparing blocks.
- Rehearsed with a simulated second building in copies of the production world. Nothing was built there and no permission was given.

## Status honesty
This ZIP is a design/engineering specification, not a built Minecraft world. JSON and geometry checks do not demonstrate successful game import, mod compilation, Script API compatibility, FPS, persistence or visual playtesting. Those must be tested separately.
