# MODEL_SPEC — Blender asset technical standard

## Master format
- Native master: `.blend` per character or small coherent character family.
- Preview/game exchange: `.glb` after clean re-import validation.
- Optional: `.fbx` only when a downstream tool explicitly needs it.
- Renders: PNG, preferably 2048 px high for the character board and smaller thumbnail previews.

## Blender versions
Production baseline: Blender **5.2 LTS**. Test the automation and saved project files on Blender **5.3 stable**. The Blender Foundation lists 5.3 as current stable and 5.2 LTS as a maintained long-term support release; do not use early-access builds in the delivery pipeline. See `DOCUMENTATION/BLENDER_VERSION_NOTES.md`.

## File structure per character
`OUTPUTS/CHARACTERS/<category>/<character_id>/`
- `<character_id>.blend`
- `renders/front.png`, `back.png`, `left.png`, `right.png`, `turntable.png`
- `exports/<character_id>.glb`
- `textures/` only when textures are external
- `CHARACTER_NOTES.md`
- `metadata.json`

## Collections
- `00_REFERENCE`
- `01_CHARACTER_MODEL`
- `02_CLOTHING`
- `03_ACCESSORIES`
- `04_RIG`
- `05_ANIMATION`
- `06_CAMERAS_LIGHTS`

## Object naming
Use stable character ID prefixes. Example: `CHR_AB12_BODY`, `CHR_AB12_HEAD`, `CHR_AB12_ROBE_OUTER`, `CHR_AB12_ARMATURE`. Avoid default names such as `Cube.001`.

## Rig baseline
Root, pelvis, spine, chest, neck, head, clavicles, upper arms, forearms, hands, thighs, shins, feet and optional toe bones. All humanoid skeletons should share bone names and orientation. Special props are attached by named sockets.

## Metadata
Each character JSON must include: `character_id`, `display_name`, `mandarin_name`, `pinyin`, `role`, `category`, `historical_status`, `source_images`, `costume_variants`, `rig_version`, `actions`, `blend_file`, `glb_file`, `notes`, `verification_sources`. Unknown fields must be null or `NEEDS_VERIFICATION`, not guessed.
