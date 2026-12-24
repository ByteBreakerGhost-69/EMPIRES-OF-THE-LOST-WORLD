# QING IMPERIAL CAPITAL — STAGE 03 PRD PACK

**Pack version:** 0.1.0  
**Project:** EMPIRES OF THE LOST WORLD  
**Target setting:** Beijing and Qing imperial court, Qianlong era, around 1790  
**Owner-approved direction:** 5,000 × 10,000-block capital planning envelope; historically grounded Beijing core plus planned expanded districts; monumental Forbidden City; mixed urban density; layered defence; cardinal city grid with a separate 2.2° main palace axis (ADR-005; first proposed as 2.5°); integrated water, landscape and underground planning; multicultural architecture according to function.

## What this ZIP contains

This is a design and engineering specification package, not a generated Minecraft world. It contains separate PRDs, a proposed coordinate model, machine-readable registries, a schematic top-down SVG, an evidence register, construction controls, acceptance gates and a Claude Code execution prompt.

## Read in this order

1. `01_GOVERNANCE/00-PACK-CHARTER-AND-DECISION-REGISTER.md`
2. `01_GOVERNANCE/01-REPOSITORY-AUDIT-AND-MIGRATION-ADR.md`
3. `02_MASTERPLAN/02-CAPITAL-MASTERPLAN-PRD.md`
4. `03_FORBIDDEN_CITY/03-FORBIDDEN-CITY-SITE-AND-TOP-DOWN-BLUEPRINT-PRD.md`
5. `03_FORBIDDEN_CITY/04-OUTER-COURT-AND-CEREMONIAL-AXIS-PRD.md`
6. `03_FORBIDDEN_CITY/05-INNER-COURT-AND-RESIDENTIAL-PALACES-PRD.md`
7. `03_FORBIDDEN_CITY/06-NINGSHOU-PRECINCT-AND-QIANLONG-GARDEN-PRD.md`
8. `04_UNDERGROUND_COMPLEX/07-IMPERIAL-UNDERGROUND-COMPLEX-PRD.md`
9. `02_MASTERPLAN/08-WATER-DEFENCE-AND-INFRASTRUCTURE-PRD.md`
10. `05_ARCHITECTURE/09-QING-ARCHITECTURAL-STYLE-BIBLE.md`
11. `05_ARCHITECTURE/10-BUILDING-LANDMARK-REGISTRY-AND-DATA-CONTRACT.md`
12. `06_CONSTRUCTION/11-SITE-SURVEY-CONSTRUCTION-AND-GENERATION-PRD.md`
13. `07_QA/12-VALIDATION-AND-ACCEPTANCE-PRD.md`
14. `02_MASTERPLAN/14-HISTORICAL-MAP-GEOREFERENCE-AND-PLACEMENT-PRD.md`
15. `01_GOVERNANCE/13-CLAUDE-CODE-OPUS-5-6-START-PROMPT.md`

Machine-readable proposals are under `08_DATA/`; the schematic map and legend are under `09_BLUEPRINTS/`; sources and provenance are under `10_REFERENCES/`.

## Critical coordinate conventions

- City-local planning coordinates: `X=[0,5000)`, `Z=[0,10000)`.
- Local `+X` = east; local `+Z` = south; north = `-Z`.
- World mapping proposed for the Bedrock 5,000 × 10,000 envelope: `worldX = 21500 + localX`, `worldZ = -5000 + localZ`.
- Bounds are minimum-inclusive / maximum-exclusive.
- The 2.2° main axis (ADR-005) is a design decision for the Forbidden City axis and the ceremonial axis. It does **not** rotate the city grid, and it does not set the orientation of individual buildings.
- Every dimension is Minecraft blocks, not metres.

## Important repository migration warning

The current repository's root `CLAUDE.md`, `WORLD_LAYOUT_MASTER.json`, `SITE_PLACEMENT_MASTER.json`, and existing PRDs contain earlier Qing-capital placements and dimensions. In particular, the prior Forbidden City is 1,201 × 901 at the Qing global centre, while this pack proposes a monumental 1,200 × 1,550 local envelope north of the city centre. Existing History Hall and Imperial Vault placements also need reconciliation.

**Claude Code must not overwrite canonical repository data, move legacy structures, excavate, or generate city blocks just because this ZIP contains a proposal.** First audit the exact current files, produce a conflict report and ADR, and stop for owner approval before promoting this proposed layout to canonical data.

## Scope guardrails

- Qing capital / Forbidden City only for this Stage 03 pack. Mongol work is deferred; preserve existing Mongol files and coordinates.
- Keep the lowland-only requirement, nominal terrain datum Y=64 and terrain constraints from the repository's root `CLAUDE.md` and canonical world data.
- Preserve all 112 existing NPC models, Blender masters, source images, production bible and Stage 02 integration. Do not re-create or overwrite them.
- Do not claim any proposed district boundary or building placement is a surveyed historical map coordinate.
- Separate `HISTORICAL_CORE`, `EXPANDED_CANON` and `GAMEPLAY_FACILITY` records.
- No full-city generation in one run. Build a small prototype after approval, with backup, rollback, dry-run, idempotency and in-game evidence.

## Status terminology

`OWNER_APPROVED` = explicitly selected by the project owner.  
`PROPOSED` = design recommendation in this package, not yet promoted to canonical.  
`HISTORICAL_REFERENCE` = source-backed historical identity or broad relationship, still needing exact map registration if used as a coordinate.  
`LEGACY_CONFLICT` = value found in existing repository that conflicts with the new proposal.  
`UNVERIFIED` = needs further research, survey or owner decision.
