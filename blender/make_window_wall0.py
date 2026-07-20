import bpy, bmesh, math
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
    ob.data.materials.append(mt); return ob

# Wall_0 LIVE: z -3.281(out)..-3.171(in). Room +z.
ZIN,ZOUT=-3.171,-3.281
X0,X1=-1.0786,1.0296; Y0,Y1=0.30,2.191
BW,MW=0.06,0.03
F0,F1=ZOUT,ZOUT+0.04; GZ=ZOUT+0.02
# cut hole through wall
wall=bpy.data.objects.get("Wall_0")
cb=bmesh.new(); box(cb, X0,X1, Y0,Y1, ZOUT-0.03, ZIN+0.03)
bmesh.ops.recalc_face_normals(cb,faces=cb.faces)
cme=bpy.data.meshes.new("_c"); cb.to_mesh(cme); cb.free()
cut=bpy.data.objects.new("_c",cme); bpy.context.scene.collection.objects.link(cut)
md=wall.modifiers.new("cut","BOOLEAN"); md.operation='DIFFERENCE'; md.object=cut; md.solver='EXACT'
with bpy.context.temp_override(object=wall,active_object=wall,selected_objects=[wall]):
    bpy.ops.object.modifier_apply(modifier=md.name)
bpy.data.objects.remove(cut,do_unlink=True)
# window on outer face
for n in ("Window_wall0_frame","Window_wall0_glass"):
    o=bpy.data.objects.get(n)
    if o: bpy.data.objects.remove(o,do_unlink=True)
xc=(X0+X1)/2; yc=(Y0+Y1)/2
mkobj("Window_wall0_frame",[
    (X0,X1, Y0,Y0+BW, F0,F1),(X0,X1, Y1-BW,Y1, F0,F1),
    (X0,X0+BW, Y0,Y1, F0,F1),(X1-BW,X1, Y0,Y1, F0,F1),
    (xc-MW/2,xc+MW/2, Y0+BW,Y1-BW, GZ-0.005,GZ+0.005),
    (X0+BW,X1-BW, yc-MW/2,yc+MW/2, GZ-0.005,GZ+0.005),
],(0.93,0.93,0.91,1),0.5)
mkobj("Window_wall0_glass",[(X0+BW,X1-BW, Y0+BW,Y1-BW, GZ-0.004,GZ+0.004)],(0.78,0.87,0.92,1),0.03,True)
RESULT="Wall_0 hole re-cut + window on real outer face z=%.3f"%ZOUT
