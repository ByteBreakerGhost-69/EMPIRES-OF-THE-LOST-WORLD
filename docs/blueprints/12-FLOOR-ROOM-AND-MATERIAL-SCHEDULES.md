# Floor, Room and Material Schedules — Engineering Annex

This annex describes minimum room programmes and how final quantities must be measured. It intentionally does not pretend to give exact block quantities before a voxel-level plan exists. Once Claude has produced block placement plans, the generator must calculate exact counts from the final geometry and write them to the build report.

## 1. General dimensional conventions
- `W×L×H`: external envelope width X × length Z × height Y, all in blocks.
- Room dimensions are clear internal dimensions, excluding walls, columns and trim.
- Floor elevation is relative to the local site datum; terrain-dependent values require a surveyed site profile.
- Structural level and gallery/roof level do not automatically count as a fully occupied storey.
- Approximate gross floor area must be replaced with a polygon-based calculation after floor plans are complete.

## 2. Qing capital wall and gates

### Outer defensive wall — 4,001×3,201×37 (tower peak 49)
- Four perimeter runs; nominal wall thickness 11.
- Wall walk clear width 5; parapet height 2; towers at corners and gates.
- Tower internal platform targets: ground guard room 9×11; mid-level gear/store 7×9; lookout deck 11×11.
- Four cardinal gates; principal south gate plaza ≥41 deep outside and ≥29 inside.
- Material schedule categories: foundation stone, wall masonry, stair stone, coping stone, gate timber, roof tile, guard rail, lighting.
- Quantity method: compute linear perimeter wall volume from actual segments; subtract gate openings and tower cut-outs; add parapets and towers separately. Never approximate wall blocks by filling the full 4,001×3,201 rectangle.

### Secondary gatehouse — 41×31×23
- Ground floor: two controlled passages, each 5 clear wide; guard desk 7×9; equipment/store 7×9; through-route.
- Upper level: guard room 13×17, patrol gallery 5 wide, stair landing and roof access.
- Wall 5 nominal; clear ceiling 6 ground, 5 upper; roof crest +23.

## 3. Forbidden City — compound 1,201×901, max +73

### Main axial sequence
| Building | Envelope W×L×H | Main internal rooms / clear dimensions | Floor/vertical notes |
|---|---|---|---|
| Meridian Gate | 161×91×47 | portal hall 11×21; side guard rooms 9×13; stair galleries ≥5 wide | floor datums approx. 0,+12,+25; eaves +34; ridge +47 |
| Hall Supreme Harmony | 151×111×69 | central chamber 21×29; dais 13×17; side bays 9×13; rear prep 13×17 | terrace top +13; hall floor +14; clear hall volume ≥21 |
| Hall Central Harmony | 81×61×39 | central chamber 21×25; four alcoves 7×9 | one principal occupied level; roof/attic volume to +39 |
| Hall Preserving Harmony | 121×81×53 | audience hall 17×25; banquet/prep 13×17; side gallery 5 wide | two public/ceremonial levels; roof ridge +53 |
| Palace Heavenly Purity | 141×91×51 | reception 17×21; private chamber 13×17; records 9×13; service 5 wide | two levels plus roof void; ridge +51 |
| Imperial Bell and Signal Tower | 33×33×73 | entrance 9×11; bell chamber 13×13; lookout ring 5 wide | five levels at +0,+13,+29,+45,+61; canopy +73 |

**Required route:** south forecourt → Meridian Gate → Supreme Harmony court → Central Harmony → Preserving Harmony → northern private palace garden. Side routes serve staff, guards and maintenance. Keep central ceremonial sightline clear. Every major hall has at least two egress routes where layout allows.

## 4. Great Imperial History Hall — 1,201×901×45

| Level | Vertical datum | Required spaces | Main clear dimensions |
|---|---:|---|---|
| Basement/service | −8 to −12 relative to Y=64 (actual Y=52..56) | loading, archive storage, utilities, staff, conservation/workshop, secure stairs | service corridor 5 wide; archive room 17×21; loading 13×17 |
| Ground public | +0 to +9 | entrance, orientation, early cultures, Xia/Shang/Zhou, Qin/Han, Three Kingdoms/division, Sui/Tang, visitor rest | lobby 41×33; main route 7–11 wide; gallery modules 25×33 or 33×41 |
| Upper public | +12 to +24 | Song/Liao/Jin, Yuan, Ming, Qing, end of empire, Republic, contemporary China, special exhibits | galleries 25×33 or 33×41; secondary corridor 5–7 wide |
| Roof | +31 eaves to +45 ridge | roof void/maintenance only; central atrium open | atrium void 301×201 |

