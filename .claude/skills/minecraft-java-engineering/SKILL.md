---
name: minecraft-java-engineering
description: Implement and test the Java Edition mod, datapack and resource pack.
---

# Minecraft Java Engineering Skill

## Use when
Working on the Java Edition implementation.

## Procedure
1. Read PRD 12 and current Fabric/NeoForge official docs. Choose one primary loader for v1.0.
2. Record exact Minecraft, loader, JDK, mappings, build system and dependency versions in `release/BUILD-MATRIX.md` before coding.
3. Keep common content schemas independent from Java runtime adapter.
4. Use deterministic worldgen and safe structure registry; do not force-load remote regions by default.
5. Separate client-only resources from server runtime. Test integrated and dedicated server if claimed supported.
6. Add schema migration for persistent data and tests for unload/reload.
7. Build from clean checkout and pin dependencies.

## Evidence
Report actual compile/test command, game version, loader and runtime. Do not claim current compatibility from memory.


## v3.0 lowland construction rule
All project sites must follow `WORLD_LAYOUT_MASTER.json`: low-relief lowland only, nominal Y=64, no mountain/alpine terrain. Major structures require dimensioned plans, elevations, sections, site survey, drainage and material take-off.
