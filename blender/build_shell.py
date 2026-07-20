"""
build_shell.py — headless Blender build step for the room walkthrough.

Source of truth: this script (re-runnable, git-diffable). It never mutates the
original scan; it reads 2026_07_20.glb and writes room-shell.glb.

Run:
  /Applications/Blender.app/Contents/MacOS/Blender --background --python blender/build_shell.py

Add future mesh edits (patch holes, delete stray geometry, etc.) as new steps
in EDITS below, then re-run.
"""
import bpy, os

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC  = os.path.join(HERE, "2026_07_20.glb")
OUT  = os.path.join(HERE, "room-shell.glb")

# Objects to permanently remove from the shell (baked, not just hidden at runtime).
REMOVE = ["sofa_single_0", "storage_cabinet_tall2_0"]

def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=SRC)

    removed = []
    for name in REMOVE:
        obj = bpy.data.objects.get(name)
        if obj:
            bpy.data.objects.remove(obj, do_unlink=True)
            removed.append(name)
    print("REMOVED:", removed)

    bpy.ops.export_scene.gltf(
        filepath=OUT,
        export_format="GLB",
        export_yup=True,
    )
    print("WROTE:", OUT)

main()
