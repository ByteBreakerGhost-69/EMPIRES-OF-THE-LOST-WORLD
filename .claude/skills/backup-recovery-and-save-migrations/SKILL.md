---
name: backup-recovery-and-save-migrations
description: Protect world saves, implement safe migrations, backup and resumable generation.
---

# Backup, Recovery and Save Migration Skill

## Use when
Changing world save formats, generating major districts, migrating data or handling crash recovery.

## Procedure
1. Read PRD 15 and PRD 25.
2. Verify backup exists and restore procedure is documented before destructive migration.
3. Use schema version and reversible migration plan; never silently delete unknown data.
4. Stage generation and commit atomically; keep journal/checkpoint and idempotency key.
5. Never modify player-protected regions in place without explicit approval.
6. Test kill/reopen at each phase and verify clean resume or rollback.

## Never
Do not `rm`, reset or overwrite world saves as a shortcut; do not promise restore until tested.


## v3.0 lowland construction rule
All project sites must follow `WORLD_LAYOUT_MASTER.json`: low-relief lowland only, nominal Y=64, no mountain/alpine terrain. Major structures require dimensioned plans, elevations, sections, site survey, drainage and material take-off.
