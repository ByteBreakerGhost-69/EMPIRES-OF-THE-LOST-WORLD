# Architectural Engineering Standards

## Dimensional conventions
Every structure uses external plan envelope X width × Z length, in Minecraft blocks. The registry `height` is the declared design-height value for that archetype; `peak_height` records the highest point above the site datum where applicable. Actual physical vertical bounds are always given separately as min-inclusive/max-exclusive Y. Compute total physical vertical span as `max_y_exclusive − min_y_inclusive`. Footprint area = W×L. GFA is the sum of occupied floor polygons. NFA excludes walls, shafts, stairs and voids. Envelope area/volume is not floor area or material quantity.

## Drawing package
Major structures require: site plan, dimensioned floor plans for each occupied level, north arrow, origin and grid, four elevations, two sections, roof plan, foundation/terrain section, room schedule, material schedule and construction sequence. Secondary assets require plan, two elevations and section if multi-level.

## Spatial and structural rules
Typical residence clear height 5–7 blocks, civic 7–10, ceremonial halls 9–15. Primary public entrance ≥5 wide, secondary ≥3, main route ≥5, service route ≥3. Long spans need explicit column/beam/roof support. Roof plan defines eaves, ridge, pitch, overhang and drainage.

## Terrain and drainage
Foundations begin after site survey and outfall confirmation. Basement includes perimeter drain, waterproof lining, sump and service access. Default excavation clearance is at least 16 blocks above the verified world minimum. The Imperial Vault has a specifically documented 8-block exception which requires an approved ADR, target-version verification and a successful excavation/rollback prototype before it may be built. Roads maximum grade 1:16 and preferred 1:32. Protect natural water routes.

## Quality
Every major structure requires exact voxel/material take-off, player/NPC path test, collision inspection, backup, generation manifest and real-game as-built measurement. A bounding box is not an executable blueprint.
