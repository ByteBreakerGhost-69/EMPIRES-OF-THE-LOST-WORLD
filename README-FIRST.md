# README FIRST — EMPIRES OF THE LOST WORLD v3.0

This pack is the engineering specification for a large Minecraft world built around two distant civilizations: the Qing Empire and Mongol Empire. Its focus is **world construction, architecture, lowland terrain, infrastructure, NPC life, exploration, and platform implementation**.

## Fundamental setting change
The entire authored project setting is lowland. Use broad plains, lowland steppe, meadows, lowland forests, river plains and a desert basin. No mountain ranges, alpine biomes or mountain-dependent landmarks. The **Temple of the Eternal Plain** is a freestanding lowland monument on a river plain.

## Canonical files
- `PACK-MANIFEST.md` — inventory and canonical source-of-truth order.
- `CLAUDE.md` — primary Claude Code rules.
- `START_HERE_PROMPT.md` — full startup prompt for Claude Opus.
- `WORLD_LAYOUT_MASTER.json` — regions, coordinates, vertical datum and lowland constraints.
- `SITE_PLACEMENT_MASTER.json` — fixed district/village/camp parcels and calculated bounds.
- `INFRASTRUCTURE_NETWORK_MASTER.json` — fixed avenue, road, caravan trail, river and canal centre-lines.
- `blueprints/json/structure_registry.json` — 38 building/structure archetypes.
- `blueprints/blueprint-dimension-schedule.csv` — machine-readable dimension table.
- `docs/00..32` — 33 PRDs covering the project and engineering domains.
- `docs/blueprints/` — architectural sheets for major buildings and standard kits.
- `.claude/skills/` — 16 local Claude Code engineering skills.
- `scripts/validate_pack.py` — static checks for JSON, geometry, coordinates, lowland constraints and site overlaps.
- `tests/acceptance-test-catalog.json` — test catalogue; all entries start `NOT_RUN`.

## Start procedure
1. Extract this ZIP.
2. Open the extracted directory as the project root in Claude Code.
3. Select Claude Opus available to you.
4. Ask Claude to read `CLAUDE.md`, then execute `START_HERE_PROMPT.md`.
5. Require it to run `python scripts/validate_pack.py` and include exact output.
6. Require an initial repository/toolchain audit before implementation.
7. Build a small vertical slice before attempting full-region construction.

## Reading dimensions
All measurements are Minecraft blocks. `151×111×69` means external X-width × Z-length × vertical extent. Footprint is a plan envelope, not gross floor area. Full construction requires floor plans, elevations, sections, material palette, exact block quantity and in-game test evidence.

## Scope
V1.0 also excludes war between the Qing and Mongol empires. Their troops may patrol, train and defend their own settlements.

## Validation honesty
Passing `validate_pack.py` verifies static data rules only. It does not prove a Minecraft world imports, a mod compiles, NPC behavior works, shader support exists or FPS targets are achieved. Those require real game tests and evidence.
