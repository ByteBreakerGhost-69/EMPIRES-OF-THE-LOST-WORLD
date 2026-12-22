---
name: puzzle-progression-and-quest-state
description: Implement temple puzzles, quest state and idempotent Lost Atlas rewards.
---

# Puzzle Progression and Quest State Skill

## Use when
Building ancient temples, puzzle rooms, clue progression, atlas unlocks or quest rewards.

## Procedure
1. Read PRD 09 and `data/PUZZLE_STATE_TEMPLATE.json`.
2. Define each puzzle precondition, clue, action, success, failure, reset and persistent flag.
3. Use stable world quest ID and atomic transition with idempotency key.
4. Provide recovery path; no mandatory unique key can be consumed or permanently lost.
5. First completed temple grants one world-shared atlas; second grants unique non-duplicate reward.
6. Test death, multiplayer, unload/reload, repeated activation and crash mid-reward.
7. Verify both temples remain beatable without coordinates or external map.

## Never
Do not add map shards to v1.0 unless an ADR approves; do not create a duplicate atlas; do not allow permanent softlock.


## v3.0 lowland construction rule
All project sites must follow `WORLD_LAYOUT_MASTER.json`: low-relief lowland only, nominal Y=64, no mountain/alpine terrain. Major structures require dimensioned plans, elevations, sections, site survey, drainage and material take-off.
