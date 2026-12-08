# Milestone 2 - Low-poly crate prop
# Run in Blender 4.5 LTS or compatible:
# Scripting workspace -> Open -> Run Script.
# The script creates a new scene, saves a .blend file, and renders a PNG
# beside this script (or beside the saved .blend when saved in Blender).

import bpy
from mathutils import Vector
from math import radians
from pathlib import Path

# Start a clean scene so the supplied starter scene is not mixed with old objects.
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)
for datablocks in (bpy.data.meshes, bpy.data.curves, bpy.data.materials, bpy.data.cameras, bpy.data.lights):
    # Remove unused datablocks only.
    for block in list(datablocks):
        if block.users == 0:
            datablocks.remove(block)

scene = bpy.context.scene
scene.name = "EdBytes Synthetic Practice - Low Poly Crate"
scene.render.engine = 'BLENDER_EEVEE_NEXT'
scene.render.resolution_x = 1000
scene.render.resolution_y = 800
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = 'PNG'
scene.render.fps = 24
scene.frame_start = 1
scene.frame_end = 120
scene.render.film_transparent = False

# Colour management for a clear, warm product-style render.
scene.view_settings.view_transform = 'AgX'
scene.view_settings.look = 'AgX - Medium High Contrast'

def make_material(name, color, roughness=0.72):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1)
    bsdf.inputs["Roughness"].default_value = roughness
    return mat

wood = make_material("PracticeMaterial - Honey Oak", (0.42, 0.20, 0.075))
wood_light = make_material("Oak - Lighter Boards", (0.58, 0.31, 0.12))
wood_dark = make_material("Oak - End Grain", (0.29, 0.12, 0.045))
metal = make_material("Dark Iron - Corner Nails", (0.075, 0.085, 0.095), 0.38)
ground_mat = make_material("Warm Studio Ground", (0.16, 0.19, 0.22))

def add_beveled_box(name, location, scale, material, bevel=0.035):
    bpy.ops.mesh.primitive_cube_add(size=1, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if material:
        obj.data.materials.append(material)
    if bevel > 0:
        mod = obj.modifiers.new("Small softened edges", 'BEVEL')
        mod.width = bevel
        mod.segments = 1
        mod.profile = 0.5
        mod2 = obj.modifiers.new("Weighted corner normals", 'WEIGHTED_NORMAL')
    return obj

# Ground and the crate dimensions: wider than it is deep, with a lower profile.
add_beveled_box("Ground", (0, 0, -0.13), (12, 12, 0.20), ground_mat, 0.02)

# Crate dimensions: width 2.8, depth 1.8, height 1.65.
# The proportions intentionally differ from the starter cube.
W, D = 2.8, 1.8
bottom, top = 0.10, 1.72
board_h = 0.34
rail_w = 0.16

# Base: three floor slats, with narrow gaps visible from above.
for i, y in enumerate([-0.56, 0.0, 0.56]):
    add_beveled_box(f"Base slat {i+1}", (0, y, 0.02), (W-0.12, 0.50, 0.16),
                    wood_dark if i == 1 else wood, 0.025)

# Front and back long walls: three horizontal planks each.
for side, y in [("Front", -D/2), ("Back", D/2)]:
    for row in range(3):
        z = bottom + 0.22 + row * 0.43
        mat = wood_light if (row + (side == "Back")) % 2 else wood
        add_beveled_box(f"{side} wall plank {row+1}", (0, y, z),
                        (W, 0.12, board_h), mat, 0.025)

# Short end walls: three horizontal planks each.
for side, x in [("Left", -W/2), ("Right", W/2)]:
    for row in range(3):
        z = bottom + 0.22 + row * 0.43
        mat = wood if row % 2 else wood_light
        add_beveled_box(f"{side} end plank {row+1}", (x, 0, z),
                        (0.12, D-0.12, board_h), mat, 0.025)

# Four corner posts reinforce the crate and make its construction readable.
for x in [-W/2 + 0.09, W/2 - 0.09]:
    for y in [-D/2 + 0.09, D/2 - 0.09]:
        add_beveled_box("Corner upright", (x, y, 0.92),
                        (0.18, 0.18, 1.60), wood_dark, 0.025)

# Top rim rails.
for y in [-D/2 + 0.05, D/2 - 0.05]:
    add_beveled_box("Top rim - long", (0, y, 1.73), (W, 0.16, 0.16), wood_light, 0.025)
for x in [-W/2 + 0.05, W/2 - 0.05]:
    add_beveled_box("Top rim - end", (x, 0, 1.73), (0.16, D-0.12, 0.16), wood, 0.025)

# Small dark nail heads on the front face (simple low-poly cylinders).
for x in [-1.20, -0.55, 0.55, 1.20]:
    for z in [0.52, 0.95, 1.38]:
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.035, depth=0.018,
                                           location=(x, -D/2-0.068, z),
                                           rotation=(radians(90), 0, 0))
        nail = bpy.context.object
        nail.name = "Low-poly iron nail"
        nail.data.materials.append(metal)

