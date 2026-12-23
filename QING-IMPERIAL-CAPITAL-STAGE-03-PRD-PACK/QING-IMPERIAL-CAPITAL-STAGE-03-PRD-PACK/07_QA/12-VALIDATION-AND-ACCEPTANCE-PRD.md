# 12 — Validation & Acceptance PRD

## 1. Quality objective
A structure or district is complete only when the actual game build is verified. A successful JSON validator or attractive concept render does not prove that a world imports, water behaves, an NPC can navigate, or save data persists.

## 2. Validation layers

### Layer A — Static data
- JSON schema validation.
- ID uniqueness.
- local/world coordinate transform checks.
- min-inclusive/max-exclusive bounds.
- district partition and parent-child containment.
- overlap detection for independent parcels.
- rotation polygon validity and raster seam checks.
- vertical build limits and excavation safety margin.
- water network inlet/outlet declarations.
- historic/expanded/gameplay classification and provenance.

### Layer B — Blueprint QA
- plan/elevation/section dimensions agree.
- room and doorway sizes valid.
- roof and beam support complete.
- accessible player paths.
- NPC route anchors do not clip doors or stairs.
- water crossings and service access.
- surface/underground collision check.

### Layer C — Real game QA
- import/open target world.
- walk all public routes.
- inspect exterior and interior from multiple views.
- verify block palette, textures and lighting with no shaders.
- water flow and chunk-boundary save/reload test.
- NPC spawn/navigation test using existing NPC IDs.
- collision/suffocation check.
- performance test at agreed view distances.
- world close/reopen and backup restore test.

## 3. Historic and cultural review

For each landmark:
- confirm name, Chinese characters and pinyin;
- confirm existence by target period where possible;
- distinguish actual building from later reconstruction or modern museum name;
- confirm exact site using map or plan, not a search snippet;
- separate building's historical function from proposed gameplay role;
- review culturally specific symbols and religious spaces;
- label artistic reconstruction and uncertain interpretation.

## 4. Acceptance status values

`PASSED`, `FAILED`, `PARTIALLY_VERIFIED`, `NOT_TESTED`, `BLOCKED`, `OWNER_REVIEW_REQUIRED`.

The report must say what evidence supports each status. A missing screenshot or unavailable test environment must remain not tested/blocked; do not infer pass.

## 5. Minimum evidence per major structure

- top-down plan and four elevations;
- two sections;
- in-game exterior screenshots from four sides;
- interior walkthrough screenshots;
- site survey and as-built bounds;
- material take-off and generated block count;
- collision/pathing report;
- water and drainage test if applicable;
- save/reload log;
- backup/rollback proof;
- historic reference/provenance entry.

## 6. Stage 03 phase acceptance gates

- Gate 0: repository audit, legacy conflict report, owner approval of migration ADR.
- Gate 1: approved capital masterplan, palace orientation and historic map overlay.
- Gate 2: approved Forbidden City top-down blueprint, building registry and water/defence overlay.
- Gate 3: site survey, elevation, foundations, underground and outfall design.
- Gate 4: one 128×128/256×256 district prototype and one hero building prototype.
- Gate 5: scale construction district by district.

## 7. Required reports

- `STAGE_03_REPOSITORY_AUDIT.md`
- `HISTORICAL_PROVENANCE_AND_UNCERTAINTY_REPORT.md`
- `MASTERPLAN_GEOMETRY_VALIDATION.md`
- `LEGACY_MIGRATION_CONFLICT_MATRIX.csv`
- `SITE_SURVEY_AND_FOUNDATION_REPORTS/`
- `STRUCTURE_AS_BUILT_REPORTS/`
- `BATCH_GENERATION_MANIFEST.json`
- `PERFORMANCE_AND_SAVE_RELOAD_REPORT.md`
- `OWNER_ACCEPTANCE_CHECKLIST.md`

## 8. Stop conditions

Stop and report if any coordinate conflicts with canonical data, any major site is unregistered, palace axis rasterisation creates gaps, terrain violates lowland limits, a basement lacks safe clearance or outfall, a player build may be overwritten, the target platform API is unverified, backup/rollback is absent, or the prototype fails in the game.
