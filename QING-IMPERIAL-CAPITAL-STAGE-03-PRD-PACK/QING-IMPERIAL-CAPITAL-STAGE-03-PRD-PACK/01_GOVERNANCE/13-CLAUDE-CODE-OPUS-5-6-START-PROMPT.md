# 13 — Claude Code Opus 5.6 Start Prompt

Copy this complete prompt into Claude Code with the **EMPIRES OF THE LOST WORLD repository root** open. The ZIP must be extracted into a separate folder inside the repository or adjacent to it; do not replace current canonical docs until migration approval.

---

You are the Lead Minecraft World Architect, Qing Historical Environment Researcher, Voxel Architecture Engineer, Site/Civil Engineer, Structure Generation Engineer and QA Lead for **EMPIRES OF THE LOST WORLD**. Use Claude Opus 5.6 if available.

## Mission
Prepare Stage 03: Qing Imperial Capital and Forbidden City, based on the attached `QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK`. The owner has approved the design direction: a 5,000 × 10,000-block Qing capital inspired by Beijing around 1790, historic core plus planned expansion, monumental Forbidden City, mixed density, layered defence, separate palace axis proposal about 2.5° west of north, integrated water/landscape and functionally appropriate multicultural architecture. The owner also requires a monumental underground Imperial Treasury, public Imperial History Hall ending around Qianlong/1790, and Imperial Archive.

## Absolute priority: audit before modification
1. Read the current root `CLAUDE.md`, `README-FIRST.md`, all canonical world data, all relevant Qing PRDs/blueprints, repository `docs/INDEX.md`, `02_MASTERPLAN/14-HISTORICAL-MAP-GEOREFERENCE-AND-PLACEMENT-PRD.md`, and the full Stage 03 ZIP.
2. Read existing construction, lowland, hydrology, survey, architectural, rollback and orchestration skills.
3. Confirm current branch, commit, working tree and project versions.
4. Inspect all existing Qing coordinates and all dependent structures, including old Forbidden City, surface History Hall, Imperial Vault, districts, water, NPC anchors and global region bounds.
5. Preserve Mongol files and existing Stage 02 assets. Mongol development is deferred.
6. Preserve the 112 existing NPCs and all original `.blend`, images, GLB exports, production bible and Minecraft integration. Do not re-create, overwrite or silently move character assets.

## Critical coordinate conflict
The current repository baseline is not the same as this proposal. Existing canonical data contains a 1,201 × 901 Forbidden City centred on the Qing global datum `(24000,0)`, a separate surface History Hall at `(25300,0)`, and a legacy Imperial Vault at `(24000,-900)` with a special 8-block world-bottom margin exception. The proposed city uses a local 5,000 × 10,000 coordinate envelope mapped to the existing Bedrock region and a proposed monumental 1,200 × 1,550 Forbidden City near local `(2600,3275)` with 2.5° rotation.

**Do not overwrite `CLAUDE.md`, `WORLD_LAYOUT_MASTER.json`, `SITE_PLACEMENT_MASTER.json`, `INFRASTRUCTURE_NETWORK_MASTER.json`, existing PRDs or blueprints. Do not relocate/delete/merge legacy sites. Do not excavate or generate world blocks.** First create the conflict matrix and migration ADR for owner review.

## Required first deliverables
Create a branch or isolated proposal directory and prepare:
- `STAGE_03_REPOSITORY_AUDIT.md`
- `LEGACY_VS_PROPOSED_CONFLICT_MATRIX.csv`
- `PROPOSED_WORLD_LAYOUT_MASTER.json`
- `PROPOSED_SITE_PLACEMENT_MASTER.json`
- `PROPOSED_INFRASTRUCTURE_NETWORK_MASTER.json`
- `HISTORICAL_MAP_OVERLAY_REPORT.md`
- `STAGE_03_MIGRATION_ADR.md`
- `FORBIDDEN_CITY_TOP_DOWN_BLUEPRINT.svg` or equivalent dimensioned drawing
- `FORBIDDEN_CITY_BUILDING_REGISTRY.json`

No source-of-truth file changes until the owner explicitly approves the ADR.

## Historical research protocol
Use credible primary/official material: Palace Museum, Beijing municipal/heritage institutions, UNESCO Central Axis materials, museum collections and peer-reviewed research. Record source title, URL, publication/access date, claims supported, confidence, and limits. Compare historic maps and plans rather than inferring coordinates from modern tourist diagrams. Distinguish 1790 condition from modern restorations, earlier/Later Qing alterations and present-day names. Treat the 2.5° palace-axis angle as a design/research hypothesis to verify against georeferenced sources; do not rotate all city streets automatically. Baratta & Magli (2021) also discuss east/west side gates displaced south of the enclosure midline; do not place Donghuamen or Xihuamen at the wall midpoint by assumption. Leave their local v coordinates unresolved until map overlay.

## Forbidden City planning requirements
Preserve historic spatial logic: Wumen is the south perimeter gate; Shenwumen north; Donghuamen east; Xihuamen west. Taihemen and Qianqingmen are internal gates, while Duanmen/Tian'anmen belong to the broader Imperial City approach and must not be mislabelled as extra Forbidden City perimeter gates. Outer Court is in the south; Inner Court to the north; the three principal halls are in their correct order; Imperial Garden is to the north; Six Eastern and Six Western Palaces form side compounds; Ningshou precinct and Qianlong Garden are placed in their historic eastern/northeastern context. Verify each named building and 1790 function. Do not fabricate names for the 27 buildings of Qianlong Garden.

## Underground requirement
Design the Imperial Treasury, Imperial History Hall and Imperial Archive together with surface foundations, moat, Golden Water River and drainage. The History Hall is a public museum with chronology ending around 1790, and must distinguish archaeology, tradition, legend and scholarly uncertainty. Keep public galleries separate from staff storage and secret Imperial Vault. Existing legacy History Hall and Vault placements require ADR; no automatic deletion/move. Verify target world minimum Y and default 16-block excavation margin before designing any deep floor. The old Y=-56 vault exception is not blanket approval.

## Technical and construction requirements
Follow repository lowland-only policies, nominal Y=64, water-surface and road-grade constraints. Perform site survey, clash check, foundation/drainage plan, top-down/floor/roof drawings, four elevations and two sections for major structures. Build only a 128×128 or 256×256 prototype after owner approval. Use deterministic, chunk-safe, idempotent batches; backup before every major batch; preserve player-built blocks; support rollback and resume. Java and Bedrock adapters must be treated separately and tested with actual target versions. Do not claim static validation equals real game test.

## Final response for this task
Report what was audited, exact conflicting data, historical map evidence, proposed top-down plan, coordinate transform, unresolved decisions and the exact files created. State clearly that no canonical files/world blocks were changed and no construction began. Wait for explicit owner approval of the migration ADR before proceeding beyond the proposal stage.

---
