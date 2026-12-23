# 11 — Site Survey, Construction & Generation PRD

## 1. Mission
Translate approved plans into safe, measurable, reversible Minecraft construction batches. Claude Code must operate as a design-and-build coordinator, not a one-shot map generator.

## 2. Mandatory order

1. Repository audit and owner migration approval.
2. Historic map overlay and landmark confidence review.
3. Parcel/site survey and protected-block inventory.
4. Terrain, elevation, water-table proxy and outfall review.
5. Combined surface/subsurface clash check.
6. Dimensioned blueprint set and room schedule.
7. Materials/block palette and exact take-off.
8. Dry-run placement and diff report.
9. Backup checkpoint.
10. Construction by deterministic small batch.
11. Geometry/path/water/save-reload QA.
12. As-built capture and manifest commit.

No step may be skipped for a major building.

## 3. Site survey

For a major building, sample its perimeter every 8 blocks and interior at no coarser than 16-block spacing. Record X/Z/Y, material, slope, existing water, obstructions, nearby structures, existing player modifications, nearest outlet, cut/fill and foundation datum. For a district use a terrain grid at 16×16 or finer. Follow the root repository's lowland requirements and current site-survey PRD; do not make mountains, high cliffs or a full-world flat platform.

## 4. Structure drawing package

For each major structure:
- dimensioned site plan with origin and north arrow;
- floor plan for every occupied level;
- four elevations;
- two sections minimum;
- roof plan and eaves/ridge dimensions;
- foundation/terrain section;
- column/beam grid and structural support;
- room and door/window schedule;
- material schedule and exact material take-off;
- access class and NPC route anchors;
- Java/Bedrock palette substitution if both profiles are supported.

An envelope or top-down diagram alone is not a construction-ready blueprint.

## 5. Voxel and platform implementation

- Build a canonical structure definition from a local coordinate origin.
- Generate Java and Bedrock outputs through separate tested adapters where supported.
- Confirm current game versions, world height, blocks and APIs from actual target environment; do not assume latest platform APIs.
- Use deterministic block placement and stable structure seeds.
- Keep custom assets and NPC source assets separate from generated structures.
- Avoid large always-running tick processes for city construction.

## 6. Batch strategy

- Planning grid: 250×250 blocks.
- Minecraft chunk: 16×16 blocks.
- Large structures are split into chunk-safe deterministic batches.
- Each batch has a stable `batch_id`, local/world bounds, source blueprint revision, backup ID, status, expected block count, protected-region policy and checksum.
- Each batch is idempotent: rerun must not duplicate or damage the already committed build.
- Batch states: `PLANNED`, `STAGING`, `VALIDATING`, `COMMITTED`, `FAILED_RETRYABLE`, `ROLLED_BACK`.
- Do not mark a batch committed until block/metadata verification succeeds.

## 7. Player-build protection and rollback

- Never generate on the sole world save without a verified backup.
- Detect player-modified/protected blocks where feasible.
- If exact diff/protection is not supported, do not destructively regenerate an occupied region; use a duplicate world or additive migration only.
- Keep at least two known-good backups before a major migration.
- Test restore on a clean duplicate.
- Record all changed block bounds and file checksums.

## 8. Performance and staging

- Prototype one 128×128 or 256×256 lowland tile, including one street, one courtyard structure, one water crossing and one drainage feature.
- Prototype one complete representative imperial hall with roof and interior before making many halls.
- Build one district parcel end-to-end before scaling.
- Benchmark chunk generation time, block count, memory, client FPS and entity/pathing performance.
- Use no-shader baseline as the minimum visual quality.

## 9. Acceptance

- No major structure lacks surveyed site data and dimensioned drawings.
- No unapproved collision with water, walls, roads, player blocks or subsurface space.
- A second generation run changes no already committed blocks unexpectedly.
- Backup restore and interrupted-batch resume both pass.
- All material totals come from actual voxel geometry, not footprint guesses.
- Each completed batch has as-built screenshot, block report and test log.
