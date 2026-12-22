# Construction Control, As-Built & QA Records PRD

## Design vs as-built
Keep canonical design geometry separate from the actual placed block state. After generation, scan the structure and record actual bounding box, occupied footprint, floor levels, material counts, missing parts and deviations.

## Inspection points
Site/pad and drainage; foundations; structural grid; wall/opening placement; stair/egress; roof support and silhouette; palette; lighting; player/NPC pathing; persistence and save/reload.

## Deviation control
Every deviation includes ID, reason, affected drawing/registry field, impact, approval, screenshot/coordinates and whether canonical design changes. Platform variants may substitute materials but must not silently change critical dimensions or silhouette.

## As-built deliverable
Build manifest, actual bounds, voxel palette counts, coordinate map, screenshot viewpoints, tests, deviations, known limitations, platform versions and revision hash.

## Completion status
Status values: DESIGN, PROTOTYPE, BLOCKED, NOT_TESTED, READY. READY requires geometry, functional use, egress, lowland site compliance, material take-off, backup/persistence and platform tests to pass.
