# 02 — Qing Imperial Capital Masterplan PRD

**Version:** 0.1 proposal  
**Period lens:** Qianlong-era Beijing, approximately 1790  
**World envelope:** 5,000 × 10,000 Minecraft blocks  
**Coordinates:** local X `[0,5000)`, local Z `[0,10000)`; +X east, +Z south, north = −Z.

## 1. Objective
Build a legible imperial capital whose historic core is recognisably based on Qing Beijing, then extend it through deliberately planned districts. The city must be navigable and inhabited, not merely a collection of façades. Every district needs routes, water and drainage, public spaces, services, entrances, building interiors, lighting, security and NPC anchor points.

## 2. Local-to-world mapping proposal

The repository's current Bedrock Qing envelope is X `[21500,26500)`, Z `[-5000,5000)`. The proposed mapping is:

```
worldX = 21500 + localX
worldZ = -5000 + localZ
```

Local centre `(2500,5000)` becomes global `(24000,0)`. This mapping is a proposal for the 5,000 × 10,000 city and must be checked against current canonical data before it is promoted. The Java region has a larger 10,000 × 30,000 envelope; do not infer that it should be resized to the Bedrock envelope.

## 3. City structure

Preserve the historic Beijing hierarchy rather than creating perfect concentric rings:

1. Forbidden City (紫禁城): central imperial palace precinct.
2. Imperial City (皇城): imperial parks, temples, altars and court services around the palace.
3. Inner City (内城): historic northern walled city, Eight Banner residential pattern, official residences, institutions and gates.
4. Outer City (外城): historic southern extension with trade, residences, temples and ritual precincts.
5. Planned expansion: additional northern, eastern, western and southern precincts. These are `EXPANDED_CANON`, not claims about the exact historic city boundary.

## 4. Planning zones (local coordinates)

All bounds are min-inclusive/max-exclusive. These parcels form a non-overlapping partition of the 5,000 × 10,000 planning envelope, leaving 100-block perimeter margins on each edge:

| Zone | X bounds | Z bounds | Area | Density target |
|---|---:|---:|---:|---|
| Northern Expansion | 100–4900 | 100–1750 | 7,920,000 | D1/D4 |
| Inner City | 600–4400 | 1750–4700 | 11,210,000 | D2, nested Imperial City |
| Western Expansion | 100–600 | 1750–4700 | 1,475,000 | D2/D4 |
| Eastern Expansion | 4400–4900 | 1750–4700 | 1,475,000 | D2/D3 |
| Outer City | 400–4600 | 4700–6300 | 6,720,000 | D2/D3, historic southern extension |
| Outer-West Connector | 100–400 | 4700–6300 | 480,000 | D2/D4 |
| Outer-East Connector | 4600–4900 | 4700–6300 | 480,000 | D2/D3 |
| Southern Expansion | 100–4900 | 6300–9900 | 17,280,000 | D2/D3/D4 |

Total planned partition: 47,040,000 blocks². Perimeter margin: 2,960,000 blocks². The Imperial City and Forbidden City are nested precincts inside Inner City and are not added again to the partition total. Expansion labels are design categories, not historic claims.

## 5. Density standards

Density labels describe approximate building coverage of the usable parcel after major streets, squares, water and protected open space are excluded. They are design targets, not historic measurements.

- D1 Monumental/Open: 15–30% building coverage. Palaces, formal gardens, ceremonial courts, temples and wide forecourts.
- D2 Medium: 30–45%. Residential courtyards, government compounds, institutional sites and mixed streets.
- D3 Dense: 45–60%. Markets, craft streets, inns, restaurants and compact housing. Preserve courtyards and fire breaks.
- D4 Green/Open: 5–15%. Lakes, gardens, groves, fields, lawns, water buffers and landscape corridors.

Do not fill every parcel. Reserve squares, sightlines, gardens, service lanes and water edges. Report coverage separately from roads and water area.

## 6. Historic core and landmark hierarchy

The city axis, gate hierarchy and major precinct relationships must be checked against historic maps. The Beijing Central Axis is a major north–south urban structure linking palaces, gardens, sacrificial buildings and city management facilities. Do not invent a perfect ring-city if it distorts historic Beijing's northern Inner City and southern Outer City relationship.

Major location anchors (names are historical-reference candidates; exact block coordinates remain to be registered from map overlays):

- Forbidden City, Jingshan, Beihai, Zhonghai/Nanhai area and imperial garden precincts.
- Drum Tower and Bell Tower north of the palace axis.
- Imperial Ancestral Temple (Taimiao) and Altar of Land and Grain (Shejitan).
- Inner City gates and Eight Banner precincts.
- Outer City gates, Qianmen commercial approach, Temple of Heaven and Altar of Agriculture.
- Historic religious, educational and community facilities.

## 7. Street hierarchy

All widths are proposed Minecraft dimensions:

| Route class | Width | Use |
|---|---:|---|
| Imperial processional avenue | 48–64 | Ceremonial route and major approach |
| District boulevard | 24–32 | Connect district centres and gates |
| Commercial street | 12–18 | Markets and shopfronts |
| Residential street | 8–12 | Neighbourhood circulation |
| Hutong / service alley | 5–8 | Courtyard access and service routes |

The historical map overlay determines where roads are; these widths are Minecraft scaling guidelines. Keep the main south-to-north ceremonial route continuous and walkable. Provide horse/cart turning and loading spaces without blocking pedestrian routes.

## 8. Defence hierarchy

- Preserve historical precinct walls and gates where the reference map confirms them.
- Forbidden City and Imperial City have separate secure boundaries.
- Inner City and Outer City retain their distinct historic wall/gate logic.
- Add a new expansion-perimeter wall/gate/checkpoint network around the expanded capital only as `EXPANDED_CANON`.
- Avoid one continuous wall that incorrectly labels all expanded districts as a historical Beijing wall.

## 9. Cultural and land-use zoning

Beijing/Han-derived Qing official architecture is the dominant city language. Manchu cultural functions, Tibetan/Mongolian Buddhist institutions, Chinese-Islamic community facilities, Confucian and Daoist temples appear where historically plausible and functionally appropriate. Do not mix motifs indiscriminately. Cultural labels must be supported by a reference or marked expanded.

## 10. Water, landscape and terrain

Follow the repository's lowland constraints: nominal finished ground Y=64, ordinary terrain around Y=60..68, water surface reference Y=62, typical riverbed Y=54..59 and canal bed Y=57. All actual values require site survey and a continuous outfall plan. Water features must declare source/inlet, flow direction, outlet, cross-section, maintenance access and basement interaction. Preserve low-relief alluvial plain character; do not add mountain ranges or high cliffs.

## 11. Construction grid and navigation

Use planning cells 250×250 for district logistics (20 columns × 40 rows). Planning cells are not the Minecraft chunk size; Minecraft chunks are 16×16. Every structure must be registered by stable ID, parcel, local/world coordinates, bounds, datum, orientation, phase and status. Provide visual landmarks every 500–800 blocks where practical. District signs should use translation keys for Indonesian and later English/Chinese names.

## 12. Acceptance criteria

- Zone partition validates with no unintended overlaps or gaps, except the defined 100-block perimeter margin.
- Nested precincts are declared as children and not double-counted.
- 100% landmark anchors have provenance status and coordinate confidence.
- 100% major site parcels have terrain survey and water-outfall proposal before construction.
- Historic core and expanded districts are visually and data-model distinguishable.
- Main ceremonial route is walkable end-to-end.
- A small prototype demonstrates a district street, courtyard, canal/drainage crossing and one building.
- No city-wide generation before owner approval of migration ADR and prototype.
