# 07 — Mongol Great Steppe Masterplan PRD

## 1. Design intent
Create a broad, living nomadic landscape, not a second stone capital. Settlement character is distributed: ger clusters, horse camps, grazing land, rivers, seasonal routes, markets, military mustering grounds, watchtowers, shrines and storehouses. The historical inspiration spans varied Mongol societies and periods; avoid a single frozen stereotype.

## 2. Region and hub
Mongol centre: **(−24,000, 0)**. Java envelope: 10,000×30,000; X −29,000 to −19,001 and Z −15,000 to 14,999. Bedrock envelope: 5,000×10,000; X −26,500 to −21,501 and Z −5,000 to 4,999. Central Ordu planning envelope: **901×701 blocks** (631,601 blocks²), intentionally open rather than enclosed by a continuous masonry wall. World master JSON controls exact placement.

## 3. Landscape zoning
Use 35% open steppe and grazing; 17% forest/watershed edge; 12% river/lake corridors; 10% settlement clusters; 8% military/camp grounds; 6% trade routes and rest stops; 5% rocky uplands; 4% shrine/cultural places; 3% terrain buffers/transition. This is a target landscape composition for the authored region, not a claim about a historical empire's actual land use. Maintain long sightlines and avoid a uniformly green flat plane.

## 4. Settlement hierarchy
- **Ordu (central camp):** 901×701; Khan's main ger, council tent, guard perimeter, command area, guest camp, stable, smithing/repair, supply tents, ceremonial ground and horse exercise area.
- **Standard village:** 501×501; 8–24 ger units, shared well/water point, animal pen, storage, craft area, market or meeting circle, cooking areas, paths and seasonal shelter.
- **Small seasonal camp:** 201×201; 3–8 ger, fire/cooking area, animal enclosure, supply cache, watch point.
- **Military camp:** 301×301 to 501×501 depending tier; command ger, troop tents, horse lines, archery practice, food/supply, medical area and perimeter patrol loop.

Java target: 36–60 dispersed village/camp nodes. Bedrock target: 16–24. Those totals include mixed permanent and seasonal settlements; do not force the full number to be simultaneously loaded or populated with live entities.

## 5. Nomadic architecture kit
| Asset | Outer size | Footprint | Height | Key use |
|---|---:|---:|---:|---|
| Standard ger | 13×13 | 169 | 8 | family home |
| Noble ger | 21×21 | 441 | 11 | clan leader/official |
| Khan's ger | 41×41 | 1,681 | 18 | ruler/council |
| Smithy | 31×25 | 775 | 13 | tool/horse repair |
| Horse stable | 101×41 | 4,141 | 13 | shelter and tack |
| Market ring | 151×101 | 15,251 | 17 | trade and gathering |
| Watchtower | 17×17 | 289 | 31 | lookout |

Dimensions include the structure's outer footprint. Animal paddocks and external fire safety buffer are additional and separately dimensioned. Ger interiors need central stove/hearth, roof vent, bed/sleeping mats, storage, food and social centre, and a navigable ring route. Do not place open flame directly beneath flammable roof blocks without an engine-tested safe representation.

## 6. Route network
Primary seasonal route corridors 17 blocks wide including shoulder; secondary tracks 9 blocks; village footpaths 5 blocks. River crossings use shallow ford, bridge or ferry-like authored set piece with safe path. Provide water points every 600–1,000 blocks along long travel routes. Add route markers visible from horseback and foot. Routes should connect to terrain rather than look like long straight roads in the grass.

## 7. Livestock and horse infrastructure
Represent horse care with feed storage, water troughs, tack/repair and exercise space. Grazing is an abstracted resource state when a region is unloaded. Do not spawn excessive passive mobs; use bounded representative herd entities and abstract herd counts for distant settlements. Stable stalls must have adequate width and turning clearance for the actual entity hitbox tested in the target edition.

## 8. Cultural representation
Use reliable sources for clothing, tack, weapons, camp organisation, trade practices, architecture and names. Do not collapse all Mongol peoples or all centuries into one costume set. Avoid invented sacred symbols. Religious/cultural elements need a review note and optional omission if evidence is weak. Dialogue must use respectful and non-caricatured language.

## 9. Acceptance criteria
- Every permanent village contains homes, water, food/storage, work area, animal care, public gathering and a defined patrol/safety route.
- Each node has a unique deterministic seed, seasonality, population capacity and resource profile.
- Bedrock village node count does not exceed 24; Java does not exceed 60 unless performance spike passes.
- Ordu remains open landscape with no continuous stone city wall.
- 90% of ordinary homes can be entered and exited by the assigned civilian NPC class; exceptions require a documented reason.
- Distant nodes persist their population/resource state even when no entities are loaded.
