"""Create an idempotent master studio scene scaffold.
Run: blender --background --python BLENDER/tools/build_master_scene.py
It creates collections/cameras/lights/floor only when missing and does not clear the scene.
"""
import bpy
from mathutils import Vector
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
scene = bpy.context.scene
scene.unit_settings.system = 'METRIC'
scene.unit_settings.scale_length = 1.0

COLLECTIONS = [
    "00_REFERENCE", "01_CHARACTER_MODEL", "02_CLOTHING", "03_ACCESSORIES",
    "04_RIG", "05_ANIMATION", "06_ENVIRONMENT", "07_CAMERAS_LIGHTS", "08_RENDER_HELPERS"
]
def ensure_collection(name, parent=None):
    col = bpy.data.collections.get(name)
    if col is None:
        col = bpy.data.collections.new(name)
    target = parent or scene.collection
    if target.children.get(name) is None:
        target.children.link(col)
    return col

for name in COLLECTIONS:
    ensure_collection(name)

studio = ensure_collection("Studio_Setup")
# Put studio collection under camera/light collection for clean organization.
cam_col = bpy.data.collections.get("07_CAMERAS_LIGHTS")
if studio.name not in cam_col.children:
    # linking to a collection that is already linked elsewhere is supported; avoid unlinking prior parents.
    cam_col.children.link(studio)

def link_object(obj, collection):
    for c in list(obj.users_collection):
        c.objects.unlink(obj)
    collection.objects.link(obj)

# Create ground plane only when absent.
if bpy.data.objects.get("STUDIO_GROUND") is None:
    bpy.ops.mesh.primitive_plane_add(size=20, location=(0, 0, -0.02))
    ground = bpy.context.object
    ground.name = "STUDIO_GROUND"
    link_object(ground, studio)
    ground.hide_select = True

# Camera looks toward origin from front-right and uses orthographic lens.
if bpy.data.objects.get("CAM_FRONT_ORTHO") is None:
    bpy.ops.object.camera_add(location=(4.5, -6.5, 3.0))
    cam = bpy.context.object
    cam.name = "CAM_FRONT_ORTHO"
    direction = Vector((0, 0, 0.9)) - cam.location
    cam.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()
    cam.data.type = 'ORTHO'
    cam.data.ortho_scale = 2.8
    link_object(cam, cam_col)
    scene.camera = cam

# Simple area lights, created only once.
for name, loc, power, size in [
    ("LIGHT_KEY", (4, -4, 6), 700, 4.0),
    ("LIGHT_FILL", (-4, -2, 3.5), 350, 3.5),
    ("LIGHT_RIM", (0, 4, 5), 500, 3.0),
]:
    if bpy.data.objects.get(name) is None:
        bpy.ops.object.light_add(type='AREA', location=loc)
        light = bpy.context.object
        light.name = name
        light.data.energy = power
        light.data.shape = 'DISK'
        light.data.size = size
        direction = Vector((0, 0, 0.8)) - light.location
        light.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()
        link_object(light, cam_col)

scene.render.engine = 'BLENDER_EEVEE_NEXT'
scene.render.resolution_x = 1600
scene.render.resolution_y = 1600
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = 'PNG'
scene.render.film_transparent = False
if scene.world is None:
    scene.world = bpy.data.worlds.new("WORLD_PROJECT")
scene.world.color = (0.8, 0.8, 0.8)
print("[Forbidden City] Master scene scaffold ready:", scene.name)
print("Project root:", ROOT)
