# Construction Sequencing & Material Take-off PRD

## Required build order
Survey → protect parcel → earthwork → drainage/services → foundation → structural frame → floors → walls/columns → stairs/ramps → roof frame → roof skin → doors/windows → interior → ornament → landscape → lighting/signage → verification.

## Dependencies
No structural build begins before site datum, pad levels, ground profile and drainage outfall are approved. No roof begins until column/support grid is verified. No landscape begins before underground service routes and water outlets are fixed.

## Material take-off
Produce CSV columns: structure_id, phase_id, material_id/block_id, quantity, unit, location_group, platform_variant, source_geometry_revision, calculation_method. Count exact blocks from final voxel geometry, not from footprint multiplication. Report foundation, frame, masonry, floor, roof, openings, furniture, lighting, mechanisms and landscape separately.

## Contingency and substitutions
Report exact quantity first. Add 5% contingency separately. Java/Bedrock substitutions must include source block, replacement block and reason. Never combine two platforms' counts without documenting variant mapping.

## Chunk/build batching
Break walls, gates, roofs, roads and large compounds into chunk-safe deterministic jobs. Each batch has ID, bounds, backup and transaction state. Generation must be idempotent and resume after interruption.

## Acceptance
Build pack includes sequence, dependency graph, exact material take-off, chunk batch map, dry-run diff and rollback method. A second run creates no duplicates and changes no protected player blocks.
