# GOV-005 — Scale and coordinate standard

**Status:** SPECIFIED / implementable after dependency review  
**Area:** 00_GOVERNANCE  
**Dependencies:** PRD-001; project config; source audit

## 1. Objective
Define one repeatable size and axis convention for models, rigs, props, and export.

## 2. Source context and project fit
Different NPCs must share a common scene scale so they can stand together in game-like scenes.

## 3. Deliverables
- P
- u
- b
- l
- i
- s
- h
-  
- a
-  
- d
- i
- m
- e
- n
- s
- i
- o
- n
-  
- s
- h
- e
- e
- t
-  
- a
- n
- d
-  
- B
- l
- e
- n
- d
- e
- r
-  
- s
- c
- e
- n
- e
-  
- u
- n
- i
- t
-  
- s
- e
- t
- t
- i
- n
- g
- s
- .

## 4. Production workflow
1. Set default character height to 1.8 Blender Units, with documented exceptions.
2. Set ground plane at Z=0 and root origin at the feet.
3. Choose forward axis and document mapping to export formats.
4. Validate with a 1 BU calibration cube.

## 5. Blender and technical requirements
- Metric units; unit scale 1.0.
- Armature root at world origin; character faces project forward axis.
- Apply object transforms before export where appropriate.

## 6. Acceptance criteria
- [ ] Two unrelated characters can stand side by side at believable relative scale.
- [ ] Export axis conversion is tested.

## 7. Risks / decisions to record
Perbedaan historis/visual yang belum terverifikasi harus ditandai, tidak diasumsikan.

## 8. Evidence and completion note
Claude Code must record source path(s), Blender version, script/scene version, output paths, render evidence, known limitations, and verification status in the project's `CHANGELOG.md`. Never mark a historical identity as verified merely because a folder or generated image contains its name.
