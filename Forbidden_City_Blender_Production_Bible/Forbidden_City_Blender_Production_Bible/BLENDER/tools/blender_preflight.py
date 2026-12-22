"""Blender preflight for Forbidden City NPC project.
Run: blender --background --python BLENDER/tools/blender_preflight.py
This script is read-only and never modifies source assets.
"""
import bpy, os, sys, json, platform
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REPORT = ROOT / "DOCUMENTATION" / "BLENDER_PREFLIGHT_REPORT.json"
ver = bpy.app.version_string
major, minor, patch = bpy.app.version
result = {
    "blender_version": ver,
    "blender_version_tuple": [major, minor, patch],
    "python_version": sys.version,
    "platform": platform.platform(),
    "project_root": str(ROOT),
    "source_assets_exists": (ROOT / "SOURCE_ASSETS").exists(),
    "prd_index_exists": (ROOT / "PRD_INDEX.md").exists(),
    "outputs_dir_exists": (ROOT / "OUTPUTS").exists(),
    "warning": None,
}
if (major, minor) < (5, 2):
    result["warning"] = "Production target is Blender 5.2 LTS or newer; this version is below the documented baseline."
if not result["source_assets_exists"]:
    result["warning"] = "SOURCE_ASSETS directory is missing. Check that the full ZIP was extracted."
REPORT.parent.mkdir(parents=True, exist_ok=True)
REPORT.write_text(json.dumps(result, indent=2), encoding="utf-8")
print("[Forbidden City] Blender preflight:")
print(json.dumps(result, indent=2))
