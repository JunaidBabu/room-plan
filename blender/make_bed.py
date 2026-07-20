import bpy, bmesh
def box(bm,xa,xb,ya,yb,za,zb):
    xs=[xa,xb];ys=[-zb,-za];zs=[ya,yb]
    vs=[bm.verts.new((x,y,z)) for x in xs for y in ys for z in zs]
    V=lambda i,j,k: vs[4*i+2*j+k]
    for f in [(V(0,0,0),V(0,1,0),V(0,1,1),V(0,0,1)),(V(1,0,0),V(1,1,0),V(1,1,1),V(1,0,1)),
              (V(0,0,0),V(1,0,0),V(1,0,1),V(0,0,1)),(V(0,1,0),V(1,1,0),V(1,1,1),V(0,1,1)),
              (V(0,0,0),V(1,0,0),V(1,1,0),V(0,1,0)),(V(0,0,1),V(1,0,1),V(1,1,1),V(0,1,1))]:
        bm.faces.new(f)
def mkobj(name, boxes, color, rough=0.7):
    bm=bmesh.new()
    for b in boxes: box(bm,*b)
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    ob=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(ob)
    m=bpy.data.materials.new(name+"_mat"); m.use_nodes=True
    bs=m.node_tree.nodes.get("Principled BSDF")
    bs.inputs["Base Color"].default_value=color; bs.inputs["Roughness"].default_value=rough
    ob.data.materials.append(m); return ob

for n in ("Bed_frame","Bed_mattress","Bed_pillows"):
    o=bpy.data.objects.get(n)
    if o: bpy.data.objects.remove(o,do_unlink=True)

X0,X1=-0.965,0.965
ZH,ZF=-2.89,-0.86     # head near back wall, foot toward room
# frame/base + headboard (wood)
mkobj("Bed_frame",[
    (X0,X1, 0.0,0.30, ZH,ZF),           # base
    (X0,X1, 0.30,1.10, ZH-0.06,ZH),     # headboard
], (0.32,0.22,0.14,1), 0.6)
# mattress (light grey)
mkobj("Bed_mattress",[(X0+0.04,X1-0.04, 0.30,0.56, ZH,ZF-0.03)], (0.85,0.85,0.83,1), 0.8)
# two pillows (white)
mkobj("Bed_pillows",[
    (X0+0.08,-0.03, 0.56,0.68, ZH+0.06,ZH+0.55),
    (0.03,X1-0.08, 0.56,0.68, ZH+0.06,ZH+0.55),
], (0.95,0.95,0.95,1), 0.9)
RESULT="king bed placed against back wall, centered (x0)"
