import bpy, math
for n in ("Light_window0","Light_window_wall0"):
    o=bpy.data.objects.get(n)
    if o: bpy.data.objects.remove(o,do_unlink=True)

def area(name, loc_b, rot_b, sx, sy, energy=250, color=(0.85,0.9,1.0)):
    lt=bpy.data.lights.new(name,"AREA"); lt.shape='RECTANGLE'
    lt.size=sx; lt.size_y=sy; lt.energy=energy; lt.color=color; lt.use_shadow=True
    ob=bpy.data.objects.new(name,lt); bpy.context.scene.collection.objects.link(ob)
    ob.location=loc_b; ob.rotation_euler=rot_b; return ob

# Window_0 (left wall, Wall_1): outside at -x, emit +x into room
# gltf center y=1.735, z=-1.34; blender loc=(x, -z, y)
area("Light_window0", (-1.95, 1.34, 1.735), (0,-math.pi/2,0), 1.6, 1.5, 260)

# Wall_0 window (back wall): outside at -z, emit +z into room
# gltf center x=-0.0245, y=1.2455, z~-3.02
area("Light_window_wall0", (-0.0245, 3.25, 1.2455), (-math.pi/2,0,0), 2.0, 1.7, 300)
RESULT="added daylight area lights outside both windows"
