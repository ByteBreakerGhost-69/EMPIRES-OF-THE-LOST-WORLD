# Performance & QA Acceptance PRD

## Device profiles
One named Oppo Android device is mandatory for Bedrock baseline; record GPU, RAM, Android and Minecraft versions. Also test Java on a recorded desktop setup. Do not invent the target Oppo model or assume Vibrant Visuals capability.

## Provisional performance gates
Bedrock Android: median ≥30 FPS in the capital and Mongol village, 1% low ≥20 FPS, no crash/thermal shutdown in 20-minute soak; active NPC cap target ≤24 per locality. Java desktop: median ≥60 FPS, 1% low ≥30 FPS at agreed render distance; active NPC cap target ≤40. These are targets awaiting real measurement, not achieved results.

## Stability
No save corruption, entity duplication or persistent script errors. Target no monotonic memory growth >10% over a 30-minute repeatable locality loop after warm-up where measurement permits. Record actual telemetry and limitations.

## Geometry and visual QA
Measure actual built bounding boxes; inspect four elevations, roofs, openings, paths, water outlets and interiors. Capture fixed camera comparisons between revisions. No-shader scene must pass.

## Test evidence
Every test remains NOT_RUN until executed. Attach device/game version, seed/world, duration, build revision, FPS/frame-time log, screenshots/video and pass/fail reason. Static validation is not in-game QA.
