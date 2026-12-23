# 05 — Forbidden City Building System PRD

> **ARCHIVED_LEGACY (ADR-016, 2026-12-23).** Kept unchanged as a design reference; do not build at this location. Content below is the original text.

## 1. Design intent
Create an immersive, fully walkable imperial palace compound with nested courtyards, halls, gates, service buildings, gardens, drainage and vertical layers. No single flat façade or hollow stage set may be labelled complete. Room sizes and construction modules below are an engineering design language for Minecraft, not historic measured dimensions.

## 2. Master compound
**External site bounds:** 1,201 X × 901 Z = **1,082,101 blocks²**. **Maximum ridge height:** 73 blocks above the compound's surveyed reference datum. **Perimeter wall:** 9 blocks thick nominal; vary at gate towers and buttresses. Main axis north–south. Four cardinal access points; south is the principal ceremonial entrance. Nested courts must have a visible hierarchy from public outer court to restricted private court.

## 3. Major structure schedule
| Structure | X width × Z length | Footprint | Max height | Vertical programme |
|---|---:|---:|---:|---|
| Meridian Gate | 161×91 | 14,651 | 47 | 3 levels; 5 portals |
| Hall of Supreme Harmony | 151×111 | 16,761 | 69 | raised terrace + 2 interior levels/roof void |
| Hall of Central Harmony | 81×61 | 4,941 | 39 | 1 main floor + attic/roof void |
| Hall of Preserving Harmony | 121×81 | 9,801 | 53 | 2 public/ceremonial levels |
| Palace of Heavenly Purity | 141×91 | 12,831 | 51 | 2 levels + roof void |

All sizes are outer bounding boxes; terraces, stairs, balconies and attached walls must be listed separately in the drawing set. Do not calculate gross floor area by multiplying footprint by levels if courtyards/voids exist.

## 4. Meridian Gate specification
- Main footprint 161×91; main roof apex +47 blocks from its base datum.
- Three occupied/accessible vertical layers, each with minimum 5-block headroom in public circulation zones.
- Five passage openings: central ceremonial opening 11 blocks wide × 13 high; two secondary openings 7×11; two outer openings 5×9. Exact portal spacing must be symmetric on the main axis.
- Gate tower wings include stair access, guard post, storage and roof lookout. Provide a hidden service corridor only if it can be reached without clipping or suffocating entities.
- Gate plaza is at least 41 blocks deep on the approach side and 29 blocks on the inner side.

## 5. Hall of Supreme Harmony
- Footprint 151×111; roof apex +69.
- Raised terrace: maximum 13 blocks above plaza; terrace footprint must be dimensioned independently and include accessible stair/ramp approaches on all sides used by players.
- Main hall clear internal span target: 21 blocks; central ceremonial bay minimum 13×17; side bays 9×13 minimum.
- Column grid: nominal 8-block primary module with 4-block subdivisions. No column may block the primary entrance-to-throne sightline.
- Interior programme: central throne dais; side ceremonial bays; rear preparation/service room; symmetric storage niches; perimeter gallery.
- Roof is a layered hip/overhanging profile with structural supports; build roof from sections so the underside does not become a single opaque block mass.

## 6. Supporting halls and palace residences
Hall of Central Harmony is a compact ceremonial transition space with a single uninterrupted central room and four side alcoves. Hall of Preserving Harmony includes an audience/banquet chamber, preparation room, rear gallery and service stairs. Palace of Heavenly Purity includes public reception, private chamber, records/storage, servant circulation, enclosed garden court and separated service entrance. All sleeping/working chambers require at least 5×7 usable interior clear dimensions; major ceremonial chambers target 13×17 or larger.

## 7. Imperial Bell and Signal Tower
A separate 33×33 tower at centre (24,000,−395) sits in the northern garden beyond the Palace of Heavenly Purity. It has five accessible levels, 3-block nominal walls, stair core 5×5, lookout ring 5 blocks clear and a 13×13 upper bell/signal chamber. Floor datums target +0, +13, +29, +45 and +61; roof/bell canopy peaks at +73. It defines the compound maximum height. It must remain outside the residence footprint and inside the compound envelope.

## 8. Room schedule rules
For every building, create a room schedule with `room_id`, `floor_id`, purpose, width, length, clear height, doorway count, window count, access class, lighting method, furnishing set, navigation route and block anchors. A room is not accepted if its doors open into a solid column, ceiling is under 4 blocks in ordinary passage space, or its route is inaccessible to the intended NPC class.

## 9. Materials and palette
Use a documented palette: primary structural stone, pale terrace stone, dark roof support timber, red painted structural timber, glazed roof tiles in approved palette, gold accents sparingly, carved stone and garden timber. Material quantities must be generated from the actual structure plan, not guessed. Provide substitution table for Bedrock/mobile memory budgets. Avoid thousands of unique block states when a small palette can communicate the same result.

## 10. Construction sequence
1. Validate site bounds, terrain and Y range. 2. Place foundation and retaining/drainage. 3. Establish wall and axis control lines. 4. Build terraces and stair access. 5. Build column grid and floors. 6. Build walls, doors and circulation. 7. Build roof frames by section. 8. Add windows, trim and ornament. 9. Furnish and light. 10. Run pathfinding and collision inspection. 11. Capture top/front/side/section views. 12. Record block counts and checksum for generated structure template.

## 11. Quality gates
All main halls must be fully navigable on foot, have complete roof coverage, support a guard route, and have an internal/external lighting plan. Use a structure-local coordinate frame with origin at southwest-bottom corner; transform to world coordinates from the registry only once. Every blueprint includes at least one section drawing with Y elevations, not just a top-down floor plan.
