# GOV-003 — Historical evidence register

**Status:** SPECIFIED / implementable after dependency review  
**Area:** 00_GOVERNANCE  
**Dependencies:** PRD-001; project config; source audit

## 1. Objective
Prevent generated content from being mistaken for authenticated historical fact.

## 2. Source context and project fit
The project includes named historical figures and role-based generic NPC slots. The year 1790 is a hard temporal frame requiring verification of life dates and office tenure.

## 3. Deliverables
- C
- r
- e
- a
- t
- e
-  
- a
-  
- c
- l
- a
- i
- m
-  
- r
- e
- g
- i
- s
- t
- e
- r
-  
- w
- i
- t
- h
-  
- s
- t
- a
- t
- u
- s
-  
- V
- E
- R
- I
- F
- I
- E
- D
- ,
-  
- N
- E
- E
- D
- S
-  
- V
- E
- R
- I
- F
- I
- C
- A
- T
- I
- O
- N
- ,
-  
- o
- r
-  
- G
- E
- N
- E
- R
- I
- C
-  
- F
- I
- C
- T
- I
- O
- N
- A
- L
- .

## 4. Production workflow
1. Record each historical name exactly as sourced.
2. Verify date range and office separately.
3. Maintain source URL/title and access date in notes.
4. Use generic role labels if no suitable historical name is verified.

## 5. Blender and technical requirements
- Historical notes remain external Markdown/JSON metadata; do not bake uncertain claims into textures.
- Character filenames use stable IDs independent of uncertain transliteration.

## 6. Acceptance criteria
- [ ] Every named character has evidence or an explicit uncertainty label.
- [ ] Generic NPCs are never labelled as real people.

## 7. Risks / decisions to record
Perbedaan historis/visual yang belum terverifikasi harus ditandai, tidak diasumsikan.

## 8. Evidence and completion note
Claude Code must record source path(s), Blender version, script/scene version, output paths, render evidence, known limitations, and verification status in the project's `CHANGELOG.md`. Never mark a historical identity as verified merely because a folder or generated image contains its name.
