"""
make_rack.py — generate a simple shelf/platform asset: assets/rack.glb

Dimensions are given in glTF axes (x = depth/projection into room, y = thickness,
z = length along wall). Blender is Z-up, so we build with x,y,z swapped and let the
glTF exporter convert: Blender (x, y, z) -> glTF (x, z, -y).

Run:
  /Applications/Blender.app/Contents/MacOS/Blender --background --python blender/make_rack.py
"""
import bpy, os, math

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT  = os.path.join(HERE, "assets", "rack.glb")

# desired glTF dimensions (metres)
DEPTH = 0.45    # x  — projection into room
THICK = 0.07    # y  — platform thickness
LEN   = 3.565   # z  — length along Wall_4 (full wall span)

def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)

    # unit cube (side 1, centered at origin) -> scale to Blender dims (x=DEPTH, y=LEN, z=THICK)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0, 0))
    rack = bpy.context.active_object
    rack.name = "rack_platform"
    rack.scale = (DEPTH, LEN, THICK)
    bpy.ops.object.transform_apply(scale=True)

    # simple wood-ish material (retexture later via scene.json if wanted)
    mat = bpy.data.materials.new("RackWood")
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (0.35, 0.24, 0.15, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.75
    rack.data.materials.append(mat)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    bpy.ops.export_scene.gltf(filepath=OUT, export_format="GLB", export_yup=True)
    print("WROTE:", OUT)

main()
