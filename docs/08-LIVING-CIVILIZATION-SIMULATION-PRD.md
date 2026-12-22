# 08 — Living Civilization Simulation PRD

## 1. Goal and non-goals
Deliver believable daily life through observable routines and persistent settlement state. V1.0 includes civilian routines, economy, resource production, guard duty, patrols, military hierarchy, animal care, training and rest. **Non-goal:** inter-empire war, raids, invasion, conquest or autonomous Qing–Mongol conflict. No hidden warfare state may progress in V1.0.

## 2. Simulation tiers
- **Tier A — Loaded/near player:** full entity behaviour, short-range navigation, work/needs routine, interaction and combat only for local defence. Keep active population bounded by test profile.
- **Tier B — Nearby but not directly visible:** reduced updates, coarse schedules and cached goals. Do not run full pathfinding for every actor each tick.
- **Tier C — Unloaded/distant:** abstract settlement simulation with integer population by role, food, water, materials, health/morale proxy, production and time-since-update. No entity ticking. On load, reconcile only a bounded number of representative entities.
- **Tier D — Dormant/hibernated:** minimal persisted state, no continuous calculation. Recompute on demand using elapsed world time, clamped to prevent runaway resource creation.

## 3. Actor model
Each NPC has stable UUID, faction, culture/profile, role, home node, workplace node, schedule, needs vector, inventory abstraction, health, skill, social links (optional), current intent, last-save tick, version and migration data. Roles include resident, farmer/herder, cook, trader, blacksmith, artisan, child/elder (optional), guard, archer, cavalry, elite guard, commander, captain, healer and leader. Do not store unique persistent state only in transient entity tags if those tags can be lost on unload/death.

## 4. Daily schedule
Define local-world time intervals as configurable keys, not hard-coded absolute ticks: wake, wash/prepare, breakfast, commute, work, meal, work/market, rest/social, guard shift or training, dinner, home, sleep. Role-specific variations. Guard schedules need overlapping shift hand-off and no empty gate coverage. Market schedules should peak at intended time and reduce crowding at night. NPCs must not stand motionless forever unless in a valid idle state.

## 5. Needs and economy
Needs are abstracted 0–100 indicators (food, rest, safety, social, shelter, health). Use bounded integer arithmetic. Production: farms/herds/workshops generate resources per simulation interval with input/output recipes. Settlement stock cannot grow without bound; caps and sinks required. Trade uses item/resource ledgers, exchange-value bands and route risk (not inter-empire hostility). A player trade event must be transactional: validate stock, debit/credit once, persist transaction ID, and prevent duplicate delivery after crash.

## 6. Military behaviour V1.0
Military units defend only their assigned settlement/precinct and patrol approved routes. Training, formation, watch rotations and alert states allowed. Hostile mobs can trigger local defensive response if supported by edition. No attack on another empire, no marching toward other empire, no siege logic, no diplomatic war declaration, no empire conquest. Keep a V1.0 automated test that asserts these systems remain disabled.

## 7. Simulation scheduler
Use an event-driven scheduler and fixed update cadence appropriate to each tier. Batch entity queries and avoid global scans. Persist next-run time and use deterministic seeded choices. Clamp elapsed catch-up time. For Bedrock, use the supported Script API surface only and avoid expensive per-tick calls; measure with the target stable API and record API version in build manifest.

## 8. Spawn budgets (initial test ceilings)
These are conservative prototype ceilings to validate, not engine guarantees:
- Bedrock mobile loaded project NPC target: 24–40 custom/representative NPCs in active simulation bubble; stretch target 60 only after device profiling.
- Java loaded target: 80–120 custom/representative NPCs with performance test; stretch target 180 only after profiling.
- Passive animals: start at ≤24 mobile / ≤48 Java in loaded bubble; remaining herd counts abstract.
- Spawn/despawn must be deterministic and never duplicate stable UUIDs.

## 9. Save and crash safety
Persist settlement state at bounded intervals and after transactions, not every tick. Use schema version, checksum, last committed simulation interval, entity IDs and migration plan. If world save interrupted, transaction ledger must replay exactly once. See PRD 15.

## 10. Acceptance criteria
- 10-minute observed routine test: 90% of sampled NPCs execute at least 3 distinct schedule states and return home or to a valid destination.
- Zero duplicate persistent NPC UUIDs across unload/reload test.
- Distant settlement population, food and resource state survives close/reopen and advances deterministically.
- Local defence test triggers only within assigned protection radius; no inter-empire aggression in 100-hour simulated V1.0 test.
- No unbounded stock growth; every production recipe has resource input or explicit renewable cap.
- Script profiling has a baseline report for each target platform and version.
