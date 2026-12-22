---
name: minecraft-bedrock-engineering
description: Implement Bedrock world, behavior/resource packs and supported Script API.
---

# Minecraft Bedrock Engineering Skill

## Use when
Working on Bedrock `.mcworld`, `.mcaddon`, `.mcpack`, behavior/resource packs or scripts.

## Procedure
1. Read PRD 13 and verify target stable Bedrock/API docs for selected release.
2. Use officially supported pack/script capabilities only. Do not assume Java-only mod features.
3. Pin manifest/module versions and unique UUIDs. Validate references and pack dependency order.
4. Batch work; avoid per-tick world scans, unbounded loops, excess entity queries and excessive ticking areas.
5. Prototype all complex AI/interaction on target device before building a system around it.
6. Build lower entity/decor density profile for Android while keeping core progression.
7. Provide standard rendering fallback when Vibrant Visuals/PBR is unavailable.
8. Test actual import on clean Bedrock client and device; preserve world save on upgrade.

## Never
Do not use preview APIs in release without explicit approval; do not claim universal shader support; do not port Java mechanics by assumption.


## v3.0 lowland construction rule
All project sites must follow `WORLD_LAYOUT_MASTER.json`: low-relief lowland only, nominal Y=64, no mountain/alpine terrain. Major structures require dimensioned plans, elevations, sections, site survey, drainage and material take-off.
