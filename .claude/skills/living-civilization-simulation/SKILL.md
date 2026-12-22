---
name: living-civilization-simulation
description: Implement tiered NPC routines, settlement economy and persistent simulation.
---

# Living Civilization Simulation Skill

## Use when
Creating NPC routines, schedule systems, settlement economy, local guards or distant simulation.

## Procedure
1. Read PRD 08, PRD 10 and NPC schema.
2. Use stable IDs, homes, workplaces, schedules, needs, current intent, tier and persistent timestamps.
3. Use active near-player entities only in bounded counts; abstract distant regions as ledgers.
4. Schedule event-driven updates, not full entity pathfinding every tick.
5. Use bounded resource stock and explicit inputs/outputs; make trade transactions exactly-once.
6. Patrol/defence is local only. Add automated test that rejects inter-empire aggression.
7. Test NPC stuck recovery, unload/reload, UUID uniqueness and population reconciliation.

## Never
Do not maintain thousands of always-loaded entities; do not spawn huge background herds; do not introduce war, invasion or raiding logic in v1.0.


## v3.0 lowland construction rule
All project sites must follow `WORLD_LAYOUT_MASTER.json`: low-relief lowland only, nominal Y=64, no mountain/alpine terrain. Major structures require dimensioned plans, elevations, sections, site survey, drainage and material take-off.
