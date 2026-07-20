import bpy
def bounds(names):
    xs=[];ys=[];zs=[]
    for o in bpy.data.objects:
        if o.type!='MESH': continue
        if o.name in names:
            for v in o.data.vertices:
                w=o.matrix_world@v.co; xs.append(w.x); ys.append(w.z); zs.append(-w.y)
    if not xs: return None
    return (min(xs),max(xs),min(ys),max(ys),min(zs),max(zs))

out=[]
for label,names in [("Other",{"Floor_Other"}),("Closet",{"Floor_Closet"}),
                    ("Ceil_Other",{"Ceiling_Other"}),("Ceil_Closet",{"Ceiling_Closet"})]:
    b=bounds(names)
    if b: out.append("%s: x %.2f..%.2f  y %.2f..%.2f  z %.2f..%.2f  (w=%.2f d=%.2f)"%(label,b[0],b[1],b[2],b[3],b[4],b[5],b[1]-b[0],b[5]-b[4]))
# list all walls near these areas
for o in bpy.data.objects:
    if o.type!='MESH' or not o.name.startswith("Wall"): continue
    xs=[(o.matrix_world@v.co).x for v in o.data.vertices]
    zs=[-(o.matrix_world@v.co).y for v in o.data.vertices]
    ys=[(o.matrix_world@v.co).z for v in o.data.vertices]
    out.append("%s: x %.2f..%.2f z %.2f..%.2f y %.2f..%.2f"%(o.name,min(xs),max(xs),min(zs),max(zs),min(ys),max(ys)))
RESULT="\n".join(out)
