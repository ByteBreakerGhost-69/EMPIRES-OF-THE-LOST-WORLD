---
name: visuals-pbr-and-shader-pipeline
description: Build cross-platform visual assets, Java shader compatibility and Bedrock fallbacks.
---

# Visuals, PBR and Shader Pipeline Skill

## Use when
Creating texture palettes, models, animation, visual presets, PBR resources or shaders.

## Procedure
1. Read PRD 11 and platform-specific PRD.
2. Treat Java shaderpack and Bedrock PBR/Vibrant Visuals as separate systems.
3. Confirm support on exact game version, renderer and device before claiming compatibility.
4. Maintain Cinematic, Balanced and Performance configurations where feasible.
5. Keep core gameplay readable and functional in standard fallback mode.
6. Track every asset in provenance CSV and run size/reference scan.

## Never
Do not promise universal Bedrock shader support; do not make gameplay depend on advanced lighting; do not package assets with uncertain rights.


## v3.0 lowland construction rule
All project sites must follow `WORLD_LAYOUT_MASTER.json`: low-relief lowland only, nominal Y=64, no mountain/alpine terrain. Major structures require dimensioned plans, elevations, sections, site survey, drainage and material take-off.
