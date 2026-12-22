# GOV-009 — Character identity and variant policy

**Status:** SPECIFIED / implementable after dependency review  
**Area:** 00_GOVERNANCE  
**Dependencies:** PRD-001; project config; source audit

## 1. Objective
Manage duplicate appearances and office changes without multiplying the same model unnecessarily.

## 2. Source context and project fit
The same historical figure can appear under more than one institutional folder, and some assets are prostration variants.

## 3. Deliverables
- C
- r
- e
- a
- t
- e
-  
- m
- a
- s
- t
- e
- r
- -
- c
- h
- a
- r
- a
- c
- t
- e
- r
-  
- r
- e
- g
- i
- s
- t
- r
- y
-  
- w
- i
- t
- h
-  
- c
- o
- s
- t
- u
- m
- e
-  
- v
- a
- r
- i
- a
- n
- t
- s
-  
- a
- n
- d
-  
- a
- c
- t
- i
- o
- n
-  
- r
- e
- f
- e
- r
- e
- n
- c
- e
- s
- .

## 4. Production workflow
1. Normalize filenames to a provisional character key.
2. Review duplicate entries across folders.
3. Keep one master mesh/rig where the person is the same.
4. Create separate costume variant collections only when references justify them.

## 5. Blender and technical requirements
- Use linked collections or library overrides where appropriate.
- Action clips are stored on master rig.
- Variant metadata records source references.

## 6. Acceptance criteria
- [ ] No duplicate character is created just because a pose image exists.
- [ ] Distinct office uniforms remain separable when needed.

## 7. Risks / decisions to record
Perbedaan historis/visual yang belum terverifikasi harus ditandai, tidak diasumsikan.

## 8. Evidence and completion note
Claude Code must record source path(s), Blender version, script/scene version, output paths, render evidence, known limitations, and verification status in the project's `CHANGELOG.md`. Never mark a historical identity as verified merely because a folder or generated image contains its name.
