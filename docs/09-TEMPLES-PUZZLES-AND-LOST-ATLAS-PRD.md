# Lowland Temples, Puzzles & Lost Atlas PRD

## Temple sites
Great Temple of Sahara: (7,500,2,500), 401×401×141, ground Y=64, top Y=127, bottom Y=-14, lowland desert basin. Temple of the Eternal Plain: (-8,000,-3,000), 401×401×91, ground Y=64, top Y=118, bottom Y=27, lowland river plain. Both temples are independent lowland landmarks; no mountains or cliffs are permitted.

## Discovery and rewards
No complete atlas at spawn. Clues are discovered in ruins, old trade ledgers, NPC rumours and wayfinding marks. Player can complete either temple first. First temple grants the Lost Atlas exactly once. Second grants a distinct relic and extended lore.

## Puzzle state machine
undiscovered → clue_found → entrance_reached → sequence_started → checkpoint_1 → checkpoint_2 → final_lock_solved → reward_claimed. Each transition is idempotent and persisted. Failure resets the local puzzle, not the whole temple.

## Sahara sequence
Forecourt alignment; pillar/symbol sequence; controlled water-channel puzzle; trap corridor with visible warning; archive chamber; final atlas vault. No trap can cause permanent softlock.

## Eternal Plain sequence
Lowland sluice/floodgate puzzle; four courtyard seals; underground resonance/pressure-plate sequence; river archive; final relic chamber. Water state must be deterministic and not depend on uncontrolled flow in unloaded chunks.

## Construction constraints
All routes ≥5 clear where practical; main entrance ≥9×11; major chambers ≥17×17; final atlas/relic chamber ≥25×25. External bounds and Y elevations must match blueprint. Provide drainage, waterproofing, reset and recoverable egress.

## Acceptance
Both temples can be solved in either order. 50 failure/reset loops per temple produce no softlock. Rewards are exactly-once and survive save/reload.
