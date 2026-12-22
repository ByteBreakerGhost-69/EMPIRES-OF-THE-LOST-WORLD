# GOV-006 — Object and collection naming

**Status:** SPECIFIED / implementable after dependency review  
**Area:** 00_GOVERNANCE  
**Dependencies:** PRD-001; project config; source audit

## 1. Objective
Make .blend files scriptable and easy for Claude Code to inspect.

## 2. Source context and project fit
The project will produce many models and assets; stable naming is essential for automated scripts.

## 3. Deliverables
- D
- e
- f
- i
- n
- e
-  
- o
- b
- j
- e
- c
- t
- ,
-  
- c
- o
- l
- l
- e
- c
- t
- i
- o
- n
- ,
-  
- m
- a
- t
- e
- r
- i
- a
- l
- ,
-  
- b
- o
- n
- e
- ,
-  
- a
- c
- t
- i
- o
- n
- ,
-  
- s
- c
- e
- n
- e
- ,
-  
- a
- n
- d
-  
- f
- i
- l
- e
-  
- n
- a
- m
- i
- n
- g
-  
- s
- c
- h
- e
- m
- a
- s
- .

## 4. Production workflow
1. Define canonical character IDs.
2. Use category collections and subcollections.
3. Name body parts with role suffixes, not arbitrary auto names.
4. Create a validator for duplicate/invalid names.

## 5. Blender and technical requirements
- Collections use numbered stages and semantic labels.
- Objects use ASCII stable IDs plus readable role names.
- Actions include character ID and action label.

## 6. Acceptance criteria
- [ ] No default `Cube.001` or `Armature.001` remains in final files.
- [ ] Validator can locate all required objects by name.

## 7. Risks / decisions to record
Perbedaan historis/visual yang belum terverifikasi harus ditandai, tidak diasumsikan.

## 8. Evidence and completion note
Claude Code must record source path(s), Blender version, script/scene version, output paths, render evidence, known limitations, and verification status in the project's `CHANGELOG.md`. Never mark a historical identity as verified merely because a folder or generated image contains its name.
