# 14 — Technical Architecture and Data Contracts

## 1. Layer model
1. **Canonical content layer:** IDs, dimensions, schedules, role definitions, museum records, puzzle state machines and edition matrices. 2. **Simulation domain:** settlement economy, NPC schedule state, quest progression and world events. 3. **Platform adapter:** Java loader/datapack integration or Bedrock behavior/resource pack/Script API. 4. **Presentation layer:** models, textures, signs, books, UI and shaders. 5. **Persistence:** world save data, schema versions and recovery ledger. 6. **Build/release:** manifests, packaging, provenance reports and test evidence.

## 2. Data contract rules
- Use stable snake_case IDs with namespace, e.g. `eotlw:qing/forbidden_city/meridian_gate`.
- Coordinates and extents use integer blocks; bounding boxes are min-inclusive/max-exclusive.
- Footprint is `size_x * size_z`; report area in `blocks2`.
- Height is measured from an explicit local datum; include `base_y_rule` and `max_height_blocks`.
- Do not encode coordinates as ambiguous arrays without axis labels.
- Every schema is versioned and validates required fields, enum values and references.
- Platform-specific fields belong in `java` or `bedrock` adapters, not in shared semantics.

## 3. Required schemas
Structure blueprint, district node, settlement node, NPC archetype, NPC persistent state, puzzle state, museum exhibit, localization entry, asset provenance, transaction ledger, world-region state and build manifest. The package contains starter schemas/templates; Claude must validate and expand them before implementation.

## 4. Determinism
Use seeded deterministic placement with seed derived from world seed + stable structure ID + region key. Randomness must not change after unrelated structures are added. Store generator version and source hash in placement metadata. Re-run must be idempotent: if the structure is already committed, no second placement occurs.

## 5. Event contracts
Events include `world_region_generated`, `settlement_interval_advanced`, `npc_spawned`, `npc_despawned`, `trade_committed`, `puzzle_state_changed`, `atlas_unlocked`, `save_checkpoint_created` and `migration_completed`. Events must carry schema version, world ID, entity/region key, game time and idempotency key. No direct event may trigger inter-empire conflict in v1.0.

## 6. Error policy
Errors are classified recoverable, retryable, degraded-mode and fatal. Log stable error code, scope, platform, schema version and recovery action. Do not log player personal data or secrets. Repeated errors use capped retries and circuit-breaker/degraded mode. A failed region generation must remain marked uncommitted and restartable.

## 7. Acceptance criteria
- JSON schemas validate every committed sample record.
- All structure footprints pass area and world-envelope checks.
- Repeated generation with same seed yields identical output metadata.
- A failed operation can be retried without duplicate reward, NPC or structure.
- No Java-only or Bedrock-only identifier appears in shared core data unless namespaced as platform adapter.
