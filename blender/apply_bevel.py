import bpy, re
# Add a small bevel to all built fixtures so edges catch light like real objects.
# Walls/floors/ceilings (scan) and glass/mirror surfaces are left flat.
PREFIX = ("Bed_","Clo_","Bath_","Door_","Fan_","Window_","rack","Light_0_fixture")
SKIP = re.compile(r"glass|mirror|swing", re.I)
n = 0
for o in bpy.data.objects:
    if o.type != 'MESH': continue
    if SKIP.search(o.name): continue
    if not any(o.name.startswith(p) for p in PREFIX): continue
    if any(m.type == 'BEVEL' for m in o.modifiers): continue
    b = o.modifiers.new("bevel", "BEVEL")
    b.width = 0.008; b.segments = 2
    b.limit_method = 'ANGLE'; b.angle_limit = 0.6981  # ~40 deg
    n += 1
RESULT = "bevel added to %d objects" % n
