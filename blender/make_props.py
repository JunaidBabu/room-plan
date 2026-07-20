import bpy
# Props. Blender coords: x=gltf x, y=-gltf z, z=up. Living floor top ~0.13, bath floor ~-0.05.
def matit(ob,name,color,rough=0.8,metal=0.0):
    m=bpy.data.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value=color; b.inputs["Roughness"].default_value=rough
    if "Metallic" in b.inputs: b.inputs["Metallic"].default_value=metal
    ob.data.materials.append(m); return ob
def cube(name,x0,x1,y0,y1,z0,z1,color,rough=0.8):
    bpy.ops.mesh.primitive_cube_add(size=1.0,location=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2))
    o=bpy.context.active_object; o.name=name; o.scale=(abs(x1-x0),abs(y1-y0),abs(z1-z0))
    return matit(o,name+"_m",color,rough)
def cyl(name,cx,cy,cz,r,d,color,rough=0.6):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d,location=(cx,cy,cz))
    o=bpy.context.active_object; o.name=name; return matit(o,name+"_m",color,rough)
def ico(name,cx,cy,cz,r,color):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=r,location=(cx,cy,cz))
    o=bpy.context.active_object; o.name=name; return matit(o,name+"_m",color,0.85)

for o in list(bpy.data.objects):
    if o.name.startswith("Prop_") or o.name.startswith("Cube") or o.name.startswith("Cylinder") or o.name.startswith("Icosphere") or o.name.startswith("Sphere"):
        bpy.data.objects.remove(o,do_unlink=True)

# rug in the living room, in front of the bed
cube("Prop_rug", -1.15,0.25, -0.60,0.80, 0.13,0.145, (0.58,0.50,0.42,1),0.9)

# potted plant in the living-room front-right corner
cyl("Prop_plant_pot", 1.25,-0.30, 0.13+0.15, 0.13,0.30, (0.28,0.24,0.21,1),0.5)
ico("Prop_plant_a", 1.25,-0.30, 0.62, 0.24, (0.24,0.42,0.24,1))
ico("Prop_plant_b", 1.18,-0.36, 0.74, 0.18, (0.28,0.47,0.28,1))
ico("Prop_plant_c", 1.33,-0.24, 0.72, 0.17, (0.22,0.39,0.22,1))

# towels draped on the bathroom rail (front wall)
cube("Prop_towel_a", 0.92,1.10, -0.755,-0.705, 0.72,1.14, (0.88,0.89,0.90,1),0.9)
cube("Prop_towel_b", 1.12,1.28, -0.755,-0.705, 0.74,1.10, (0.66,0.74,0.82,1),0.9)

# bath mat on the bathroom floor (front, near vanity)
cube("Prop_bathmat", 0.15,0.85, -1.45,-0.95, -0.05,-0.035, (0.76,0.79,0.83,1),0.95)

RESULT="props: rug, plant, towels, bath mat"
