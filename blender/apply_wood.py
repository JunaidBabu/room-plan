import bpy
TX = "/Users/junaidbabu/Projects/Personal/Home/textures/"

def wood_mat():
    m = bpy.data.materials.get("WoodPBR")
    if m: return m
    m = bpy.data.materials.new("WoodPBR"); m.use_nodes = True; nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); out.location = (700,0)
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled"); bsdf.location = (400,0)
    tc = nt.nodes.new("ShaderNodeTexCoord"); tc.location = (-600,0)
    mp = nt.nodes.new("ShaderNodeMapping"); mp.location = (-400,0)
    mp.inputs["Scale"].default_value = (2.5,2.5,2.5)
    nt.links.new(tc.outputs["UV"], mp.inputs["Vector"])
    def tex(path, noncolor, y):
        n = nt.nodes.new("ShaderNodeTexImage"); n.location = (-150,y)
        n.image = bpy.data.images.load(path, check_existing=True); n.extension = 'REPEAT'
        if noncolor: n.image.colorspace_settings.name = 'Non-Color'
        nt.links.new(mp.outputs["Vector"], n.inputs["Vector"]); return n
    alb = tex(TX+"wood_albedo.png", False, 250)
    rgh = tex(TX+"wood_rough.png", True, 0)
    nrm = tex(TX+"wood_normal.png", True, -250)
    nmap = nt.nodes.new("ShaderNodeNormalMap"); nmap.location = (150,-250); nmap.inputs["Strength"].default_value = 0.6
    nt.links.new(nrm.outputs["Color"], nmap.inputs["Color"])
    nt.links.new(alb.outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(rgh.outputs["Color"], bsdf.inputs["Roughness"])
    nt.links.new(nmap.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m

WM = wood_mat()
def is_wood(n):
    return (n.startswith("Clo_wd") or n.startswith("Clo_sh_") or n=="Clo_bench_base"
            or n.startswith("Clo_mirror_frame") or n=="Bed_frame" or n=="Bath_van_cab"
            or n=="Door_leaf" or n=="rack_over_door" or n=="Fan_blades")

cnt=0
for o in bpy.data.objects:
    if o.type=='MESH' and is_wood(o.name):
        o.data.materials.clear(); o.data.materials.append(WM); cnt+=1
RESULT="applied WoodPBR to %d objects"%cnt
