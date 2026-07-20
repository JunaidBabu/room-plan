import bpy, bmesh
def box(bm,xa,xb,ya,yb,za,zb):
    xs=[xa,xb];ys=[-zb,-za];zs=[ya,yb]
    vs=[bm.verts.new((x,y,z)) for x in xs for y in ys for z in zs]
    V=lambda i,j,k: vs[4*i+2*j+k]
    for f in [(V(0,0,0),V(0,1,0),V(0,1,1),V(0,0,1)),(V(1,0,0),V(1,1,0),V(1,1,1),V(1,0,1)),
              (V(0,0,0),V(1,0,0),V(1,0,1),V(0,0,1)),(V(0,1,0),V(1,1,0),V(1,1,1),V(0,1,1)),
              (V(0,0,0),V(1,0,0),V(1,1,0),V(0,1,0)),(V(0,0,1),V(1,0,1),V(1,1,1),V(0,1,1))]:
        bm.faces.new(f)

# --- add rack at LIVE Wall_4 coords ---
w4=bpy.data.objects.get("Wall_4"); mw=w4.matrix_world
xs=[(mw@v.co).x for v in w4.data.vertices]; zs=[-(mw@v.co).y for v in w4.data.vertices]
XIN=min(xs); Z0=min(zs)+0.06; Z1=max(zs)-0.06; YB=2.358
o=bpy.data.objects.get("rack_over_door")
if o: bpy.data.objects.remove(o,do_unlink=True)
bm=bmesh.new(); box(bm, XIN-0.45, XIN, YB, YB+0.07, Z0, Z1)
bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
me=bpy.data.meshes.new("rack_over_door"); bm.to_mesh(me); bm.free()
rk=bpy.data.objects.new("rack_over_door",me); bpy.context.scene.collection.objects.link(rk)
mt=bpy.data.materials.new("RackWood"); mt.use_nodes=True
bs=mt.node_tree.nodes.get("Principled BSDF")
bs.inputs["Base Color"].default_value=(0.35,0.24,0.15,1); bs.inputs["Roughness"].default_value=0.6
rk.data.materials.append(mt)

# --- write whole scene to room-full.glb ---
out="/Users/junaidbabu/Projects/Personal/Home/room-full.glb"
bpy.ops.export_scene.gltf(filepath=out, export_format='GLB', export_yup=True,
    export_apply=True, export_lights=True, use_selection=False)
RESULT="rack added; wrote room-full.glb"
