"""
live_bridge.py — run inside a GUI Blender session so edits can be pushed in live.

Launch (keeps the Blender window open):
  /Applications/Blender.app/Contents/MacOS/Blender --python blender/live_bridge.py

Channel is file-based (no sockets, sandbox-friendly): a timer on Blender's main
thread polls /tmp/blender_live/cmd.py; when it changes it runs the code and writes
the result to resp.json. Push edits with blender/send.py.
"""
import bpy, os, json, traceback

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOM = os.path.join(HERE, "room-shell.glb")

DIR  = "/tmp/blender_live"
CMD  = os.path.join(DIR, "cmd.py")
RESP = os.path.join(DIR, "resp.json")
os.makedirs(DIR, exist_ok=True)

# ---- load the room so the user sees it immediately ----
try:
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    if os.path.exists(ROOM):
        bpy.ops.import_scene.gltf(filepath=ROOM)
        print("LIVE: loaded", ROOM)
except Exception:
    traceback.print_exc()

# don't re-run a stale command left over from a previous session
STATE = {"last": os.path.getmtime(CMD) if os.path.exists(CMD) else 0.0}

def poll():
    try:
        if os.path.exists(CMD):
            m = os.path.getmtime(CMD)
            if m > STATE["last"]:
                STATE["last"] = m
                holder = {}
                try:
                    g = {"bpy": bpy, "os": os}
                    exec(open(CMD).read(), g)
                    holder["result"] = str(g.get("RESULT", "ok"))
                except Exception:
                    holder["error"] = traceback.format_exc()
                tmp = RESP + ".tmp"
                with open(tmp, "w") as f:
                    f.write(json.dumps(holder))
                os.replace(tmp, RESP)
                for w in bpy.context.window_manager.windows:
                    for a in w.screen.areas:
                        a.tag_redraw()
    except Exception:
        traceback.print_exc()
    return 0.3  # reschedule

bpy.app.timers.register(poll, first_interval=1.0, persistent=True)
print("LIVE BRIDGE POLLING", CMD)
