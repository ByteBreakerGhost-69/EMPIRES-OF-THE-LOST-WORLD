# STAGE-008 — Provincial government presentation scene

**Status:** SPECIFIED / implementable after dependency review  
**Area:** 06_PRESENTATION_EXPORT  
**Dependencies:** PRD-001; project config; source audit

## 1. Objective
Present regional official variants while avoiding accidental duplication or false province assignments.

## 2. Source context and project fit
The project is a character asset library first. Presentation scenes are review aids and must not replace editable character files. Keep the character visually dominant and use simple environments that do not hide costume details.

## 3. Deliverables
- Native .blend staging scene.
- Rendered PNG preview(s).
- Scene notes and asset IDs.
- Any props/environment assets in separate collections.

## 4. Production workflow
1. Link or append the approved character models.
2. Place models using canonical scale and ground origin.
3. Set camera and lighting based on the style bible.
4. Render a low-cost preview then final image.
5. Run export validation and document discrepancies.

## 5. Blender and technical requirements
- Keep characters editable and linked where possible.
- Use consistent color management and camera focal/orthographic scale.
- Avoid heavy environment geometry unless required by the vignette.
- Do not add unsupported historical symbols.

## 6. Acceptance criteria
- [ ] Character remains readable from intended view.
- [ ] No clipping or floating props.
- [ ] Scene can be rebuilt from documented linked assets.

## 7. Risks / decisions to record
Perbedaan historis/visual yang belum terverifikasi harus ditandai, tidak diasumsikan.

## 8. Evidence and completion note
Claude Code must record source path(s), Blender version, script/scene version, output paths, render evidence, known limitations, and verification status in the project's `CHANGELOG.md`. Never mark a historical identity as verified merely because a folder or generated image contains its name.
