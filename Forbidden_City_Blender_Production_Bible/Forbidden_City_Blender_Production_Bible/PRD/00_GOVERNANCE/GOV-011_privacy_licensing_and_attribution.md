# GOV-011 — Privacy, licensing and attribution

**Status:** SPECIFIED / implementable after dependency review  
**Area:** 00_GOVERNANCE  
**Dependencies:** PRD-001; project config; source audit

## 1. Objective
Track rights and provenance of references, textures, and generated outputs.

## 2. Source context and project fit
The uploaded references may contain generated imagery or third-party material; provenance should not be guessed.

## 3. Deliverables
- C
- r
- e
- a
- t
- e
-  
- a
- s
- s
- e
- t
-  
- p
- r
- o
- v
- e
- n
- a
- n
- c
- e
-  
- t
- a
- b
- l
- e
-  
- a
- n
- d
-  
- u
- s
- a
- g
- e
-  
- n
- o
- t
- e
- s
- .

## 4. Production workflow
1. Record origin as user-provided ZIP for the supplied sheets.
2. Do not strip or falsify embedded provenance.
3. Record licenses for any external textures or models introduced later.
4. Prefer original procedural assets over copying unrelated downloadable models.

## 5. Blender and technical requirements
- No external asset is embedded without a license note.
- Generated scripts and geometry remain in the project.

## 6. Acceptance criteria
- [ ] Every external dependency is traceable.
- [ ] No unsupported rights claims.

## 7. Risks / decisions to record
Perbedaan historis/visual yang belum terverifikasi harus ditandai, tidak diasumsikan.

## 8. Evidence and completion note
Claude Code must record source path(s), Blender version, script/scene version, output paths, render evidence, known limitations, and verification status in the project's `CHANGELOG.md`. Never mark a historical identity as verified merely because a folder or generated image contains its name.
