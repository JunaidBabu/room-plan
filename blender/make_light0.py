import bpy, math
ZIN=-3.171; CX=0.0; CY=2.905     # on Wall_0 interior face, ~50cm below top (3.405)
for n in ("Light_0_fixture","Light_0"):
    o=bpy.data.objects.get(n)
    if o: bpy.data.objects.remove(o,do_unlink=True)
bpy.ops.mesh.primitive_cylinder_add(radius=0.11, depth=0.12,
    location=(CX, -(ZIN+0.06), CY), rotation=(math.radians(90),0,0))
fx=bpy.context.active_object; fx.name="Light_0_fixture"
m=bpy.data.materials.get("LightPanel") or bpy.data.materials.new("LightPanel")
m.use_nodes=True; b=m.node_tree.nodes.get("Principled BSDF")
b.inputs["Base Color"].default_value=(1,0.96,0.88,1)
for e in ("Emission Color","Emission"):
    if e in b.inputs: b.inputs[e].default_value=(1,0.93,0.8,1); break
if "Emission Strength" in b.inputs: b.inputs["Emission Strength"].default_value=12.0
fx.data.materials.clear(); fx.data.materials.append(m)
lt=bpy.data.lights.new("Light_0","POINT"); lt.energy=120; lt.color=(1.0,0.92,0.8)
lt.use_shadow=True; lt.shadow_soft_size=0.12
lo=bpy.data.objects.new("Light_0",lt); bpy.context.scene.collection.objects.link(lo)
lo.location=(CX, -(ZIN+0.15), CY)
RESULT="light on Wall_0 face z=%.3f, y=%.3f"%(ZIN,CY)
