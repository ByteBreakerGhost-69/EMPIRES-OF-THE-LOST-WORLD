# Pack Manifest — EMPIRES OF THE LOST WORLD v3.0

## Purpose
Construction-first engineering specification for a large Minecraft world with two distant civilizations, a fully lowland authored setting, architecture, infrastructure, NPC life, exploration and separate Java/Bedrock implementation plans.

## Included inventory
- 33 numbered PRDs: `docs/00` through `docs/32`.
- 14 architectural blueprint sheets: `docs/blueprints/00` through `docs/blueprints/13`.
- 38 registered building/structure archetypes in `blueprints/json/structure_registry.json`.
- 16 local Claude Code skills in `.claude/skills/`.
- 29 acceptance tests in `tests/acceptance-test-catalog.json`; all begin as `NOT_RUN`.
- 10 JSON data/schema files, including canonical world layout, site placements and infrastructure network.
- CSV dimension schedule, settlement/puzzle templates, construction/release checklists, provenance templates and the static validator.

## Canonical data order
1. `WORLD_LAYOUT_MASTER.json` — global coordinates, regional envelopes, lowland datum and vertical build limits.
2. `SITE_PLACEMENT_MASTER.json` — district/village/camp parcel bounds.
3. `INFRASTRUCTURE_NETWORK_MASTER.json` — road, trail, river and canal center-lines.
4. `blueprints/json/structure_registry.json` — canonical structure dimensions and vertical bounds.
5. `blueprints/blueprint-dimension-schedule.csv` — machine-readable schedule derived from the registry.
6. Relevant PRD and blueprint sheets — construction intent, levels, room programme and acceptance conditions.

When a numeric conflict is found, do not guess. Stop, record the issue, update the canonical source and all dependent files together, then rerun the validator.

## Project invariants
- All authored world sites and main travel corridors are lowland; no mountain/highland setting.
- Nominal finished ground is Y=64; low-relief terrain and hydrology rules are specified in the master world layout.
- Qing and Mongol empires are far apart. No inter-empire war is implemented in V1.0.
- Java and Bedrock have separate tested implementation adapters.
- Construction proceeds in small, backed-up, deterministic batches; full-region generation must wait for vertical-slice evidence.

## Validation status
Run `python scripts/validate_pack.py` from the extracted project root. A passing result is static validation of the authored documents/data only. It is not evidence of Minecraft world import, mod compilation, Script API compatibility, in-game behavior, shader support or performance. Every in-game acceptance test remains `NOT_RUN` until evidence is attached.
