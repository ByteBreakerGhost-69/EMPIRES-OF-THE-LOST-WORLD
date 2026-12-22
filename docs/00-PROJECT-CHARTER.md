# Project Charter — Construction-First World

## Purpose
Build a large, inhabited Minecraft world whose defining quality is coherent architecture, urban planning, lowland landscapes, settlement life and discoverable history. This is not merely a collection of disconnected façades: each district needs routes, utilities, entrances, interiors, lighting, landscape and a reason to exist.

## Player experience
Players approach major landmarks from a legible distance, recognize each skyline, enter through gates, navigate avenues and courtyards, explore usable interiors, observe daily NPC activity and learn local history through architecture and environmental exhibits.

## In scope
Qing capital and Forbidden City; Great Imperial History Hall; Mongol Ordu and dispersed ger settlements; lowland natural environment; rivers, canals, roads, bridges and drainage; agriculture, trade and local NPC routines; two lowland temples and Lost Atlas; Java and Bedrock implementations; world persistence, QA and visuals.

## Out of scope
No Qing–Mongol war, conquest, raid or automated battle in V1.0. No mountain terrain, mountain biome, mountain temple or highland setting anywhere in authored project regions.

## Setting invariants
Nominal finished ground Y=64. Ordinary terrain Y=60..68. Local pad exceptions Y=58..72 only with survey and earthwork plan. Relief <=6 blocks in a 128 block window and <=12 in 512. Water surface Y=62; roads maximum grade 1:16. Every site includes drainage and water-outfall planning.

## Completion definition
A district is complete only when site plan, structure data, architectural drawings, routes, drainage, lighting, NPC anchors, material take-off, platform build, save/reload, and real-game test evidence exist. A façade screenshot or prose description is not sufficient.
