# Secondary Structure Kit — Standard Dimension Families

These are reusable block-engineering templates. All values are Minecraft blocks and proposed game-space dimensions, not historical survey data. The local blueprint centre is placement-dependent; the registry's `center_x`/`center_z` are null for reusable types. The generator must position them via a settlement/district node and transform, never guess a world coordinate.

| Structure | Width X × Length Z | Footprint blocks² | Height | Levels | Internal programme |
|---|---:|---:|---:|---:|---|
| Qing administrative compound | 101×81 | 8,181 | 29 | 2 | reception court, offices, records, meeting room, staff room, service yard |
| Qing barracks compound | 121×91 | 11,011 | 25 | 2 | sleeping bay, mess, armoury, briefing, wash, command office; drill yard external |
| Qing courtyard residence | 33×41 | 1,353 | 17 | 2 | 9×13 court, family room, kitchen, store, 2–3 upper rooms, service access |
| Qing urban shop | 17×25 | 425 | 11 | 1 | shopfront 9×11, work counter, stock room, rear service door, optional loft |
| Qing records archive | 61×41 | 2,501 | 25 | 2 | reception, reading hall, secure stacks, registry desk, restricted archive |
| Qing district watchtower | 17×17 | 289 | 31 | 3 | ground guard room, mid-level equipment deck, upper lookout, roof canopy |
| Qing garden pavilion | 25×25 | 625 | 19 | 1 | open central platform 13×13, four access sides, optional bench/screen alcoves |
| Qing stone bridge | 41×9 | 369 | 13 | 1 | 5-wide deck, 2-block side parapets, 1-block edge/trim; verify river clearance |
| Qing multi-tier pagoda | 41×41 | 1,681 | 53 | 5 | 5 walkable gallery tiers, 5-wide central stair/ladder core, roof galleries |
| Qing supply warehouse | 41×33 | 1,353 | 15 | 1 | loading bay 9×7, sorting aisle 5 wide, storage bays, secured rear door |
| Qing military infirmary | 61×41 | 2,501 | 19 | 2 | reception, treatment bay, 4–6 recovery rooms, medicine store, staff courtyard |
| Mongol seasonal camp | 201×201 | 40,401 | 18 | 1 | 3–8 gers, cook/fire zone, animal pen, cache, watch point |
| Mongol military camp | 301×301 | 90,601 | 31 | 1 | command ger, troop tents, horse line, training area, supply, medical tent |
| Mongol horse exercise yard | 151×101 | 15,251 | 9 | 1 | open exercise field, 5-wide gate, water trough, tack shelter |
| Mongol steppe shrine | 25×25 | 625 | 15 | 1 | sheltered gathering/quiet space, approach path, low visual profile |
| Mongol messenger post | 21×21 | 441 | 17 | 2 | ground rest room, message store, tack corner, upper lookout deck |
| Qing secondary gatehouse | 41×31 | 1,271 | 23 | 2 | two controlled side passages, guard desk, upper watch room, stair and store |

## Standard interior and dimensional rules

### Administrative compound — 101×81×29
Outer wall nominal 5 blocks; ground floor clear height 7, upper floor 6; courtyard target 25×17. Office rooms 9×11 minimum; records room 13×17; meeting room 17×21; principal route 7 wide; service corridor 3–5 wide. Two independent exits.

### Barracks — 121×91×25
Sleeping bay modules 9×13 per small squad; central aisle 7 wide; mess 17×21; armoury 13×17 with restricted access; briefing room 17×17; wash room 9×13. Keep bunk/bed collision clearance. Yard and drill ground are outside this envelope and separately registered.

### Courtyard residence — 33×41×17
Court open-to-sky 9×13; rooms arranged around court. Ground rooms 7×9 or 9×11 clear; kitchen isolated from bed area; upper rooms reached by stair 3 wide. Roof must enclose rooms while leaving courtyard open. Provide street entrance and service door.

### Shop — 17×25×11
Streetfront 9×11 with visible counter, remaining width for display/work and storage. Rear service door. Doorway at least 3×5; clear aisle 3 wide. Optional loft is storage, not an extra residential floor.

### Archive — 61×41×25
Reading hall 21×25, stacks aisle 5 wide, individual secure rooms 9×13, upper gallery around central void if included. Limit shelves/containers to tested entity/block-state count. Document access class for each room.

### Watchtower — 17×17×31
Core 5×5 stair or 3-wide ladder route; floor datums +0, +10, +20; lookout parapet at +25; roof/ridge up to +31. Provide 360-degree sightline and guard egress.

### Garden pavilion — 25×25×19
Raised floor +2; columns around a 13×13 clear central platform; eaves +11, ridge +19. At least 3 open sides and 4 approaches. Do not enclose into a conventional house.

### Stone bridge — 41×9×13
Width is 41 along the span, 9 across the deck; clear walking deck 5 wide, parapets 2 high. For a longer river, join modular 41-block spans with piers and a new registry record. Measure water high line and entity navigation before placement.

### Pagoda — 41×41×53
Five accessible galleries, each 7–8 vertical blocks apart; central core 5×5; principal gallery ring 5 clear; roof eaves at approximately +9, +18, +28, +39, +49 and final ridge +53. Roofs step inward on upper floors. Include balcony/rail and safe internal access.

### Warehouse — 41×33×15
Loading bay 9×7, central sorting aisle 5 wide, storage bays sized 7×9 and a secure back room. Roof supports on 8-block grid. Keep storage containers in rows with player access.

### Infirmary — 61×41×19
Treatment bay 17×21, rooms 9×11 minimum, medicine store 9×13 restricted, staff space and two exits. Use signage, beds and lighting to distinguish care functions.

### Mongol seasonal and military camps
Camps remain spatially open. Do not build a continuous masonry wall. Keep at least 40% of seasonal camp envelope as open ground. Military camp has command tent, horse lines, target/practice lane and supply, but no cross-empire invasion system. Fire/forge areas separated from sleeping tents by ≥17 blocks where terrain allows.

### Horse yard — 151×101×9
Open ground with perimeter fence/palisade no higher than needed for visual containment; gate 5 wide, shelter 21×13, water trough 13×5. Entity pen size and hitbox clearance must be tested separately on each edition.

### Shrine — 25×25×15
Small, quiet, low profile; no invented sacred symbol. Interior clear zone 13×13; entrance 3–5 wide; approach path and local source note required.

### Messenger post — 21×21×17
Ground room 13×13, small message cache and tack corner; upper deck reached by 3-wide stairs/ladder; roofed lookout. Keep it near a route node but outside spawn safety.

## Acceptance
Every archetype has registry ID, footprint arithmetic, elevation, a clear room programme, at least one entrance and egress, material family, pathfinding test and platform variant notes. Before production, Claude must generate the detailed top/elevation/section sheets described in `00-BLUEPRINT-STANDARD.md`.