Main public loop 20–35 minutes; short route 8–12 minutes. Two accessible vertical circulation cores. Two independent exit routes from public gallery zones. Exact GFA must subtract the atrium and all shafts/courtyards.

## 5. Imperial vault — 301×241×120, lowest finished floor Y=-56

| Level | Target vertical interval | Space programme |
|---|---:|---|
| V0 | −1 to −15 relative to Y=64 (actual Y=63..49) | concealed entrance, authentication vestibule, guard/guardian staging |
| V1 | −16 to −35 relative to Y=64 (actual Y=48..29) | trap corridor, archive and security checkpoint |
| V2 | −36 to −65 relative to Y=64 (actual Y=28..−1) | sorting chamber, jade/artifact chamber, bullion chamber |
| V3 | −66 to −120 relative to Y=64 (actual Y=−2..−56) | final vault, containers, escape route, reward control |

At least 5 clear corridor width and 9 clear chamber height. Canonical bottom is Y=−56, leaving 8 blocks above nominal minimum Y=−64. Verify the actual target version before excavation; if its minimum build Y differs, block construction until an ADR and revised geometry are approved. Container count and loot values are game-balance decisions; use containers only, not dropped-item clouds.

## 6. Mongol Ger and Great Steppe

### Ger programme
| Type | W×L×H | Clear room programme |
|---|---:|---|
| Standard ger | 13×13×8 | central hearth 3×3; sleeping/storage ring; entry buffer; clear radial route ≥2 |
| Noble ger | 21×21×11 | central hearth 5×5; receiving circle 9×11; sleeping zone; storage; clear path ≥3 |
| Khan's ger | 41×41×18 | audience circle 17×17; private chamber 9×13; records/storage; staff ring; clear path ≥5 |

### Standard village — 501×501
8–24 ger households; loose clusters; gathering/market up to 151×101; smithy 31×25×13; stable 101×41×13; watchtower 17×17×31; water trough and food storage. Keep 40% or more open ground and avoid a rigid grid. Add seasonal paths and grazing areas.

### Ordu — 901×701
Khan ger, council circle, guest ger clusters, horse line, supplies, smithy and open riding area. No continuous masonry wall. Use camp ring paths 5–9 wide and ceremonial route 17 wide. Preserve open sightlines and steppe terrain.

## 7. Lowland temples

### Great Temple of Sahara — 401×401×141
- Three above-ground levels to Y=127 and three underground levels to Y=-14; site is a lowland desert basin at ground Y=64.
- Main entrance 9×11 clear; corridors ≥5; chambers ≥17×17; atlas room ≥25×25.
- Foundation includes sand retention, surface runoff diversion and protected underground rooms.

### Temple of the Eternal Plain — 401×401×91
- Lowland river plain at (-8,000,-3,000), ground Y=64, top Y=118, lowest finished floor Y=27.
- Four above-ground terraces and three underground levels; no mountain, ridge or cliff dependence.
- Main stair 7 wide, secondary stair 5 wide, landings every 7–9 vertical blocks; canal and reflecting court have fixed inlet/outlet and dry basement protection.

## 8. Quantity take-off rules
For every final generated structure, produce `MATERIAL-TAKEOFF.csv` with `structure_id`, `block_id`, `count`, `location_group`, `platform_variant`, and `method`. Count from the actual voxel plan. For a wall, subtract door/window openings and count corners/towers separately. For floors, subtract courtyards/shafts. For sloped roofs, calculate actual layered block surface, not the flat projected area. Include 5–10% contingency only after the exact count is known and label the contingency separately.

## 9. Design completion definition
A building is not “engineered complete” until its top plan, elevations, sections, room/floor schedule, material take-off, anchors, collision routes, lighting plan and test evidence are stored beside the implementation. The dimensions in the registry are the envelope baseline; room and roof geometry must be solved within that envelope.
