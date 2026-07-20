import bpy, bmesh, math
def box(bm,xa,xb,ya,yb,za,zb):
    xs=[xa,xb];ys=[-zb,-za];zs=[ya,yb]
    vs=[bm.verts.new((x,y,z)) for x in xs for y in ys for z in zs]
    V=lambda i,j,k: vs[4*i+2*j+k]
    for f in [(V(0,0,0),V(0,1,0),V(0,1,1),V(0,0,1)),(V(1,0,0),V(1,1,0),V(1,1,1),V(1,0,1)),
              (V(0,0,0),V(1,0,0),V(1,0,1),V(0,0,1)),(V(0,1,0),V(1,1,0),V(1,1,1),V(0,1,1)),
              (V(0,0,0),V(1,0,0),V(1,1,0),V(0,1,0)),(V(0,0,1),V(1,0,1),V(1,1,1),V(0,1,1))]:
        bm.faces.new(f)
def mkobj(name,boxes,color,rough=0.5,alpha=1.0):
    bm=bmesh.new()
    for bx in boxes: box(bm,*bx)
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    ob=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(ob)
    mt=bpy.data.materials.new(name+"_mat"); mt.use_nodes=True
    bs=mt.node_tree.nodes.get("Principled BSDF")
    bs.inputs["Base Color"].default_value=color; bs.inputs["Roughness"].default_value=rough
    if "Alpha" in bs.inputs: bs.inputs["Alpha"].default_value=alpha
    ob.data.materials.append(mt); return ob
for n in ("Door_leaf","Door_handle","Door_frame","Door_swing_marker"):
    o=bpy.data.objects.get(n)
    if o: bpy.data.objects.remove(o,do_unlink=True)

# LIVE Wall_4 opening
Z0,Z1=-3.153,-2.164          # opening width (hinge at Z0 corner)
Y0,Y1=0.090,2.358            # floor to head
XIN,XOUT=1.6159,1.7260       # interior(room) / exterior faces; room is -x

# 2cm leaf on OUTER face, slightly larger than opening so it fully covers (door stop)
LX0,LX1=XOUT-0.02,XOUT
mkobj("Door_leaf",[
    (LX0,LX1, Y0,Y1+0.01, Z0-0.01,Z1+0.01),                 # slab covers opening
    (LX0-0.004,LX0, 0.35,1.10, Z0+0.10,Z1-0.10),            # lower panel
    (LX0-0.004,LX0, 1.25,2.20, Z0+0.10,Z1-0.10),            # upper panel
],(0.40,0.26,0.14,1),0.5)
mkobj("Door_handle",[
    (LX0-0.09,LX0-0.03, 1.00,1.07, Z1-0.16,Z1-0.10),
    (LX0-0.03,LX0, 0.98,1.09, Z1-0.17,Z1-0.09),
],(0.15,0.15,0.16,1),0.35)

# swing marker (hinge at corner Z0, radius = opening width, into room -x)
R=Z1-Z0; Hx,Hz=XIN,Z0; steps=20
bm=bmesh.new()
def g2b(x,y,z): return (x,-z,y)
cen=bm.verts.new(g2b(Hx,0.02,Hz)); rim=[]
for i in range(steps+1):
    a=math.radians(90+90*i/steps)
    rim.append(bm.verts.new(g2b(Hx+R*math.cos(a),0.02,Hz+R*math.sin(a))))
for i in range(steps): bm.faces.new((cen,rim[i],rim[i+1]))
bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
me=bpy.data.meshes.new("Door_swing_marker"); bm.to_mesh(me); bm.free()
mk=bpy.data.objects.new("Door_swing_marker",me); bpy.context.scene.collection.objects.link(mk)
mm=bpy.data.materials.new("SwingMark"); mm.use_nodes=True
mb=mm.node_tree.nodes.get("Principled BSDF"); mb.inputs["Base Color"].default_value=(0.95,0.45,0.1,1)
if "Alpha" in mb.inputs: mb.inputs["Alpha"].default_value=0.35
mk.data.materials.append(mm)
RESULT="door refit to LIVE opening z%.2f..%.2f y%.2f..%.2f, swing R=%.2f"%(Z0,Z1,Y0,Y1,R)
