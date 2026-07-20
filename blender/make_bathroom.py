import bpy, math
# BATHROOM re-layout. Blender: x=gltf x, y=-gltf z, z=up. floor Z0=-0.05
Z0=-0.05
def matit(ob,name,color,rough=0.5,metal=0.0,trans=0.0):
    m=bpy.data.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value=color; b.inputs["Roughness"].default_value=rough
    if "Metallic" in b.inputs: b.inputs["Metallic"].default_value=metal
    if trans:
        for nm in ("Transmission Weight","Transmission"):
            if nm in b.inputs: b.inputs[nm].default_value=trans; break
    ob.data.materials.append(m); return ob
def cube(name,x0,x1,y0,y1,z0,z1,color,rough=0.5,metal=0.0,trans=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1.0,location=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2))
    o=bpy.context.active_object; o.name=name; o.scale=(abs(x1-x0),abs(y1-y0),abs(z1-z0))
    return matit(o,name+"_m",color,rough,metal,trans)
def cyl(name,cx,cy,cz,r,d,rot,color,rough=0.5,metal=0.0):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d,location=(cx,cy,cz),rotation=rot)
    o=bpy.context.active_object; o.name=name
    return matit(o,name+"_m",color,rough,metal)

for o in list(bpy.data.objects):
    if o.name.startswith("Bath_") or o.name.startswith("Cylinder") or o.name.startswith("Cube"):
        bpy.data.objects.remove(o,do_unlink=True)

WHITE=(0.95,0.95,0.94,1); CHROME=(0.8,0.8,0.82,1); GLASS=(0.82,0.9,0.94,1)
STONE=(0.86,0.85,0.82,1); WOOD=(0.45,0.32,0.20,1); MIRROR=(0.92,0.93,0.95,1)

# ---- SHOWER (full-width back half; front glass wall-to-wall with a walk-in gap) ----
cube("Bath_shower_tray", -0.05,1.62, -3.26,-2.05, Z0,Z0+0.05, (0.8,0.8,0.78,1),0.3)
cube("Bath_shower_glassF1", -0.05,0.45, -2.07,-2.05, Z0,Z0+2.0, GLASS,0.02,0.0,1.0)  # left of entry
cube("Bath_shower_glassF2", 1.00,1.62, -2.07,-2.05, Z0,Z0+2.0, GLASS,0.02,0.0,1.0)   # right of entry (gap x0.45-1.00)
cyl("Bath_shower_riser", 1.46,-3.18, Z0+1.05, 0.018,2.05,(0,0,0), CHROME,0.12,1.0)
cyl("Bath_shower_arm", 1.46,-3.02, Z0+2.03, 0.016,0.30,(math.radians(90),0,0), CHROME,0.12,1.0)
cyl("Bath_shower_head", 1.46,-2.88, Z0+2.02, 0.11,0.03,(0,0,0), CHROME,0.15,1.0)
cyl("Bath_shower_valve", 1.55,-3.19, Z0+1.05, 0.04,0.06,(0,math.radians(90),0), CHROME,0.12,1.0)

# ---- TOILET (right wall, centered ~x1.2 / z1.8; tank against right wall x1.62) ----
cube("Bath_wc_tank", 1.40,1.62, -1.95,-1.65, Z0+0.50,Z0+1.02, WHITE,0.25)
cube("Bath_wc_bowl", 1.02,1.42, -1.98,-1.62, Z0,Z0+0.40, WHITE,0.25)
cube("Bath_wc_seat", 1.03,1.41, -1.99,-1.61, Z0+0.40,Z0+0.44, WHITE,0.25)

# ---- VANITY (right wall, FRONT of toilet = to your left when facing the toilet) ----
cube("Bath_van_cab", 1.10,1.62, -1.48,-0.78, Z0,Z0+0.78, WOOD,0.5)
cube("Bath_van_top", 1.06,1.62, -1.52,-0.74, Z0+0.78,Z0+0.83, STONE,0.3)
cyl("Bath_van_basin", 1.36,-1.13, Z0+0.92, 0.16,0.13,(0,0,0), WHITE,0.2)
cyl("Bath_van_faucet", 1.54,-1.13, Z0+0.88, 0.02,0.20,(0,0,0), CHROME,0.1,1.0)
cyl("Bath_van_spout", 1.46,-1.13, Z0+1.05, 0.016,0.16,(0,math.radians(90),0), CHROME,0.1,1.0)
cube("Bath_mirror", 1.605,1.615, -1.45,-0.80, Z0+1.05,Z0+1.95, MIRROR,0.03,1.0)

# ---- towel bar (front wall z0.70 -> y-0.70, right of entry) ----
cyl("Bath_towel_bar", 1.05,-0.72, Z0+1.15, 0.014,0.55,(0,math.radians(90),0), CHROME,0.12,1.0)

# ---- wall light on Wall_3 (front wall, bathroom side z0.70 -> y-0.70), centered high ----
fx=cube("Bath_light_fixture", 0.62,0.94, -0.76,-0.71, 2.72,2.98, (1,0.96,0.85,1),0.3)
_m=fx.data.materials[0]; _b=_m.node_tree.nodes.get("Principled BSDF")
for _e in ("Emission Color","Emission"):
    if _e in _b.inputs: _b.inputs[_e].default_value=(1,0.95,0.85,1); break
if "Emission Strength" in _b.inputs: _b.inputs["Emission Strength"].default_value=10.0
for o in list(bpy.data.objects):
    if o.name=="Light_bath": bpy.data.objects.remove(o,do_unlink=True)
_lt=bpy.data.lights.new("Light_bath","POINT"); _lt.energy=100; _lt.color=(1.0,0.94,0.85)
_lt.use_shadow=False
_lo=bpy.data.objects.new("Light_bath",_lt); bpy.context.scene.collection.objects.link(_lo)
_lo.location=(0.78,-0.92,2.80)

RESULT="bathroom re-zoned + wall light on Wall_3"

