# World Layout, Coordinates & Lowland Terrain PRD

## Coordinate system and region bounds
Use +X east, -X west, +Z south, -Z north. Bounds are min-inclusive/max-exclusive. See `WORLD_LAYOUT_MASTER.json` for exact envelopes: Qing Java 10,000×30,000 and Bedrock 5,000×10,000; Mongol same respective sizes. Empire edge separation is 38,000 blocks Java and 43,000 Bedrock.

## Lowland height policy
Nominal ground Y=64; ordinary terrain Y=60..68; approved local pad exceptions Y=58..72. Natural relief ≤6 blocks per 128×128 window and ≤12 per 512×512. Water surface Y=62, riverbed Y=54..59, canal bed Y=57. Do not use mountain biomes, alpine terrain or cliffs as the dominant terrain language.

## Spawn and buffers
Spawn (0, surface+2, 0); safe radius 512; no major landmark within 1,024 blocks. No atlas or complete empire map at spawn.

## Terrain implementation
Java may use a tested worldgen preset/mod only after a version-pinned spike. Bedrock should use a pre-generated `.mcworld` for lowland terrain and static structures. Behavior packs and Script API are gameplay layers, not assumed to be unrestricted terrain-gen engines. Never flatten by slicing world height; survey and use measured cut/fill only.

## Site selection
Every major structure gets a terrain survey, datum, min/max surface Y, grade, cut/fill estimate, water/outfall and flood route. Site decisions are blocked until the record is approved.
