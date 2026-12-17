# GLB models

All files in `glb/` are self-contained glTF Binary models with textures embedded where supported by the source scene.

- `campus-overview.glb`: lightweight campus context model.
- `hku-main-campus.glb`: high-detail main campus model.
- `university-street.glb`: exported from `blender/scenes/university-street.blend`; see the Blender scene for camera and escalator animation details. GLB support for scene animation can vary by application. Blender reported some materials with multiple image nodes during export; those may be simplified in GLB viewers, so use the Blender scene for the most faithful appearance.

GLB is convenient for web viewers and exchange. Blender-specific controls, modifiers, and parts of the scene setup are best preserved in the corresponding `.blend` file. Coordinate conventions are documented in `metadata/coordinate-system.md`.
