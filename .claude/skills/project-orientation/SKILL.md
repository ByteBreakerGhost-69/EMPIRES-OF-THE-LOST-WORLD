---
name: project-orientation
description: Orient Claude Code to project scope, invariants and document authority.
---

# Project Orientation Skill

## Use when
Starting a session, entering an unfamiliar repository, resolving scope or deciding which PRDs govern a task.

## Procedure
1. Read root `CLAUDE.md`, `README-FIRST.md`, `WORLD_LAYOUT_MASTER.json`, `docs/INDEX.md` and the relevant PRDs.
2. Treat user-approved invariants as hard constraints. V1.0 has no Qing–Mongol warfare; first temple gives atlas; second gives unique lore/relic; Java and Bedrock are separate.
3. Distinguish accepted decision, proposed baseline, external fact, assumption and unresolved question.
4. If a requirement is missing, do not invent product intent. Offer a clearly marked implementation proposal and record ADR if it changes architecture/scope.
5. Keep traceability from requirement ID to file, test and release gate.

## Never
Do not mass-generate the whole world in one pass; do not reset repository/save; do not claim a feature or API is tested without evidence.


## v3.0 lowland construction rule
All project sites must follow `WORLD_LAYOUT_MASTER.json`: low-relief lowland only, nominal Y=64, no mountain/alpine terrain. Major structures require dimensioned plans, elevations, sections, site survey, drainage and material take-off.
