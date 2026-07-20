import bpy, math
# BATHROOM ("Closet" floor). Blender coords: x=gltf x, y=-gltf z, z=up.
# usable x -0.05..1.62 ; gltf z 0.70..3.26 -> blender y -3.26..-0.70 ; floor z0=-0.05
Z0=-0.05
def matit(ob,name,color,rough=0.5,metal=0.0,trans=0.0):
    m=bpy.data.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value=color
    b.inputs["Roughness"].default_value=rough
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
    if o.name.startswith("Bath_") or o.name.startswith("Cylinder") or o.name.startswith("Cube") or o.name.startswith("Sphere"):
        bpy.data.objects.remove(o,do_unlink=True)

WHITE=(0.95,0.95,0.94,1); CHROME=(0.8,0.8,0.82,1); GLASS=(0.82,0.9,0.94,1)
STONE=(0.86,0.85,0.82,1); WOOD=(0.45,0.32,0.20,1); MIRROR=(0.92,0.93,0.95,1)

# ---- SHOWER (back-right corner) ----
cube("Bath_shower_tray", 0.72,1.60, -3.24,-2.36, Z0,Z0+0.06, (0.8,0.8,0.78,1),0.3)
cube("Bath_shower_glassA", 0.72,0.74, -3.24,-2.36, Z0,Z0+2.0, GLASS,0.02,0.0,1.0)     # side panel
cube("Bath_shower_glassB", 1.05,1.60, -2.38,-2.36, Z0,Z0+2.0, GLASS,0.02,0.0,1.0)     # front panel (entry gap x0.74-1.05)
# riser pipe + rain head on back wall
cyl("Bath_shower_riser", 1.45,-3.18, Z0+1.05, 0.018,2.1,(0,0,0), CHROME,0.12,1.0)
cyl("Bath_shower_arm", 1.45,-3.02, Z0+2.05, 0.016,0.32,(math.radians(90),0,0), CHROME,0.12,1.0)
cyl("Bath_shower_head", 1.45,-2.88, Z0+2.03, 0.11,0.03,(0,0,0), CHROME,0.15,1.0)
cyl("Bath_shower_valve", 1.55,-3.19, Z0+1.05, 0.04,0.06,(0,math.radians(90),0), CHROME,0.12,1.0)

# ---- TOILET (back-left corner, against back wall) ----
cube("Bath_wc_tank", 0.12,0.54, -3.24,-3.06, Z0+0.50,Z0+1.02, WHITE,0.25)
cube("Bath_wc_bowl", 0.16,0.50, -3.06,-2.66, Z0,Z0+0.40, WHITE,0.25)
cube("Bath_wc_seat", 0.15,0.51, -3.07,-2.64, Z0+0.40,Z0+0.44, WHITE,0.25)

# ---- VANITY (right wall, front zone) ----
cube("Bath_van_cab", 1.14,1.60, -1.58,-0.82, Z0,Z0+0.80, WOOD,0.5)
cube("Bath_van_top", 1.10,1.62, -1.62,-0.78, Z0+0.80,Z0+0.85, STONE,0.3)
cyl("Bath_van_basin", 1.37,-1.20, Z0+0.93, 0.16,0.13,(0,0,0), WHITE,0.2)
cyl("Bath_van_faucet", 1.37,-1.44, Z0+0.86, 0.02,0.22,(0,0,0), CHROME,0.1,1.0)
cyl("Bath_van_spout", 1.37,-1.36, Z0+1.05, 0.016,0.16,(math.radians(90),0,0), CHROME,0.1,1.0)
cube("Bath_mirror", 1.605,1.615, -1.55,-0.85, Z0+1.05,Z0+1.95, MIRROR,0.03,1.0)

# ---- towel rail (front wall area, left) ----
cyl("Bath_towel_rail", 0.30,-0.74, Z0+1.15, 0.014,0.55,(math.radians(90),0,0), CHROME,0.12,1.0)

RESULT="bathroom built: shower+glass+rainhead, toilet, vanity+basin+mirror, towel rail"
