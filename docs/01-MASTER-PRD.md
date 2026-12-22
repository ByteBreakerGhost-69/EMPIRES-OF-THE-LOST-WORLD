# Master PRD — Empires of the Lost World

## Vision
Create two distant, detailed lowland civilizations joined by a broad wilderness and connected by an exploration system. Qing imperial architecture is monumental and axial; Mongol settlement is dispersed, pastoral and organized around ger villages, horse routes and the Khan Ordu.

## Geographic anchors
Qing center (24,000,0), capital outer precinct 4,001×3,201. Forbidden City 1,201×901. Museum 1,201×901 centered (25,300,0). Mongol center (-24,000,0), Ordu 901×701; standard villages 501×501 at fixed sites in `SITE_PLACEMENT_MASTER.json`. Great Temple of Sahara (7,500,2,500), 401×401×141. Temple of the Eternal Plain (-8,000,-3,000), 401×401×91, on a lowland river plain.

## Lowland world rule
All authored regions and approach corridors use low-relief plain, meadow, steppe, river plain, lowland woods and desert basin. No mountain ranges or alpine biomes. Terrain, water and road levels are governed by `WORLD_LAYOUT_MASTER.json`.

## Architecture requirements
Every major building requires external dimensions, coordinate bounds, datum Y, site survey, dimensioned floor plan, four elevations, two sections, clear room schedule, structural support logic, roof plan, foundation/drainage, platform palette, material take-off and as-built QA.

## Living world
NPCs have jobs, daily routines, homes, workplaces and local needs. Distant regions simulate aggregate resource/population state. Loaded NPCs use bounded behavior. Performance budgets are tuned by real device testing.

## Exploration
The player discovers one of two temples from clues. First completion grants the Lost Atlas exactly once; second completion provides unique relic/lore. Puzzle state, reset and rewards persist.

## Platform delivery
Java and Bedrock have separate implementation layers, with one canonical data contract. Bedrock Android should use a pre-generated lowland `.mcworld` plus packs. No-shader visuals must remain coherent.

## V1 constraints
No inter-empire war. The focus is construction, architecture, landscape, NPC life and exploration.