# Starter-scene style camera orbit controller and camera.
bpy.ops.object.empty_add(type='PLAIN_AXES', location=(0, 0, 0.9))
rig = bpy.context.object
rig.name = "Orbit"
bpy.ops.object.camera_add(location=(4.6, -6.6, 4.0))
cam = bpy.context.object
cam.name = "PracticeCamera"
scene.camera = cam
target = Vector((0, 0, 0.85))
cam.rotation_euler = (target - cam.location).to_track_quat('-Z', 'Y').to_euler()
cam.data.type = 'ORTHO'
cam.data.ortho_scale = 5.6
cam.data.lens = 50
bpy.context.view_layer.update()
camera_world = cam.matrix_world.copy()
cam.parent = rig
cam.matrix_world = camera_world

# One large soft key light, plus a gentle fill.
bpy.ops.object.light_add(type='AREA', location=(1.5, -4.0, 6.0))
key = bpy.context.object
key.name = "KeyLight"
key.data.energy = 850
key.data.shape = 'DISK'
key.data.size = 4.5

bpy.ops.object.light_add(type='AREA', location=(-4.0, 1.5, 3.8))
fill = bpy.context.object
fill.name = "FillLight"
fill.data.energy = 380
fill.data.size = 5.0

world = bpy.data.worlds.new("Soft blue-grey studio world") if not bpy.data.worlds else bpy.data.worlds[0]
scene.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.22, 0.26, 0.32, 1)
world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.55

# Optional simple orbit animation, matching the starter guide's Orbit controller.
rig.rotation_euler.z = 0
rig.keyframe_insert(data_path="rotation_euler", index=2, frame=1)
rig.rotation_euler.z = radians(360)
rig.keyframe_insert(data_path="rotation_euler", index=2, frame=121)
if rig.animation_data and rig.animation_data.action:
    for fcurve in rig.animation_data.action.fcurves:
        for keyframe in fcurve.keyframe_points:
            keyframe.interpolation = 'LINEAR'

scene.frame_set(1)
scene.camera.data.lens = 50
scene.render.image_settings.color_mode = 'RGBA'
scene.render.filepath = str(Path(bpy.data.filepath).with_name("low_poly_crate_render.png")) if bpy.data.filepath else "//low_poly_crate_render.png"

# Set camera as active and select the main crate base object for a tidy opening scene.
bpy.ops.object.select_all(action='DESELECT')
main = bpy.data.objects.get("Front wall plank 1")
if main:
    main.select_set(True)
    bpy.context.view_layer.objects.active = main

# Save the native project, then render the evidence image.
blend_path = str(Path(bpy.data.filepath).with_name("low_poly_crate.blend")) if bpy.data.filepath else str(Path.home() / "low_poly_crate.blend")
bpy.ops.wm.save_as_mainfile(filepath=blend_path)
bpy.ops.render.render(write_still=True)
print("Milestone 2 crate complete.")
print("Saved Blender project:", blend_path)
print("Rendered image:", scene.render.filepath)
