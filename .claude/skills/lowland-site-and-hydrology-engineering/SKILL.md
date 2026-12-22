# Skill — Lowland Site & Hydrology Engineering

Use for terrain survey, site grading, rivers, canals, foundations and underground levels.

1. Read world and site masters.
2. Sample perimeter every 8 blocks and interior every 16 blocks.
3. Check relief <=6/128 and <=12/512; ordinary ground Y=60..68.
4. Record water level, bed depth, inlet, outfall, groundwater proxy and flood direction.
5. Calculate cut/fill and finished pad level.
6. Design drains, sealed lining, sump and maintenance access before basement.
7. Reject high-relief/mountain/alpine placement.
8. Deliver site report, sections and evidence.

Never flatten by truncating world height; use surveyed lowland preset/template and explicit cut/fill.


## v3.0 lowland construction rule
All project sites must follow `WORLD_LAYOUT_MASTER.json`: low-relief lowland only, nominal Y=64, no mountain/alpine terrain. Major structures require dimensioned plans, elevations, sections, site survey, drainage and material take-off.
