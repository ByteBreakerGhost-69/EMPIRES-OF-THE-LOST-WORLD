# GOV-002 — Reference audit protocol

**Status:** SPECIFIED / implementable after dependency review  
**Area:** 00_GOVERNANCE  
**Dependencies:** PRD-001; project config; source audit

## 1. Objective
Create a reliable audit method for every source reference image.

## 2. Source context and project fit
All 78 images are JPEG sheets; visible contact sheets show front/back/side views and additional action or close-up panels, including separate bowing/prostration sheets.

## 3. Deliverables
- G
- e
- n
- e
- r
- a
- t
- e
-  
- a
- n
-  
- i
- m
- a
- g
- e
-  
- a
- u
- d
- i
- t
-  
- s
- p
- r
- e
- a
- d
- s
- h
- e
- e
- t
- ,
-  
- v
- i
- s
- u
- a
- l
-  
- n
- o
- t
- e
- s
- ,
-  
- u
- n
- c
- e
- r
- t
- a
- i
- n
- t
- y
-  
- t
- a
- g
- s
- ,
-  
- a
- n
- d
-  
- s
- o
- u
- r
- c
- e
- -
- t
- o
- -
- m
- o
- d
- e
- l
-  
- m
- a
- p
- p
- i
- n
- g
- .

## 4. Production workflow
1. Open every image at full resolution.
2. Record visible view labels, costume layers, silhouette, colors, accessories, and any text that can be read reliably.
3. Tag unreadable or conflicting details.
4. Link pose-only sheets to the correct character master.

## 5. Blender and technical requirements
- Keep the image in a non-rendering reference collection or external docs.
- Do not pack duplicate references into every .blend without reason.
- Store relative paths in metadata.

## 6. Acceptance criteria
- [ ] All 78 files have an audit row.
- [ ] Each image maps to a character master, pose reference, or unresolved record.
- [ ] Conflicts are listed, not silently corrected.

## 7. Risks / decisions to record
Perbedaan historis/visual yang belum terverifikasi harus ditandai, tidak diasumsikan.

## 8. Evidence and completion note
Claude Code must record source path(s), Blender version, script/scene version, output paths, render evidence, known limitations, and verification status in the project's `CHANGELOG.md`. Never mark a historical identity as verified merely because a folder or generated image contains its name.
