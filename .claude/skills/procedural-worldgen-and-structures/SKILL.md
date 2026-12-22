---
name: procedural-worldgen-and-structures
description: Generate deterministic, bounded, resumable structures and terrain.
---

# Procedural Worldgen and Structures Skill

## Use when
Building world regions, structure templates, terrain placement or scripted generation.

## Procedure
1. Load coordinates from `WORLD_LAYOUT_MASTER.json`; do not duplicate coordinates in code.
2. Load dimensions from `blueprints/json/structure_registry.json`.
3. Validate world bounds, biome, build height, slope, water, protection radius and clearance before generation.
4. Generate in bounded batches with deterministic seed derived from world seed + stable structure ID + region key.
5. Run dry-run and preview; backup; stage; validate; commit.
6. Track state `PLANNED/STAGING/VALIDATING/COMMITTED/FAILED_RETRYABLE/ROLLED_BACK`.
7. Make generation idempotent and restartable. Keep player-modified blocks untouched.
8. Record structure hash, generator version, placement bounds and evidence.

## Never
Do not perform giant synchronous placement in a live tick; do not rerun committed builds blindly; do not replace terrain or player blocks without an approved reset-world workflow.


## v3.0 lowland construction rule
All project sites must follow `WORLD_LAYOUT_MASTER.json`: low-relief lowland only, nominal Y=64, no mountain/alpine terrain. Major structures require dimensioned plans, elevations, sections, site survey, drainage and material take-off.
