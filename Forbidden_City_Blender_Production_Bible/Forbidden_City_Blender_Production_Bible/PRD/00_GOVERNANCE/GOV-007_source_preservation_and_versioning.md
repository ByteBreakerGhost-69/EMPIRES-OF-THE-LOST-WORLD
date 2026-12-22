# GOV-007 — Source preservation and versioning

**Status:** SPECIFIED / implementable after dependency review  
**Area:** 00_GOVERNANCE  
**Dependencies:** PRD-001; project config; source audit

## 1. Objective
Protect the original source ZIP and make iterations reversible.

## 2. Source context and project fit
The original 78 JPEGs are the only user-provided visual basis.

## 3. Deliverables
- C
- r
- e
- a
- t
- e
-  
- i
- m
- m
- u
- t
- a
- b
- l
- e
-  
- s
- o
- u
- r
- c
- e
-  
- p
- o
- l
- i
- c
- y
- ,
-  
- v
- e
- r
- s
- i
- o
- n
- e
- d
-  
- w
- o
- r
- k
-  
- f
- o
- l
- d
- e
- r
- s
- ,
-  
- a
- n
- d
-  
- r
- e
- c
- o
- v
- e
- r
- y
-  
- i
- n
- s
- t
- r
- u
- c
- t
- i
- o
- n
- s
- .

## 4. Production workflow
1. Hash every source file.
2. Copy references into source-only folder.
3. Write generated output elsewhere.
4. Record every destructive or structural change in CHANGELOG.

## 5. Blender and technical requirements
- Git-friendly text and script files.
- Large binary .blend files can be versioned by milestone or external LFS if available.
- Never overwrite source images.

## 6. Acceptance criteria
- [ ] Source hashes remain unchanged.
- [ ] A clean rebuild can be performed from source plus scripts.

## 7. Risks / decisions to record
Perbedaan historis/visual yang belum terverifikasi harus ditandai, tidak diasumsikan.

## 8. Evidence and completion note
Claude Code must record source path(s), Blender version, script/scene version, output paths, render evidence, known limitations, and verification status in the project's `CHANGELOG.md`. Never mark a historical identity as verified merely because a folder or generated image contains its name.
