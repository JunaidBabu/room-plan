import bpy, bmesh, math
def g2b(x,y,z): return (x,-z,y)
# ---- door swing arc marker (Wall_4 door, hinge at back corner) ----
for n in ("Door_swing_marker",):
    o=bpy.data.objects.get(n)
    if o: bpy.data.objects.remove(o,do_unlink=True)
Hx,Hz=1.4796,-2.904; R=0.90; steps=20
bm=bmesh.new()
cen=bm.verts.new(g2b(Hx,0.02,Hz))
rim=[]
for i in range(steps+1):
    a=math.radians(90+90*i/steps)
    rim.append(bm.verts.new(g2b(Hx+R*math.cos(a),0.02,Hz+R*math.sin(a))))
for i in range(steps): bm.faces.new((cen,rim[i],rim[i+1]))
bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
me=bpy.data.meshes.new("Door_swing_marker"); bm.to_mesh(me); bm.free()
mk=bpy.data.objects.new("Door_swing_marker",me); bpy.context.scene.collection.objects.link(mk)
m=bpy.data.materials.new("SwingMark"); m.use_nodes=True
b=m.node_tree.nodes.get("Principled BSDF")
b.inputs["Base Color"].default_value=(0.95,0.45,0.1,1)
for e in ("Emission Color","Emission"):
    if e in b.inputs: b.inputs[e].default_value=(0.95,0.45,0.1,1); break
if "Emission Strength" in b.inputs: b.inputs["Emission Strength"].default_value=1.5
b.inputs["Alpha"].default_value=0.35
mk.data.materials.append(m)

# ---- reposition bed left to clear the swing (center x -0.45) ----
def box(bm,xa,xb,ya,yb,za,zb):
    xs=[xa,xb];ys=[-zb,-za];zs=[ya,yb]
    vs=[bm.verts.new((x,y,z)) for x in xs for y in ys for z in zs]
    V=lambda i,j,k: vs[4*i+2*j+k]
    for f in [(V(0,0,0),V(0,1,0),V(0,1,1),V(0,0,1)),(V(1,0,0),V(1,1,0),V(1,1,1),V(1,0,1)),
              (V(0,0,0),V(1,0,0),V(1,0,1),V(0,0,1)),(V(0,1,0),V(1,1,0),V(1,1,1),V(0,1,1)),
              (V(0,0,0),V(1,0,0),V(1,1,0),V(0,1,0)),(V(0,0,1),V(1,0,1),V(1,1,1),V(0,1,1))]:
        bm.faces.new(f)
def mkobj(name,boxes,color,rough=0.7):
    bm=bmesh.new()
    for bx in boxes: box(bm,*bx)
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    ob=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(ob)
    mt=bpy.data.materials.new(name+"_mat"); mt.use_nodes=True
    bs=mt.node_tree.nodes.get("Principled BSDF")
    bs.inputs["Base Color"].default_value=color; bs.inputs["Roughness"].default_value=rough
    ob.data.materials.append(mt); return ob
for n in ("Bed_frame","Bed_mattress","Bed_pillows"):
    o=bpy.data.objects.get(n)
    if o: bpy.data.objects.remove(o,do_unlink=True)
OX=-0.45; X0,X1=-0.965+OX,0.965+OX; ZH,ZF=-2.89,-0.86
mkobj("Bed_frame",[(X0,X1,0.0,0.30,ZH,ZF),(X0,X1,0.30,1.10,ZH-0.06,ZH)],(0.32,0.22,0.14,1),0.6)
mkobj("Bed_mattress",[(X0+0.04,X1-0.04,0.30,0.56,ZH,ZF-0.03)],(0.85,0.85,0.83,1),0.8)
mkobj("Bed_pillows",[(X0+0.08,OX-0.03,0.56,0.68,ZH+0.06,ZH+0.55),(OX+0.03,X1-0.08,0.56,0.68,ZH+0.06,ZH+0.55)],(0.95,0.95,0.95,1),0.9)
RESULT="swing marked; bed shifted to center x=%.2f (right edge %.2f clears swing)"%(OX,X1)
