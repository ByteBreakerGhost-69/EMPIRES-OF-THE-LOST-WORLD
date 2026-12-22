# Blueprint Standard — Required Drawing Set

Every major structure is delivered as a dimensioned block-engineering package. **All dimensions are blocks, not metres.** Give local origin `L(0,0,0)` at the southwest-bottom external corner. Local +X east, local +Z south, +Y up. Building envelopes use min-inclusive/max-exclusive coordinates.

## Required sheets
- `A`: site plan/top view with overall external X/Z dimensions, setbacks, adjacent roads, entrance orientation, north arrow and world/local transform.
- `B`: front elevation with total height, eaves/ridge heights, floor datums, steps, portals, roof overhang and tower heights.
- `C`: side elevation with length, secondary heights, balconies/bridges and roof section.
- `D1/D2`: at least two cross-sections showing floor-to-floor heights, wall thickness, roof build-up, atrium/void and underground depth.
- `F`: each floor plan with room IDs, clear dimensions, doors, windows, columns, furniture, circulation and accessible route.
- `S`: structural/module grid, foundations, retaining walls, supports, lintels, stair and bridge dimensions.
- `M`: material/colour schedule and approximate block quantities, plus Bedrock/mobile substitutions.
- `L`: lighting, entity anchors, container/interaction anchors, exits and hazard zones.

## Dimension definitions
`width_x_blocks` is east-west external width; `length_z_blocks` is north-south external length; `declared_height_blocks` is the archetype design-height value; `peak_height_blocks` records the highest point above the site datum when applicable. Actual full physical vertical bounds must always be separately recorded as min-inclusive/max-exclusive Y. Calculate `vertical_span_blocks = max_y_exclusive − min_y_inclusive`; this includes basements and below-grade structures. `footprint_area_blocks2 = width_x_blocks * length_z_blocks`. `gross_floor_area_blocks2` is the sum of enclosed walkable floor polygons; do not multiply footprint by floor count when atriums, courtyards, terraces, roof voids or non-walkable machinery exist. `usable_floor_area` excludes walls, columns, shafts and voids.

## Design modules
Primary grid 8 blocks, secondary 4 blocks, detail 1 block. A deviation is valid only if recorded in blueprint notes. Main corridor ≥5 clear blocks, principal public corridors 7–11; ordinary interior clear height ≥4, ceremonial volume according to section. Doorways must not intersect columns. Stairs are ≥3 blocks wide (5 in major ceremonial routes), with landings every 7–9 vertical blocks where the chosen stair geometry requires.

## Mandatory checks
1. Dimensions and calculated area match registry and CSV. 2. All parts fit the outer envelope. 3. No room is a facade-only shell. 4. Entrances are reachable from public route. 5. Doors, stairs and hitboxes have collision clearance. 6. Roof is complete and structurally readable. 7. All NPC service/patrol paths pass route tests. 8. Platform substitutions preserve silhouettes and collision. 9. Drawings, JSON and tests update together in one commit.
