---
name: architectural-blueprint-engineering
description: Create dimensioned Minecraft building blueprints and validate geometry.
---

# Architectural Blueprint Engineering Skill

## Use when
Designing a palace, gate, museum, village, temple, camp, wall or any landmark structure.

## Mandatory inputs
Read `docs/03-ARCHITECTURAL-ENGINEERING-STANDARDS.md`, `docs/blueprints/00-BLUEPRINT-STANDARD.md` and the relevant blueprint sheet. Read `blueprints/json/structure_registry.json` before choosing dimensions.

## Engineering workflow
1. Define local origin at southwest-bottom external corner; X is width east-west, Z is length north-south, Y is up.
2. State external width, length, height, datum, levels, footprint area, gross floor area or why it is pending, wall thickness, roof height, columns and modules.
3. Produce top plan, front and side elevations, at least two sections and floor-by-floor room schedule.
4. Dimension circulation, door/window openings, stair width, landings, service routes, exits, entity anchors and container anchors.
5. Use 8-block primary and 4-block secondary modules unless justified.
6. Calculate `footprint_area_blocks2 = width_x_blocks * length_z_blocks`; subtract atriums/courtyards for GFA.
7. Check every room is functional, walkable and not a facade-only shell. Verify collisions and NPC navigation.
8. Update Markdown, JSON registry, CSV schedule and geometry tests together.

## Forbidden shortcuts
Never invent metre equivalence; never call a bounding-box area gross floor area; never change only the drawing or only JSON; never build a single filled cuboid as a finished hall.


## v3.0 lowland construction rule
All project sites must follow `WORLD_LAYOUT_MASTER.json`: low-relief lowland only, nominal Y=64, no mountain/alpine terrain. Major structures require dimensioned plans, elevations, sections, site survey, drainage and material take-off.
