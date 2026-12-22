# GOV-001 — Project production charter

**Status:** SPECIFIED / implementable after dependency review  
**Area:** 00_GOVERNANCE  
**Dependencies:** PRD-001; project config; source audit

## 1. Objective
Establish the authoritative scope for the Qing-era Forbidden City NPC 3D asset project.

## 2. Source context and project fit
The package contains 2D Minecraft/voxel reference sheets and incomplete category folders. The production target is a unified, reusable Blender asset library for a world set around Qianlong-era Qing China, approximately 1790.

## 3. Deliverables
- P
- r
- o
- d
- u
- c
- e
-  
- a
- n
-  
- a
- p
- p
- r
- o
- v
- e
- d
-  
- s
- c
- o
- p
- e
-  
- d
- o
- c
- u
- m
- e
- n
- t
- ,
-  
- d
- e
- l
- i
- v
- e
- r
- a
- b
- l
- e
-  
- m
- a
- t
- r
- i
- x
- ,
-  
- r
- e
- s
- p
- o
- n
- s
- i
- b
- i
- l
- i
- t
- y
-  
- m
- a
- p
- ,
-  
- p
- h
- a
- s
- e
-  
- g
- a
- t
- e
- s
- ,
-  
- a
- n
- d
-  
- d
- e
- c
- i
- s
- i
- o
- n
-  
- l
- o
- g
- .

## 4. Production workflow
1. Read source README and inventory before editing.
2. Separate source-derived facts, verified historical context, and design assumptions.
3. Define a first milestone of one representative character per major family before scaling to the full roster.
4. Freeze naming and export conventions before batch creation.

## 5. Blender and technical requirements
- Use Blender 5.2 LTS as the production baseline; test scripts on Blender 5.3 stable.
- Treat .blend as master; GLB as preview/game interchange; FBX only when needed.
- Keep all original JPEGs immutable.

## 6. Acceptance criteria
- [ ] The scope is explicit and versioned.
- [ ] No unverified detail is written as fact.
- [ ] Each category has an owner and completion state.

## 7. Risks / decisions to record
Perbedaan historis/visual yang belum terverifikasi harus ditandai, tidak diasumsikan.

## 8. Evidence and completion note
Claude Code must record source path(s), Blender version, script/scene version, output paths, render evidence, known limitations, and verification status in the project's `CHANGELOG.md`. Never mark a historical identity as verified merely because a folder or generated image contains its name.
