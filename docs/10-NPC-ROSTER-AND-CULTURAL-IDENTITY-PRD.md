# 10 — NPC Roster and Cultural Identity PRD

## 1. Intent
Define the appearance, role, equipment silhouette, vocabulary, schedules and behaviour of all NPC families without reducing cultures to caricature. All depictions are game interpretations requiring research and review.

## 2. Qing roster
Civilian: resident, farmer, cook, merchant, craftsperson, physician/healer, scholar, courier, museum curator, stable worker and administrator. Military: gate guard, patrol guard, archer, elite palace guard, cavalry rider, commander, captain, bodyguard and underground vault guardian. Distinguish rank by clothing trim, headwear silhouette, badge colour, weapon carried (where permitted), posture and assigned duty—not only colour swaps.

## 3. Mongol roster
Civilian: herder, farmer (where ecologically appropriate), cook, trader, blacksmith, horse handler, craftsperson, healer, messenger, elder/storyteller and leader. Military: mounted scout, archer, crossbow-equivalent unit only if mechanics and cultural representation are reviewed, horse guard, captain, warlord/commander and camp sentry. V1.0 troops patrol/defend/training only; no inter-empire war.

## 4. Shared entity specification
Each archetype needs: stable identifier, visual reference sheet, body dimensions/hitbox tested, animation list, sound set and license provenance, equipment/held item schedule, movement speed, health/damage profile, faction, allowed biome, home/work rules, day schedule, dialogue keys, interactions, spawn cap, LOD policy, death/drop policy and platform implementation notes. Java and Bedrock may use different entity definitions but share canonical role data.

## 5. AI and navigation requirements
NPC must know home, workplace and safe route. Use local waypoints and short goals instead of repathing globally every tick. If pathfinding fails, retry with capped exponential delay, select fallback waypoint or idle with an error counter; do not loop forever. NPCs cannot occupy doorways permanently. Guards follow route loops with dwell points and alert states. Civilian schedules must not send them into restricted areas or hazards.

## 6. Appearance, language and dignity
Clothing, armour, hairstyles, banners and household interiors need source notes. Do not use modern stereotypes or exoticising voice lines. Names should follow a documented naming policy and must not create false historical person identities. Avoid assigning negative traits to a culture. Use Indonesian-first neutral language, with locale keys.

## 7. Acceptance criteria
- Every NPC archetype has a visual sheet, behaviour spec and role ID.
- At least 90% of routine navigation paths pass 20 consecutive trips without being stuck.
- NPCs persist roles across save/reload.
- No faction's civilian archetype is systematically weaker, more foolish or less humanised in narrative treatment.
- Every third-party sound/texture/model is recorded in provenance register.
