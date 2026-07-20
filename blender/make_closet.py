import bpy, math
# WALK-IN CLOSET ("Other" floor). Blender: x -1.64..-0.16 ; gltf z0.70..3.26 -> y -3.26..-0.70 ; floor z0=0.09
Z0=0.09
def matit(ob,name,color,rough=0.5,metal=0.0):
    m=bpy.data.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value=color; b.inputs["Roughness"].default_value=rough
    if "Metallic" in b.inputs: b.inputs["Metallic"].default_value=metal
    ob.data.materials.append(m); return ob
def cube(name,x0,x1,y0,y1,z0,z1,color,rough=0.5,metal=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1.0,location=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2))
    o=bpy.context.active_object; o.name=name; o.scale=(abs(x1-x0),abs(y1-y0),abs(z1-z0))
    return matit(o,name+"_m",color,rough,metal)
def cyl(name,cx,cy,cz,r,d,rot,color,rough=0.5,metal=0.0):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d,location=(cx,cy,cz),rotation=rot)
    o=bpy.context.active_object; o.name=name
    return matit(o,name+"_m",color,rough,metal)

for o in list(bpy.data.objects):
    if o.name.startswith("Clo_") or o.name.startswith("Cylinder") or o.name.startswith("Cube") or o.name.startswith("Sphere"):
        bpy.data.objects.remove(o,do_unlink=True)

WOOD=(0.52,0.38,0.24,1); WOOD2=(0.62,0.47,0.31,1); METAL=(0.75,0.75,0.78,1)
FAB=(0.80,0.76,0.68,1); MIRROR=(0.92,0.93,0.95,1)
CLOTHES=[(0.75,0.32,0.28,1),(0.30,0.38,0.52,1),(0.88,0.85,0.78,1),(0.35,0.45,0.35,1),
         (0.55,0.50,0.60,1),(0.20,0.22,0.25,1),(0.82,0.68,0.45,1)]

# ---- LEFT WARDROBE (open, against x-1.64) ----
cube("Clo_wd_back", -1.64,-1.61, -3.15,-1.20, Z0,2.35, WOOD,0.5)
cube("Clo_wd_topA", -1.61,-1.14, -3.15,-1.20, 1.68,1.72, WOOD2,0.5)   # shelf
cube("Clo_wd_topB", -1.61,-1.14, -3.15,-1.20, 2.02,2.06, WOOD2,0.5)   # shelf
cube("Clo_wd_topC", -1.61,-1.14, -3.15,-1.20, 2.32,2.35, WOOD2,0.5)   # top
cube("Clo_wd_sideL", -1.61,-1.14, -3.15,-3.12, Z0,2.35, WOOD2,0.5)
cube("Clo_wd_sideR", -1.61,-1.14, -1.23,-1.20, Z0,2.35, WOOD2,0.5)
cyl("Clo_wd_rod", -1.36,-2.18, 1.55, 0.015,1.85,(math.radians(90),0,0), METAL,0.15,1.0)  # hanging rod along y
# hanging clothes
yy=-3.02
for i in range(7):
    cube("Clo_cloth_%d"%i, -1.30,-1.18, yy,yy+0.11, 0.62,1.52, CLOTHES[i%len(CLOTHES)],0.8)
    yy+=0.245

# ---- BACK-WALL CUBBY SHELVING (against y-3.26) ----
cube("Clo_sh_back", -1.05,-0.22, -3.26,-3.23, Z0,2.40, WOOD,0.5)
for zx in (Z0,0.62,1.15,1.72,2.40):                     # horizontal shelves
    cube("Clo_sh_h_%d"%int(zx*100), -1.05,-0.22, -3.26,-2.96, zx,zx+0.03, WOOD2,0.5)
for xx in (-1.05,-0.78,-0.50,-0.22):                    # vertical dividers
    cube("Clo_sh_v_%d"%int(-xx*100), xx,xx+0.03, -3.26,-2.96, Z0,2.40, WOOD2,0.5)
# a few folded stacks / boxes on shelves
cube("Clo_box1", -1.00,-0.82, -3.20,-3.00, 0.66,0.86, (0.7,0.55,0.4,1),0.7)
cube("Clo_box2", -0.72,-0.55, -3.20,-3.00, 1.19,1.42, (0.5,0.55,0.6,1),0.7)
cube("Clo_box3", -0.44,-0.26, -3.20,-3.00, 0.66,0.82, (0.8,0.78,0.72,1),0.7)

# ---- CENTER BENCH ----
cube("Clo_bench_base", -1.02,-0.52, -2.35,-1.45, Z0,Z0+0.32, WOOD,0.5)
cube("Clo_bench_cush", -1.04,-0.50, -2.37,-1.43, Z0+0.32,Z0+0.44, FAB,0.85)

# ---- FULL-HEIGHT MIRROR on right partition (x-0.16) ----
cube("Clo_mirror", -0.175,-0.16, -2.55,-1.85, 0.55,2.10, MIRROR,0.03,1.0)
# frame as a 4-sided border (opening left clear so the mirror shows), just in front of glass
cube("Clo_mirror_frame_top", -0.19,-0.16, -2.59,-1.81, 2.10,2.14, WOOD,0.4)
cube("Clo_mirror_frame_bot", -0.19,-0.16, -2.59,-1.81, 0.51,0.55, WOOD,0.4)
cube("Clo_mirror_frame_l",   -0.19,-0.16, -2.59,-2.55, 0.55,2.10, WOOD,0.4)
cube("Clo_mirror_frame_r",   -0.19,-0.16, -1.85,-1.81, 0.55,2.10, WOOD,0.4)

RESULT="walk-in closet built: wardrobe+rod+clothes, cubby shelving, bench, mirror"
