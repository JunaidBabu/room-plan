import bpy, bmesh
def box(bm,xa,xb,ya,yb,za,zb):
    xs=[xa,xb];ys=[-zb,-za];zs=[ya,yb]
    vs=[bm.verts.new((x,y,z)) for x in xs for y in ys for z in zs]
    V=lambda i,j,k: vs[4*i+2*j+k]
    for f in [(V(0,0,0),V(0,1,0),V(0,1,1),V(0,0,1)),(V(1,0,0),V(1,1,0),V(1,1,1),V(1,0,1)),
              (V(0,0,0),V(1,0,0),V(1,0,1),V(0,0,1)),(V(0,1,0),V(1,1,0),V(1,1,1),V(0,1,1)),
              (V(0,0,0),V(1,0,0),V(1,1,0),V(0,1,0)),(V(0,0,1),V(1,0,1),V(1,1,1),V(0,1,1))]:
        bm.faces.new(f)
def mkobj(name,boxes,color,rough,trans=False):
    bm=bmesh.new()
    for bx in boxes: box(bm,*bx)
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    ob=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(ob)
    mt=bpy.data.materials.new(name+"_m"); mt.use_nodes=True
    bs=mt.node_tree.nodes.get("Principled BSDF")
    bs.inputs["Base Color"].default_value=color; bs.inputs["Roughness"].default_value=rough
    if trans:
        for nm in ("Transmission Weight","Transmission"):
            if nm in bs.inputs: bs.inputs[nm].default_value=1.0; break
        if "IOR" in bs.inputs: bs.inputs["IOR"].default_value=1.5
    ob.data.materials.append(mt); return ob

# Window_0 LEFT wall (Wall_1): interior -1.644, exterior -1.754. Room +x. Glass on OUTER face.
XIN,XOUT=-1.644,-1.754
Y0,Y1=1.00,2.47; Z0,Z1=-2.16,-0.52
BW,MW=0.06,0.03
F0,F1=XOUT,XOUT+0.04          # frame within wall at outer face (toward room = +x)
GX=XOUT+0.02
for n in ("Window_0","Window_0_frame","Window_0_glass"):
    o=bpy.data.objects.get(n)
    if o: bpy.data.objects.remove(o,do_unlink=True)
zc=(Z0+Z1)/2; yc=(Y0+Y1)/2
mkobj("Window_0_frame",[
    (F0,F1, Y0,Y0+BW, Z0,Z1),(F0,F1, Y1-BW,Y1, Z0,Z1),
    (F0,F1, Y0,Y1, Z0,Z0+BW),(F0,F1, Y0,Y1, Z1-BW,Z1),
    (GX-0.005,GX+0.005, Y0+BW,Y1-BW, zc-MW/2,zc+MW/2),
    (GX-0.005,GX+0.005, yc-MW/2,yc+MW/2, Z0+BW,Z1-BW),
],(0.93,0.93,0.91,1),0.5)
mkobj("Window_0_glass",[(GX-0.004,GX+0.004, Y0+BW,Y1-BW, Z0+BW,Z1-BW)],(0.78,0.87,0.92,1),0.03,True)
RESULT="Window_0 glass on outer face, no sill/projection"
