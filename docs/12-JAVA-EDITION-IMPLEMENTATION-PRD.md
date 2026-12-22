# 12 — Java Edition Implementation PRD

## 1. Target selection gate
Do not hardcode Minecraft/loader/JDK versions in this PRD. Before implementation, record the selected Minecraft Java release, loader (Fabric or NeoForge), Java runtime/toolchain, mappings, API versions, build tool and compatible client/server dependencies in `release/BUILD-MATRIX.md`. Choose one primary loader for V1.0 to avoid duplicate maintenance. Revalidate current developer docs at project start and before each release.

## 2. Deliverable layers
- world/save template and initial world configuration;
- mod JAR (custom logic/entities/systems where needed);
- datapack (recipes, loot, functions and data-driven content where appropriate);
- resource pack (models, textures, audio, language and UI assets);
- optional shaderpack/profile guide as a separate, non-required enhancement;
- world-generation/structure assets and migration tools;
- developer and player documentation.

## 3. Architecture
Separate platform-independent content definitions (JSON/YAML/CSV where validated) from Java runtime adapters. Java-specific code must not leak into shared content schemas. Define worldgen as deterministic region/structure placement, with feature priority, biome constraints, dimension/build-height checks and structure bounding boxes. Avoid re-generating modified structures after player construction.

## 4. Performance and server compatibility
Support both integrated single-player and dedicated server if feasible; document excluded server features if not. No client-only dependency in server startup. Bound entity counts, pathfinding, block updates and chunk tickets. Chunk loading must be opt-in, short-lived and strictly capped; default design should not force-load remote empire regions. Keep world generation asynchronous only where the game API permits safe off-thread work; otherwise batch on sanctioned generation hooks.

## 5. Compatibility matrix
Test target version with clean vanilla profile, selected loader, server mode, resource pack, datapack, shader optional and multiplayer join. Record supported client Java runtime and required mods. Define a hard compatibility policy: unsupported versions are not silently accepted.

## 6. Data migration
Every persistent data schema has version and migration function. Older saves must either migrate safely or show a clear incompatibility message with backup instructions. Never silently delete unknown data. Keep worldgen and entity UUID migration tests.

## 7. Acceptance criteria
- Clean install path documented and reproducible.
- Build succeeds from source using pinned dependencies and lockfiles.
- Test world opens in selected target version and creates no fatal errors.
- No forced-load policy causes a remote-region chunk ticket leak.
- 30-minute loaded capital and steppe test meets PRD 18 targets on defined reference hardware.
- Single-player and dedicated-server support status is explicit.
