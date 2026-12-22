"""Basic .blend asset validator.
Usage: blender --background character.blend --python BLENDER/tools/validate_open_blend.py
Checks scene organization and reports, without changing the file.
"""
import bpy, json
from pathlib import Path

required_collections = ["01_CHARACTER_MODEL", "04_RIG"]
required_bones = {"root", "pelvis", "spine", "head"}
collections = {c.name for c in bpy.data.collections}
armatures = [o for o in bpy.data.objects if o.type == 'ARMATURE']
meshes = [o for o in bpy.data.objects if o.type == 'MESH']
issues=[]
for c in required_collections:
    if c not in collections:
        issues.append(f"Missing collection: {c}")
if not meshes:
    issues.append("No mesh objects found")
if not armatures:
    issues.append("No armature found")
else:
    names={b.name for a in armatures for b in a.data.bones}
    missing=sorted(required_bones-names)
    if missing:
        issues.append("Missing required rig bones: "+", ".join(missing))
for obj in bpy.data.objects:
    if obj.name.startswith("Cube") or obj.name.startswith("Armature."):
        issues.append(f"Default/unresolved object name: {obj.name}")
report={"blend_file": bpy.data.filepath, "mesh_count": len(meshes), "armature_count": len(armatures), "collection_count": len(collections), "issues": issues, "pass": not issues}
print(json.dumps(report, indent=2))
