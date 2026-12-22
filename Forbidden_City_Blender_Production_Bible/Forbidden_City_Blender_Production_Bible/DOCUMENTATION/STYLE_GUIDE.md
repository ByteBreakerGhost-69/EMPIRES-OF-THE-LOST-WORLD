# STYLE_GUIDE — Blender Minecraft/Voxel Qing NPC

## Visual target
Use the current reference sheets as visual canon: stylized Minecraft/voxel characters, block-based silhouettes, pixel-art color treatment, court robes/uniforms, hats and accessories, and compact readable proportions. These are 3D production assets; the original sheets are 2D references only.

## Modeling language
- Build with cubes, rectangular prisms, stepped silhouettes and low-complexity accessories.
- Keep corners crisp. Optional micro-bevel is limited to edge catching and must not round the silhouette.
- Avoid smooth photorealistic anatomy, cloth simulation, hair strands, skin pores, and high-frequency sculpting.
- The head, torso, arms and legs must be readable separately at game camera distance.
- Keep clothing layers as clear blocks: inner collar, outer robe, sleeves, cuffs, belt, hem and footwear.

## Proportion baseline
- Default adult NPC height: 1.8 Blender Units. This is a project baseline, not a claim about historical human stature.
- Head and body ratios should follow the most consistent existing sheets; do not impose exact real-human anatomy.
- Root origin: ground center between feet.
- Use a shared humanoid rig and a single project forward axis.

## Materials
- Prefer flat/pixel-art materials and crisp palette regions.
- Keep roughness simple and consistent. Metallic trim can use a slightly distinct material but should remain stylized.
- Avoid photorealistic cloth weave and reflective metal that clashes with references.
- Centralize colors in a palette file.

## Character sheet outputs
For each character: front, back, left, right, neutral full-body, 2–4 relevant action poses, and optional head/accessory closeups. All angles must have matched scale and orthographic framing. White background, soft neutral shadows, no props hiding body parts.

## Cultural/historical care
- Do not infer rank from color alone.
- Do not invent badges, banners, insignia or weapon types.
- Keep Manchu/Qing details grounded in visible references and documented research.
- Label uncertain design choices as `VISUAL INTERPRETATION — NEEDS VERIFICATION`.
