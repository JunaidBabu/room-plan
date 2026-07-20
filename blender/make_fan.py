import bpy, math

# room center + ceiling underside from live geometry
fx=[]; fz=[]; cy=[]
for o in bpy.data.objects:
    if o.type != 'MESH': continue
    if o.name == "Floor_Living_Room":
        for v in o.data.vertices:
            w=o.matrix_world@v.co; fx.append(w.x); fz.append(-w.y)
    if o.name.startswith("Ceiling"):
        for v in o.data.vertices:
            cy.append((o.matrix_world@v.co).z)
CX=(min(fx)+max(fx))/2
CZ=(min(fz)+max(fz))/2
YC=min(cy)                 # ceiling underside (lowest ceiling vertex)
BY=-CZ                     # blender Y

for o in list(bpy.data.objects):
    if o.name in ("Fan_rod","Fan_hub","Fan_blades") or o.name.startswith("Cube"):
        bpy.data.objects.remove(o,do_unlink=True)

def mat(ob,name,color,rough):
    m=bpy.data.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value=color; b.inputs["Roughness"].default_value=rough
    ob.data.materials.append(m)

# downrod
bpy.ops.mesh.primitive_cylinder_add(radius=0.02, depth=0.28, location=(CX,BY,YC-0.14))
rod=bpy.context.active_object; rod.name="Fan_rod"; mat(rod,"FanMetal",(0.12,0.12,0.13,1),0.4)
# motor hub
bpy.ops.mesh.primitive_cylinder_add(radius=0.13, depth=0.10, location=(CX,BY,YC-0.31))
hub=bpy.context.active_object; hub.name="Fan_hub"; mat(hub,"FanHub",(0.15,0.15,0.16,1),0.35)
# 4 blades radiating out, joined into one object
blades=[]
R=0.45
for i in range(4):
    a=math.radians(90*i)
    bpy.ops.mesh.primitive_cube_add(size=1.0,
        location=(CX+R*math.cos(a), BY+R*math.sin(a), YC-0.30),
        rotation=(0,0,a))
    bl=bpy.context.active_object; bl.scale=(0.64,0.15,0.015); blades.append(bl)
with bpy.context.temp_override(active_object=blades[0], selected_editable_objects=blades, selected_objects=blades):
    bpy.ops.object.join()
fanbl=blades[0]
fanbl.name="Fan_blades"; mat(fanbl,"FanBlade",(0.36,0.24,0.14,1),0.5)

RESULT="ceiling fan at center x=%.2f z=%.2f, ceiling y=%.2f"%(CX,CZ,YC)
