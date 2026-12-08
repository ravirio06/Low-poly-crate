# Milestone 4: A simple model orbit
# Rotates a supplied camera rig ("Orbit") once (0 -> 360 deg) around the model
# at a constant angular speed using LINEAR F-curve interpolation.

import bpy
from math import radians
from pathlib import Path

scene = bpy.context.scene

# Locate the supplied camera rig ("Orbit"), or fall back to the active camera's parent.
rig = bpy.data.objects.get("Orbit")
if rig is None and scene.camera and scene.camera.parent:
    rig = scene.camera.parent

if rig is None:
    raise RuntimeError(
        "No supplied camera rig found. Expected an object named 'Orbit' or a parented scene camera."
    )

# Clear any existing rotation animation on the camera rig so speed stays strictly constant.
if rig.animation_data and rig.animation_data.action:
    for fcurve in list(rig.animation_data.action.fcurves):
        if fcurve.data_path == "rotation_euler":
            rig.animation_data.action.fcurves.remove(fcurve)

# Configure 24 fps, 120-frame (5.0s) seamless single 360-degree orbit.
# Keyframes at 1 (0 deg) and 121 (360 deg) give 3.0 deg/frame with no pause at loop wrap.
scene.render.fps = 24
scene.frame_start = 1
scene.frame_end = 120

rig.rotation_mode = 'XYZ'
rig.rotation_euler.z = 0.0
rig.keyframe_insert(data_path="rotation_euler", index=2, frame=1)

rig.rotation_euler.z = radians(360.0)
rig.keyframe_insert(data_path="rotation_euler", index=2, frame=121)

# Enforce LINEAR interpolation (constant angular velocity, no ease-in/ease-out).
if rig.animation_data and rig.animation_data.action:
    for fcurve in rig.animation_data.action.fcurves:
        if fcurve.data_path == "rotation_euler":
            for kp in fcurve.keyframe_points:
                kp.interpolation = 'LINEAR'

# Configure output clip (FFMPEG MP4 if supported, otherwise PNG sequence).
out_dir = Path(bpy.data.filepath).parent if bpy.data.filepath else Path.home()
scene.render.resolution_x = 1000
scene.render.resolution_y = 800
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = 'FFMPEG'
scene.render.ffmpeg.format = 'MPEG4'
scene.render.ffmpeg.codec = 'H264'
scene.render.ffmpeg.constant_rate_factor = 'MEDIUM'
scene.render.filepath = str(out_dir / "milestone4_orbit_clip.mp4")

scene.frame_set(1)
bpy.ops.render.render(animation=True)
print("Milestone 4 complete orbit clip rendered to:", scene.render.filepath)
