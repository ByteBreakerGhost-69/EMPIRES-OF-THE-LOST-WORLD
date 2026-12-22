# WARD-018 — Period firearm visual kit

**Status:** SPECIFIED / implementable after dependency review  
**Area:** 03_WARDROBE_AND_PROPS  
**Dependencies:** PRD-001; project config; source audit

## 1. Objective
Create a historically researched period-specific firearm prop only for the relevant soldier archetype; do not model modern forms.

## 2. Source context and project fit
Use the source sheets under `SOURCE_ASSETS/asset project/` as visual authority. Reusable kit parts must not erase distinctions between imperial family, civil officials, palace service, Banner troops, provincial forces, and women of the court.

## 3. Deliverables
- Reusable Blender collection/library asset.
- Preview render and dimension notes.
- Materials and attachment points.
- A short usage note identifying which character families may use this kit.

## 4. Production workflow
1. Collect source image paths and identify visible instances.
2. Block out in voxel form using canonical scale.
3. Create variant controls rather than duplicating nearly identical meshes.
4. Test with at least two character models.
5. Document evidence and unsupported decorative details.

## 5. Blender and technical requirements
- Use object names with `PROP_`, `CLOTH_`, `HEADWEAR_`, or `MAT_` prefixes.
- Keep the mesh blocky and low complexity.
- Make attachment origins explicit.
- Use non-destructive modifiers only when they preserve voxel style.

## 6. Acceptance criteria
- [ ] Kit can be linked/instanced in multiple .blend files.
- [ ] Scale and pivot are consistent.
- [ ] It does not introduce unsupported rank symbols or anachronistic design.

## 7. Risks / decisions to record
Perbedaan historis/visual yang belum terverifikasi harus ditandai, tidak diasumsikan.

## 8. Evidence and completion note
Claude Code must record source path(s), Blender version, script/scene version, output paths, render evidence, known limitations, and verification status in the project's `CHANGELOG.md`. Never mark a historical identity as verified merely because a folder or generated image contains its name.
