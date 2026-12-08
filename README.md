# Low-Poly Wooden Crate — 3D Modeling (Blender Python)

![Low-Poly Wooden Crate Preview](preview/low_poly_crate_render.png)

A procedural **Low-Poly Wooden Crate** 3D prop engineered with **Blender 4.5 LTS Python (`bpy`)**, featuring bevelled oak planks, corner uprights, top rim rails, 8-sided low-poly iron nail heads, soft studio lighting, orthographic three-quarter framing, and a constant-speed 360° camera rig orbit animation.

---

## Repository Structure

```text
├── create_crate_project.py          # Main Blender script: builds crate, materials, lighting, camera & render
├── milestone4_orbit.py              # Rotates the supplied Orbit camera rig 360° at constant speed (LINEAR)
├── preview/
│   └── low_poly_crate_render.png    # Three-quarter orthographic render preview
├── docs/
│   └── index.html                   # Interactive Three.js 3D preview (GitHub Pages ready)
├── .gitignore
├── LICENSE
└── README.md
```

---

## Key Features & Architecture

- **Proportions & Geometry:** `2.8` units wide × `1.8` units deep × `~1.7` units tall, constructed from separate base slats, horizontal side/end planks, 4 corner uprights, top rim rails, and 12 octagonal low-poly iron nail heads (`BEVEL` + `WEIGHTED_NORMAL` modifiers).
- **Physically Based Materials (`Principled BSDF`):**
  - `PracticeMaterial - Honey Oak`
  - `Oak - Lighter Boards`
  - `Oak - End Grain`
  - `Dark Iron - Corner Nails`
  - `Warm Studio Ground`
- **Lighting & Camera:** Soft studio key + fill `AREA` lights, `AgX - Medium High Contrast` color management, and an orthographic three-quarter `PracticeCamera` parented to an `Orbit` empty rig.
- **Constant-Speed 360° Orbit (Milestone 4):** Linear F-curve keyframe interpolation (`0° → 360°` over frames `1–121` at `24 fps`, rendered `1–120` for seamless looping at `3.0°/frame`).

---

## How to Run in Blender

1. Open **Blender 4.5 LTS** (or compatible version) and switch to the **Scripting** workspace.
2. *(Recommended)* Save an empty `.blend` file first (**File → Save As**) in your target output folder.
3. Open `create_crate_project.py` and click **Run Script**.
   - Generates `low_poly_crate.blend` and renders `low_poly_crate_render.png`.
4. To render the constant-speed 360° orbit animation clip, run `milestone4_orbit.py` in the Scripting workspace.

---

## Author

**Ravinithishkumar S**  
GitHub: [@ravirio06](https://github.com/ravirio06)
