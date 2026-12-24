# 08 — Water, Defence & Infrastructure PRD

## 1. Purpose
Integrate walls, gates, moat, water features, reservoirs, channels, roads, drainage and service routes with the city plan before building. A beautiful surface layout is incomplete if it has no water source/outfall, safe crossing, maintenance route or defence logic.

## 2. Historical water components

Register and map-overlay these features as `HISTORICAL_CORE` where evidence confirms the exact historical site:

- Tongzihe (筒子河), the moat around the Forbidden City.
- Inner Golden Water River (内金水河), in the Forbidden City ceremonial approach.
- Outer Golden Water River (外金水河), in the Tian'anmen/Imperial City approach.
- Imperial lake and garden water features in the western imperial precincts (including Beihai/Zhonghai/Nanhai where relevant to the period map).
- Historic wells, gates and water-distribution features where source maps support them.

The Palace Museum describes the Forbidden City moat as approximately 52 metres wide and the palace as about 753 metres east-west by 961 metres north-south. These are source-reported historical dimensions; do not directly convert metres to blocks without a separately declared Minecraft scale decision.

## 3. Project scale proposals

- Palace moat around enlarged Minecraft compound: initial 70–85-block design range; final width requires visual comparison and area allocation.
- Inner Golden Water River and five major bridges: historical identity/count retained; channel cross-section and block dimensions are project design choices.
- Outer Golden Water River and seven bridges: verify exact form/position through source images before voxel plan.
- Canals and reservoirs in expansion districts are `EXPANDED_CANON` unless historical reference proves otherwise.
- Avoid inventing a large river that cuts across Beijing's historic core. Water network should reflect lakes, channels, moat, wells, drainage and the regional source context.

## 4. Water system hierarchy

Use current repository standards as the default: water surface reference Y=62, typical riverbed Y=54..59, canal bed Y=57, subject to actual site survey.

Every water asset must specify:
- source/inlet;
- flow direction and grade;
- outlet or explicitly closed ornamental basin;
- cross-section and banks;
- bridge/crossing details;
- maintenance strip/access;
- flood/overflow route;
- interaction with foundations and basements.

Potential sources from the western water system and Yuquan/Western Hills context are research references. The local 5,000 × 10,000 region may only contain a simulated incoming connection at its west edge; do not claim to reproduce the complete regional aqueduct if it lies outside the world envelope.

## 5. Drainage and flood management

- Roof water: gutters/downpipes or controlled eaves discharge into courtyards/channels.
- Courtyard runoff: drainage channels and collection points.
- Streets: side drains, culverts and safe crossings.
- Parks: retention ponds and overflow bands.
- Basements: perimeter drain, waterproof shell, accessible sump and outfall. No closed basin around the museum/vault.
- Separate clean water supply from waste/dirty channels in the gameplay design.
- Test water across chunk boundaries and after save/reload.

## 6. Layered defence

- Layer 1: Forbidden City wall, four perimeter gates, four corner towers and moat.
- Layer 2: Imperial City boundary and gates, based on historic plan.
- Layer 3: Inner City wall and historically named gates.
- Layer 4: Outer City historic southern wall/gates.
- Layer 5: new capital expansion perimeter, checkpoints and signal/guard posts; classify `EXPANDED_CANON`.

Do not draw layer 5 as a historical Qing city wall. Do not conflate the Forbidden City gates with Imperial City/Tian'anmen/Duanmen gates.

## 7. Road and mobility infrastructure

- Imperial processional avenues: 48–64 blocks.
- District boulevards: 24–32 blocks.
- Commercial streets: 12–18 blocks.
- Residential streets: 8–12 blocks.
- Hutong/service alleys: 5–8 blocks.

These are proposed Minecraft widths. Use the historic map overlay for routes and avoid a uniform modern grid. Include cart turning/loading bays, horse access, foot routes, gates, bridges and stable/service links. Roads must follow the project's slope limit (max grade 1:16, preferred 1:32).

## 8. Acceptance

- 100% of water features declare source/inlet and outlet or sealed-basin status.
- All basements have verified water protection and outfall.
- All crossings are player/NPC navigable and horse/cart compatible where required.
- Layer 5 expansion wall is labelled non-historic project addition.
- No unapproved clash between wall, gates, water, road, building or subsurface route.
- Water update and save/reload tests pass without leakage.
