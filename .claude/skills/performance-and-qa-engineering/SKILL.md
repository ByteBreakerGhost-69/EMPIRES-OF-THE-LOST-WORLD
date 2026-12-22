---
name: performance-and-qa-engineering
description: Profile performance, create repeatable tests and validate release acceptance.
---

# Performance and QA Engineering Skill

## Use when
Testing gameplay, NPC load, world generation, mobile/desktop performance or release readiness.

## Procedure
1. Read PRD 18, PRD 23 and acceptance test JSON.
2. Record exact device, OS, game version, runtime, settings and world seed.
3. Test representative scenes and 30-minute/60-minute/2-hour durations as specified.
4. Capture FPS/frame times, memory/crash evidence, loading time, thermal/battery state where available.
5. Mark each test PASS/FAIL/BLOCKED/NOT TESTED with evidence path.
6. Tune entity density, effects and detail before degrading core landmark quality.
7. Require all P0 tests pass before release candidate.

## Never
Do not call a target guaranteed until measured on reference devices; do not hide failed test results.


## v3.0 lowland construction rule
All project sites must follow `WORLD_LAYOUT_MASTER.json`: low-relief lowland only, nominal Y=64, no mountain/alpine terrain. Major structures require dimensioned plans, elevations, sections, site survey, drainage and material take-off.
