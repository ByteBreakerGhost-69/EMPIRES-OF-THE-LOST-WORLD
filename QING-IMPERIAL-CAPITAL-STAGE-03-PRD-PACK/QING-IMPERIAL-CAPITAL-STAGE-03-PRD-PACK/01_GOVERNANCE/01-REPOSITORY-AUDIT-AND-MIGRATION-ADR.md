# 01 — Repository Audit & Migration ADR

**Status:** REQUIRED BEFORE IMPLEMENTATION  
**Decision:** Do not overwrite existing canonical coordinates until audited and approved by the owner.

## 1. Why this ADR exists
The repository's current canonical files already define a Qing capital. The new design direction is materially different in scale and placement. A safe migration is mandatory; silent replacement risks breaking world boundaries, the pre-existing History Hall, Imperial Vault, other landmarks, player saves, NPC anchors and documentation.

## 2. Known legacy values observed during package preparation

| Source file | Legacy value observed | Conflict with proposal |
|---|---|---|
| Root `CLAUDE.md` | Qing centre `(24000,0)`; outer precinct 4,001 × 3,201; Forbidden City 1,201 × 901 | New proposal uses a 5,000 × 10,000 capital envelope and a 1,200 × 1,550 monumental Forbidden City. |
| `WORLD_LAYOUT_MASTER.json` | Qing Bedrock envelope X `[21500,26500)`, Z `[-5000,5000)` | This conveniently matches the new overall envelope after local coordinate translation, but capital subsite geometry needs migration. |
| `WORLD_LAYOUT_MASTER.json` | Forbidden City centre `(24000,0)`, 1,201 × 901 | Conflicts with proposed new palace centre and orientation. |
| `WORLD_LAYOUT_MASTER.json` | Great Imperial History Hall centre `(25300,0)`, 1,201 × 901, floor Y=52, roof Y=109 | Existing surface/separate museum conflicts with new underground museum intent and chronology cutoff. Do not delete or move without decision. |
| `WORLD_LAYOUT_MASTER.json` | Imperial Vault centre `(24000,-900)`, 301 × 241, lowest floor Y=-56 | Conflicts with the proposed larger underground complex envelope and vertical scheme. Existing 8-block world-bottom margin is a special exception requiring ADR and prototype. |
| `docs/04-QING-CAPITAL-MASTERPLAN-PRD.md` | Old land-use schedule and 4,001 × 3,201 compound | Requires coordinated update after owner approval. |
| `docs/05-FORBIDDEN-CITY-BUILDING-SYSTEM-PRD.md` | Old 1,201 × 901 compound, old 161 × 91 Meridian Gate, old hall dimensions | Do not blindly scale every structure by a single multiplier. Re-layout each landmark. |
| `docs/06-GREAT-IMPERIAL-HISTORY-HALL-PRD.md` | Museum chronology includes contemporary China | Conflicts with the owner-approved in-world history cutoff around 1790. This does not mean the existing museum asset may be deleted. |
| `SITE_PLACEMENT_MASTER.json` | Fixed district placements and old historic landmarks | Must be reconciled with new local zoning and all other sites. |

## 3. Required audit tasks for Claude Code

1. Read the current root `CLAUDE.md`, `README-FIRST.md`, `WORLD_LAYOUT_MASTER.json`, `SITE_PLACEMENT_MASTER.json`, `INFRASTRUCTURE_NETWORK_MASTER.json`, `docs/INDEX.md`, all Qing PRDs, building registry, blueprints and relevant local skills.
2. Confirm the current branch, latest commit, working tree status, actual repository paths, world formats, mod version and Java/Bedrock build constraints.
3. Search all references to the legacy palace, outer precinct, History Hall, Imperial Vault, site coordinates, landmark IDs and NPC spawn anchors.
4. Build a machine-readable conflict matrix: old ID, old bounds, new proposed bounds, overlap, migration action, risk, owner approval needed.
5. Check all neighbouring sites and the global Qing/Mongol separation; do not move other civilizations.
6. Check whether the Bedrock 5,000 × 10,000 envelope is the intended playable region or a pre-generated area. Java has a separate 10,000 × 30,000 regional envelope in current canonical data.
7. Produce proposed replacement files under a temporary `stage-03-proposal/` or equivalent branch/folder, not over canonical masters.
8. Run static geometry, JSON schema, overlap and bounds checks on the proposal.
9. Present the migration summary and request explicit owner approval before merging proposal into canonical world data.

## 4. Local coordinate proposal

The pack proposes a city-local coordinate system to avoid confusing local coordinates with the project's global world coordinates:

- Local X: `[0,5000)`.
- Local Z: `[0,10000)`.
- Proposed world translation: `worldX = 21500 + localX`; `worldZ = -5000 + localZ`.
- This maps local `(2500,5000)` to global `(24000,0)`, the existing Qing centre.
- The translation matches the current Bedrock envelope, but it does not automatically authorize changes to canonical sites.

## 5. Proposed palace anchor

- Local Forbidden City centre: `(2600,3275)`.
- Proposed dimensions: 1,200 X × 1,550 Z before rotation.
- Local origin is at the centre for the transform; building drawings use their own southwest-bottom local origin.
- Main axis angle: 2.2° west of geographic north (ADR-005). The original proposal was 2.5°, based on a published interpretation; the evidence check is in `11_MAP_GEOREFERENCE/AXIS_EVIDENCE_RECONCILIATION_REPORT.md`.
- The entire rotated polygon and moat/buffer must be validated against Imperial City, inner-city walls, neighbouring landmark parcels and the overall city bounds.

## 6. Migration choices that must be presented to the owner

For each conflict, Claude must recommend options but not decide silently:

- `KEEP`: preserve legacy site and redesign new palace/city around it.
- `MOVE`: propose new coordinate and provide overlap, route, history and save migration analysis.
- `MERGE`: combine functions only if building program and chronology remain coherent.
- `REPLACE`: only with owner approval, versioned backup, world migration plan and rollback.
- `DEFER`: keep the legacy structure untouched and postpone its migration.

The legacy surface History Hall and legacy Imperial Vault require explicit decisions. The owner previously wants the new underground public History Hall and Treasury, but this does not imply permission to delete or repurpose their older registered builds.

## 7. Stop conditions

Stop before canonical writes or world generation if: an old site is unaccounted for; a major building overlaps; a world envelope is exceeded; the vault clearance is unverified; a foundation overlaps a water route; a migration could overwrite player builds; or a proposed move lacks a rollback.

## 8. Required deliverables

- `INITIAL_STAGE_03_REPOSITORY_AUDIT.md`
- `LEGACY_VS_PROPOSED_CONFLICT_MATRIX.csv`
- `PROPOSED_WORLD_LAYOUT_MASTER.json`
- `PROPOSED_SITE_PLACEMENT_MASTER.json`
- `PROPOSED_INFRASTRUCTURE_NETWORK_MASTER.json`
- `STAGE_03_MIGRATION_ADR.md`
- static validator output and screenshots of proposed plan.

No source-of-truth file may be changed until the owner reviews the ADR and explicitly authorizes the migration.
