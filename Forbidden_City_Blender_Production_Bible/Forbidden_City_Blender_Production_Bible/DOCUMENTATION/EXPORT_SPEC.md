# EXPORT_SPEC — Blender release outputs

## GLB
Use glTF binary for preview/interchange. Export only intended character collections, armature, materials, and selected Actions. Apply/validate transforms and axis mapping. Re-import to a clean Blender file and compare dimensions, appearance, and animation.

## FBX
Optional. Export only when a target engine or downstream workflow requests it. Test forward/up axis, unit scale, armature leaf bones, and action naming. Do not treat FBX as the master.

## Renders
Provide 4 orthographic PNG views, a neutral pose render, one turntable preview, and a compact contact sheet. Use white or transparent backgrounds as appropriate; the review board must be clear against white.

## Release manifest
Every release should include source asset IDs, PRD IDs, Blender version, generator script revision, .blend path, export paths, render paths, and validation status.
