# Test Plan & Traceability PRD

## Test layers
1. Static JSON/schema validation.
2. Footprint and max-exclusive bounding-box arithmetic.
3. Site parcel/landmark overlap and parent-envelope checks.
4. Lowland terrain relief, grade and water-height checks.
5. Generator unit tests and deterministic output checks.
6. Java compile/load and Bedrock `.mcworld` import tests.
7. Structural path/clearance and NPC navigation tests.
8. Puzzle state, reset, reward and persistence tests.
9. Save/backup/rollback/resume tests.
10. Performance soak and visual regression.

## Traceability
Each requirement/test includes ID, source PRD, target platform, test environment, build revision, seed/world, device/version, evidence path, reviewer and status. Test statuses begin NOT_RUN.

## Mandatory negative tests
Duplicate structure ID; invalid area; odd/even bounds; overlap; out-of-region placement; terrain relief violation; unsupported block; invalid Y; duplicate generation batch; interrupted batch; missing dependency; absent API; water chunk-edge update; player-protected block conflict.

## Acceptance
A test can change to PASS only when the test was actually run and evidence is attached. Static validation is reported separately from in-game integration and performance testing.
