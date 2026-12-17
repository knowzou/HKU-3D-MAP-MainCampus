"""Export the University Street Blender scene to a self-contained GLB."""
import bpy
import sys
from pathlib import Path

args = sys.argv[sys.argv.index("--") + 1:]
if len(args) != 1:
    raise SystemExit("Usage: blender -b university-street.blend --python export_street_glb.py -- OUTPUT.glb")
out = Path(args[0]).expanduser().resolve()
out.parent.mkdir(parents=True, exist_ok=True)
result = bpy.ops.export_scene.gltf(
    filepath=str(out),
    export_format="GLB",
    export_apply=True,
    export_image_format="AUTO",
    export_cameras=True,
    export_lights=False,
    export_animations=True,
)
if "FINISHED" not in result or not out.exists():
    raise SystemExit(f"GLB export failed: {result}")
print(f"Exported {out} ({out.stat().st_size:,} bytes)")
