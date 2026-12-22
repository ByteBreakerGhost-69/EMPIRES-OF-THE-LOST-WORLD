# Blueprint 06 — Imperial Treasure Vault

**ID:** `qing:vault/imperial_treasure_vault` · **Centre:** (24,000,−900) · **Envelope:** 301 X × 241 Z × 120 Y · **Footprint:** 72,541 blocks² · **Levels:** 4 underground.

## 1. Fixed site and safety datum
The vault lies beneath the northern service/courtyard quarter of the Qing compound. External plan bounds are X=23,850..24,150 and Z=−1,020..−780 (max-exclusive bounds: X=23,850..24,151; Z=−1,020..−779). Plaza datum is Y=64. The vertical envelope is Y=−56 inclusive to Y=64 exclusive, exactly 120 block layers. For a target world whose minimum build Y is −64, the lowest finished floor at Y=−56 leaves an 8-block margin. This is a named exception to the project default 16-block excavation margin, not an automatically approved construction instruction. Before excavation, verify the exact minimum Y in both target versions, approve an ADR, and pass a supported dry-excavation plus rollback prototype. **Never assume this minimum applies to every target version:** if the actual minimum is different or the safety margin cannot be preserved, stop and redesign the full vault data set.

## 2. Horizontal planning
Use a centred 8-block structural grid with 4-block secondary subdivisions. Reserve a 9-block-wide service perimeter within the 301×241 envelope. Organise the main axis as a secure sequence from the concealed surface entrance toward the central vault. Main corridors are 5 blocks clear; escape passages are 3 blocks clear minimum; door vestibules are 7×9 or larger. Keep container rooms separate from water channels, sump rooms and redstone/script maintenance spaces. The exact room polygons and openings must be drawn in the floor-plan sheets before voxel generation.

## 3. Four-level vertical schedule
All offsets below are measured from plaza datum Y=64. Actual world Y is shown explicitly.

| Level | Relative interval | Actual world Y interval | Clear programme |
|---|---:|---:|---|
| V0 — Hidden Entry | −1 to −15 | Y=63 down to Y=49 | Concealed access shaft, 41×33 authentication vestibule, guard post, secure staging |
| V1 — Guardian & Trap | −16 to −35 | Y=48 down to Y=29 | 25×33 guardian hall, 5×41 trap corridor, bypass route, control alcove |
| V2 — Archive & Sorting | −36 to −65 | Y=28 down to Y=−1 | 25×25 archive, 17×25 sorting room, jade/artifact chamber, bullion chamber, 5-wide aisles |
| V3 — Deep Treasury | −66 to −120 | Y=−2 down to Y=−56 | 41×41 central vault, 17×17 secure stores, container rows, guardian control and independent escape route |

Every level must have a continuous stair/ladder lift route plus a secondary escape path. Floor-to-ceiling clear height must be at least 7 blocks in public/guard corridors and 9 blocks in major chambers; structural slabs, beams and services are additional thickness and must be shown in the section drawings.

## 4. Foundation, ground and drainage
Perform a 16×16 or finer geotechnical/terrain survey grid across the vault parcel and a 32-block perimeter. Record ground elevation, likely water-table proxy, substrate, nearby canals and outfall invert. Use a sealed outer retaining shell, waterproof lining, capillary break, perimeter drain, accessible sump and gravity outfall where levels permit. If gravity outfall is impossible, document a mechanically controlled pump equivalent and its failure-safe state. No water puzzle can share the vault's drainage circuit. Excavation is staged in 16×16 or smaller batches with temporary shoring and a recorded rollback snapshot.

## 5. Treasure storage and entities
Use labelled containers/loot tables for jade, artifacts, gold reserves, emeralds, diamonds, rare materials and historical documents. Never spawn thousands of dropped item entities. Loot writes must be exactly-once and idempotent across chunk reload, death, disconnect and rollback. Exact item quantities are a gameplay-balancing input, not a historic claim.

## 6. Trap, guardian and recovery design
Traps must be telegraphed with visible block/light/audio cues. Each mandatory route has a safe bypass or reset; no death trap can permanently lock the only exit. Guardian AI is active only in the loaded locality, has a bounded encounter area and cannot hold quest progression in an unrecoverable state. Do not use a server-wide ticking system for an unloaded vault.

## 7. Construction sequence
Survey and water check → secure access shaft → perimeter retaining shell → sump/outfall → V3 lowest excavation in short supported lifts → V2 → V1 → V0 → waterproof inspection → floors/columns/walls → stair and escape route → containers and guardian → traps/puzzle → surface concealment → dry-run generation → measured as-built survey.

## 8. Acceptance
- Plan envelope exactly 301×241; area exactly 72,541 blocks².
- Vertical envelope exactly 120 layers, Y=−56..64 (min-inclusive/max-exclusive).
- Actual target world minimum height verified; final floor remains at least 8 blocks above it or construction is blocked pending ADR.
- Drainage is inspectable and basement remains dry during soak tests.
- All four levels connected; two recovery routes where physically feasible.
- Loot is exactly-once; no dropped-item entity flood; no unrecoverable trap.
- Backup, staged batches, rollback and save/reload evidence exist before release.
