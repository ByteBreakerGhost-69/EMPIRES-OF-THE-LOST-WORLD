# ANIM-002 — Weighting and block-safe deformation

**Status:** SPECIFIED / implementable after dependency review  
**Area:** 04_RIGGING_AND_ANIMATION  
**Dependencies:** PRD-001; project config; source audit

## 1. Objective
Set vertex groups so rectangular limbs move without collapsing or twisting badly.

## 2. Source context and project fit
The supplied 2D sheets include multiple role-specific poses, including bowing/prostration references. Convert only actions supported by the sheet or clearly needed for NPC usability; avoid exaggerated cartoon deformation.

## 3. Deliverables
- A rigged .blend test file.
- Named Action clips with frame ranges and loop metadata.
- Viewport playblast or rendered preview.
- Short notes listing compatible character families.

## 4. Production workflow
1. Start from approved base rig and test on one representative civil or military model.
2. Block key poses before smoothing the timeline.
3. Maintain hand/prop contacts and grounded feet.
4. Test all four-view silhouette readability.
5. Add action to shared animation library after review.

## 5. Blender and technical requirements
- Use consistent bone names and action labels.
- Use IK/FK only where it materially improves hand/foot placement.
- Keep block-like geometry stable and avoid cloth simulation unless specifically approved.
- Ensure exported clips retain intended frame ranges.

## 6. Acceptance criteria
- [ ] No unintended foot sliding or detached props.
- [ ] Action can be reused on at least two compatible characters.
- [ ] The action is labelled with its role and duration.

## 7. Risks / decisions to record
Perbedaan historis/visual yang belum terverifikasi harus ditandai, tidak diasumsikan.

## 8. Evidence and completion note
Claude Code must record source path(s), Blender version, script/scene version, output paths, render evidence, known limitations, and verification status in the project's `CHANGELOG.md`. Never mark a historical identity as verified merely because a folder or generated image contains its name.
