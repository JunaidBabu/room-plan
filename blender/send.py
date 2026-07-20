"""
send.py — push a Python edit into the live Blender session (see live_bridge.py).

Usage:
  python3 blender/send.py /tmp/edit.py      # send a file
  echo 'RESULT = len(bpy.data.objects)' | python3 blender/send.py   # or stdin

Set a variable named RESULT in your code to return a value.
"""
import os, sys, time, json

DIR  = "/tmp/blender_live"
CMD  = os.path.join(DIR, "cmd.py")
RESP = os.path.join(DIR, "resp.json")
os.makedirs(DIR, exist_ok=True)

code = open(sys.argv[1]).read() if len(sys.argv) > 1 else sys.stdin.read()

if os.path.exists(RESP):
    os.remove(RESP)

tmp = CMD + ".tmp"
with open(tmp, "w") as f:
    f.write(code)
os.replace(tmp, CMD)

deadline = time.time() + 60
while time.time() < deadline:
    if os.path.exists(RESP):
        time.sleep(0.05)
        print(open(RESP).read())
        break
    time.sleep(0.1)
else:
    print(json.dumps({"error": "timeout waiting for Blender — is the live session running?"}))
