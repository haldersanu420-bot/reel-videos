# 3D লুক (নমুনা, মালিকের চ্যাট ২৭ ডিসেম্বর ২০২৬)
OWNER 27 Dec: wants better quality, realistic texture and a 3D look for coming videos. This is a TEST KIT, not yet the rule: do not switch the daily reel to it until the owner says yes in the log.
- `lib3d.py` = Blender (bpy) helpers: knit wool, skin, steel, brick, grass, hands, lathe/tube shapes. `scene.py` = mama + handi picnic shot. `overlay.py` = Bengali headline, stamps, captions.
- Install: `pip install --break-system-packages bpy` (428 MB, Python 3.13). Run: `python3 scene.py <out> '[0,1,2]' 0.6667 14` (15 fps, 720x1280, then scale to 1080x1920).
- Speed on the 2-core cloud machine: ~28 s a frame, so a 28 s reel at 15 fps = ~420 frames = ~3.3 hours. A 3D reel must be rendered the evening before, never in the 08:23 run.
- Paths inside the scripts point to /home/claude/three and /home/claude/rv: change them to your folders. `env.json` = mouth opening per frame (voice loudness 0–1, 15 per second).
- Only mama is modelled so far. dadu, tumpa, maa, babla, baba still have to be made.
