# Bedrock Edition & Android Implementation PRD

## Delivery architecture
The static lowland landscape, roads, waterways and major buildings should be authored into a pre-generated `.mcworld`. Behavior/resource packs provide supported gameplay, entities, interactions, loot, dialogue and data. Do not assume Bedrock Script API can replace arbitrary world terrain across a massive map.

## Android baseline
Record the actual Oppo device model, Android release, Minecraft build, RAM and GPU before setting final performance claims. Build Performance, Balanced and Enhanced visual profiles; baseline must work without advanced visual features.

## Entity strategy
Use conservative locality NPC budgets, despawn/activation zones and aggregate distant settlement state. Avoid high-frequency global loops, repeated full-block scans, excess particles and permanent entity loading.

## Import and persistence
Test `.mcworld` import, pack activation, cold restart, save/reopen, export/backup and recovery on actual Android device. No root access should be required by user installation instructions.

## Script API
Pin stable API matching chosen Bedrock release. Experimental features must be isolated and never required for world opening. Record version and test proof for every API-dependent feature.

## Acceptance
World imports on named Oppo model, all packs resolve, save/reload succeeds, FPS/thermal soak results are recorded and primary routes/interiors are mobile-navigable.
