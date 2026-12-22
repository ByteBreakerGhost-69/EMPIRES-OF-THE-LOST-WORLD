# PIPE-006 — Character model generator framework

**Status:** SPECIFIED / implementable after dependency review  
**Area:** 05_BLENDER_AUTOMATION  
**Dependencies:** PRD-001; project config; source audit

## 1. Objective
Create reusable Blender Python helpers for voxel blocks, material assignment, collection placement and object naming.

## 2. Source context and project fit
The project is expected to scale to many NPCs. Manual repetition is error-prone; create idempotent scripts that can run from Blender background mode and produce logs. Do not claim scripts work until tested on the target Blender release.

## 3. Deliverables
- Python script(s) under `BLENDER/tools/`.
- Configuration file and usage documentation.
- Sample run log and validation result.
- No destructive changes to `SOURCE_ASSETS/`.

## 4. Production workflow
1. Define inputs, output roots and failure behavior.
2. Implement using documented bpy APIs available in Blender 5.2 LTS.
3. Add compatibility checks for Blender 5.3.
4. Test on a sample character and a deliberately missing-file case.
5. Document command-line usage for Windows and cross-platform use.

## 5. Blender and technical requirements
- Prefer deterministic and idempotent operations.
- Never delete unrelated scene objects or files.
- Use pathlib and explicit config paths.
- Return non-zero on validation failures.

## 6. Acceptance criteria
- [ ] Rerunning the script does not duplicate collections/assets.
- [ ] A failed run leaves source assets untouched.
- [ ] Logs identify each output and failure clearly.

## 7. Risks / decisions to record
Perbedaan historis/visual yang belum terverifikasi harus ditandai, tidak diasumsikan.

## 8. Evidence and completion note
Claude Code must record source path(s), Blender version, script/scene version, output paths, render evidence, known limitations, and verification status in the project's `CHANGELOG.md`. Never mark a historical identity as verified merely because a folder or generated image contains its name.
