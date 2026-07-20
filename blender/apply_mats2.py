import bpy
TX = "/Users/junaidbabu/Projects/Personal/Home/textures/"

def load(path, noncolor):
    img = bpy.data.images.load(path, check_existing=True)
    if noncolor: img.colorspace_settings.name = 'Non-Color'
    return img

def pbr_mat(name, alb, rough, nrm, scale):
    if bpy.data.materials.get(name): return bpy.data.materials[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (scale,scale,scale)
    nt.links.new(tc.outputs["UV"], mp.inputs["Vector"])
    def tex(p, nc):
        n = nt.nodes.new("ShaderNodeTexImage"); n.image = load(p, nc); n.extension = 'REPEAT'
        nt.links.new(mp.outputs["Vector"], n.inputs["Vector"]); return n
    a = tex(alb, False); r = tex(rough, True); nn = tex(nrm, True)
    nmap = nt.nodes.new("ShaderNodeNormalMap"); nt.links.new(nn.outputs["Color"], nmap.inputs["Color"])
    nt.links.new(a.outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(r.outputs["Color"], bsdf.inputs["Roughness"])
    nt.links.new(nmap.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m

# --- TILE: bathroom floor + shower tray ---
TILE = pbr_mat("TilePBR", TX+"tile_albedo.png", TX+"tile_rough.png", TX+"tile_normal.png", 1.0)
for n in ("Floor_Closet","Bath_shower_tray"):
    o = bpy.data.objects.get(n)
    if o: o.data.materials.clear(); o.data.materials.append(TILE)

# --- FABRIC: keep each object's colour, add weave normal + high roughness ---
fnrm = load(TX+"fabric_normal.png", True); frgh = load(TX+"fabric_rough.png", True)
def base_color(o):
    try: return tuple(o.data.materials[0].node_tree.nodes.get("Principled BSDF").inputs["Base Color"].default_value)
    except: return (0.8,0.8,0.8,1)
def fabric_for(color):
    m = bpy.data.materials.new("FabricPBR"); m.use_nodes = True; nt = m.node_tree
    bsdf = nt.nodes.get("Principled BSDF"); bsdf.inputs["Base Color"].default_value = color
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (3,3,3)
    nt.links.new(tc.outputs["UV"], mp.inputs["Vector"])
    r = nt.nodes.new("ShaderNodeTexImage"); r.image = frgh; r.extension='REPEAT'; nt.links.new(mp.outputs["Vector"], r.inputs["Vector"])
    nn = nt.nodes.new("ShaderNodeTexImage"); nn.image = fnrm; nn.extension='REPEAT'; nt.links.new(mp.outputs["Vector"], nn.inputs["Vector"])
    nmap = nt.nodes.new("ShaderNodeNormalMap"); nmap.inputs["Strength"].default_value = 0.5
    nt.links.new(nn.outputs["Color"], nmap.inputs["Color"])
    nt.links.new(r.outputs["Color"], bsdf.inputs["Roughness"])
    nt.links.new(nmap.outputs["Normal"], bsdf.inputs["Normal"])
    return m
for o in bpy.data.objects:
    if o.type=='MESH' and (o.name in ("Bed_mattress","Bed_pillows","Clo_bench_cush") or o.name.startswith("Clo_cloth_")):
        fm = fabric_for(base_color(o)); o.data.materials.clear(); o.data.materials.append(fm)

# --- CERAMIC: glossy white for toilet + basin ---
for n in ("Bath_wc_tank","Bath_wc_bowl","Bath_wc_seat","Bath_van_basin"):
    o = bpy.data.objects.get(n)
    if o and o.data.materials:
        b = o.data.materials[0].node_tree.nodes.get("Principled BSDF")
        if b: b.inputs["Roughness"].default_value = 0.1
RESULT = "applied tile, fabric, ceramic"
