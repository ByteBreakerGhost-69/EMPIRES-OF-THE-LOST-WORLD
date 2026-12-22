# 15 — Persistence, Backup, Rollback and Resume PRD

## 1. Objective
Protect world saves and permit interrupted world generation, settlement simulation, puzzles and migrations to resume safely. This PRD is mandatory because the project modifies large player worlds and stores long-running state.

## 2. Save domains
World template/config; generated structure registry; player-protected-region index (where supported); settlement state; population ledger; resource/economy ledger; NPC persistent IDs; quest/temple state; museum progress; asset/build version; migration state; transaction journal. Each domain has a schema version and owner.

## 3. Checkpoint model
- Pre-generation backup before first major region write.
- Checkpoint before every large structure/district batch.
- Checkpoint after a completed atomic placement batch.
- Periodic settlement checkpoint based on elapsed simulation intervals (not every tick).
- Mandatory checkpoint before schema migration and release upgrade.
A checkpoint record includes world identifier, platform/version, generator version, world seed fingerprint, region key, content hash, state version, timestamp/game-time and completion status.

## 4. Atomic generation
A district/structure is staged, validated and then committed. Statuses: `PLANNED`, `STAGING`, `VALIDATING`, `COMMITTED`, `FAILED_RETRYABLE`, `ROLLED_BACK`. Never mark committed before block/metadata verification. If crash occurs during staging, resume from the last safe batch or restore region backup. All destructive operations must be explicitly approved and logged.

## 5. Player build protection
At initial generation, create a baseline modification index or structure ownership mask where feasible. Any later regeneration must skip player-modified blocks. If precise diff is infeasible on a platform, do not perform destructive regeneration at all; use additive migration only. Provide opt-in reset in a duplicated world, never in the player's sole save.

## 6. Transactional rewards and trade
Quest reward, atlas unlock and trade use unique idempotency key. Steps: validate preconditions → write pending transaction → apply state → write committed record. On reopen, pending transactions are reconciled once. A reward cannot duplicate because player disconnected between grant and save.

## 7. Backup/restore procedure
Document manual backup steps separately for Java and Bedrock device. Release builds must never automatically overwrite user backup. Verify restore on a clean duplicate world. Keep at least 2 known-good backups before migrations. On Android, account for world storage path variation and permissions; do not assume the app can access arbitrary files.

## 8. Acceptance criteria
- Kill/reopen during every placement phase 10 times; result is either clean rollback or successful resume, never half-committed corruption.
- Restore a known-good backup successfully on each target platform.
- 100% of quest rewards and trades are exactly-once in repeated disconnect/rejoin test.
- Unknown schema version causes safe stop and clear message, not silent wipe.
- Player-placed blocks in protected test areas remain unchanged after update.
